#!/usr/bin/env python3
"""Extract text from PowerPoint / Word / PDF lecture files into page-marked Markdown.

- .pptx / .pptm  -> one `## Page N` per slide (native text, notes, SmartArt, chart text)
- .docx          -> `## Section N` per heading-aligned chunk (Word has no fixed pages)
- .pdf           -> one `## Page N` per page (native text, OCR fallback for image pages)
- .ppt (legacy)  -> converted to PDF with LibreOffice, then the PDF path

Images are never embedded; slides that are mostly a picture are flagged with
`[image-only slide]` so the OCR/vision queue can pick them up later.

Usage:
  python3 tools/office2md.py OUTDIR FILE [FILE ...]
  python3 tools/office2md.py --pilot FILE
"""
import os, re, sys, json, zipfile, html, subprocess, tempfile, shutil
import xml.etree.ElementTree as ET

A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
P = '{http://schemas.openxmlformats.org/presentationml/2006/main}'
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
M = '{http://schemas.openxmlformats.org/officeDocument/2006/math}'

DPI, MAXDIM, TEXT_MIN = 150, 2000, 40


def clean(s):
    s = s.replace('\u00a0', ' ').replace('\u200b', '')
    s = re.sub(r'[ \t]+', ' ', s)
    return s.strip()


_MATH_CHARS = {
    'α': r'\alpha ', 'β': r'\beta ', 'γ': r'\gamma ', 'δ': r'\delta ',
    'ε': r'\epsilon ', 'θ': r'\theta ', 'λ': r'\lambda ', 'μ': r'\mu ',
    'π': r'\pi ', 'ρ': r'\rho ', 'σ': r'\sigma ', 'τ': r'\tau ',
    'φ': r'\phi ', 'ω': r'\omega ', 'Δ': r'\Delta ', 'Σ': r'\sum ',
    'Ω': r'\Omega ', '∞': r'\infty ', '∫': r'\int ', '∏': r'\prod ',
    '≠': r'\ne ', '≤': r'\le ', '≥': r'\ge ', '≈': r'\approx ',
    '·': r'\cdot ', '×': r'\times ', '÷': r'\div ', '−': '-', '–': '-',
    '°': r'^\circ ', '√': r'\sqrt ',
}


def _local(tag):
    return tag.rsplit('}', 1)[-1]


def _child(el, name):
    for c in el:
        if _local(c.tag) == name:
            return c
    return None


def _pr_val(el, owner, attr):
    o = _child(el, owner)
    if o is None:
        return None
    a = _child(o, attr)
    return a.get(M + 'val') if a is not None else None


def omml_latex(el):
    """Convert an OMML (Office Math) element tree to a LaTeX string."""
    ln = _local(el.tag)
    if ln == 't':
        return ''.join(_MATH_CHARS.get(c, c) for c in (el.text or ''))
    if ln == 'f':
        num, den = _child(el, 'num'), _child(el, 'den')
        return r'\frac{%s}{%s}' % (omml_latex(num) if num is not None else '',
                                   omml_latex(den) if den is not None else '')
    if ln in ('sSup', 'sSub', 'sSubSup'):
        b = _child(el, 'e')
        out = '{%s}' % (omml_latex(b) if b is not None else '')
        sb, sp = _child(el, 'sub'), _child(el, 'sup')
        if sb is not None:
            out += '_{%s}' % omml_latex(sb)
        if ln == 'sSup' or (ln == 'sSubSup' and sp is not None):
            out += '^{%s}' % (omml_latex(sp) if sp is not None else '')
        if ln == 'sSup' and sb is not None:
            pass
        return out
    if ln == 'sRad':
        deg, core = _child(el, 'deg'), _child(el, 'e')
        core_s = omml_latex(core) if core is not None else ''
        if deg is not None and len(deg):
            return r'\sqrt[%s]{%s}' % (omml_latex(deg), core_s)
        return r'\sqrt{%s}' % core_s
    if ln == 'nary':
        sym = _MATH_CHARS.get(_pr_val(el, 'naryPr', 'chr') or '∫',
                              _pr_val(el, 'naryPr', 'chr') or '∫')
        out = sym
        sb, sp, body = _child(el, 'sub'), _child(el, 'sup'), _child(el, 'e')
        if sb is not None and len(sb):
            out += '_{%s}' % omml_latex(sb)
        if sp is not None and len(sp):
            out += '^{%s}' % omml_latex(sp)
        return out + (omml_latex(body) if body is not None else '')
    if ln == 'd':
        beg = _pr_val(el, 'dPr', 'begChr') or '('
        end = _pr_val(el, 'dPr', 'endChr') or ')'
        inner = ''.join(omml_latex(c) for c in el if _local(c.tag) == 'e')
        esc = lambda s: r'\{' if s == '{' else (r'\}' if s == '}' else s)
        return esc(beg) + inner + esc(end)
    if ln == 'acc':
        cmap = {'̂': r'\hat{%s}', '̄': r'\bar{%s}', '˙': r'\dot{%s}',
                '̃': r'\tilde{%s}', '⃗': r'\vec{%s}'}
        base = _child(el, 'e')
        return cmap.get(_pr_val(el, 'accPr', 'chr') or '', '%s') % (
            omml_latex(base) if base is not None else '')
    if ln == 'bar':
        base = _child(el, 'e')
        return r'\bar{%s}' % (omml_latex(base) if base is not None else '')
    if ln in ('limLow', 'limUpp'):
        b, l = _child(el, 'e'), _child(el, 'lim')
        joiner = '_{%s}' if ln == 'limLow' else '^{%s}'
        return ('{%s}' % (omml_latex(b) if b is not None else '')
                + joiner % (omml_latex(l) if l is not None else ''))
    return ''.join(omml_latex(c) for c in el)


def para_text(el, ttag):
    """Paragraph text in document order; embedded OMML becomes $…$ LaTeX."""
    parts = []

    def rec(e):
        if e.tag == M + 'oMath':
            parts.append('$' + omml_latex(e).strip() + '$')
            return
        if e.tag == ttag:
            parts.append(e.text or '')
            return
        if _local(e.tag) == 'br':
            parts.append(' ')
            return
        for c in e:
            rec(c)

    rec(el)
    return clean(''.join(parts))


def paragraphs(xml_bytes, tag='p'):
    """All <a:p> paragraphs in document order (works for slides, notes, diagrams)."""
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError:
        return []
    out = []
    for p in root.iter(A + 'p'):
        txt = para_text(p, A + 't')
        txt = clean(txt)
        if txt:
            out.append(txt)
    return out


def pptx_pages(path):
    z = zipfile.ZipFile(path)
    names = set(z.namelist())
    slides = sorted((n for n in names if re.fullmatch(r'ppt/slides/slide\d+\.xml', n)),
                    key=lambda n: int(re.search(r'(\d+)\.xml$', n).group(1)))
    pages = []
    notes_by_num = {}
    for n in names:
        m = re.fullmatch(r'ppt/notesSlides/notesSlide(\d+)\.xml', n)
        if m:
            notes_by_num[int(m.group(1))] = n
    # SmartArt + chart text: attach to the slide that references them, else glob by number
    extra = {}
    for n in names:
        m = re.fullmatch(r'ppt/(diagrams|charts|embeddings)/[^/]+\.xml', n)
        if m:
            extra.setdefault(m.group(1), []).append(n)
        m = re.fullmatch(r'ppt/diagrams/data(\d+)\.xml', n)
        if m:
            extra.setdefault('diagram:' + m.group(1), []).append(n)
        m = re.fullmatch(r'ppt/charts/chart(\d+)\.xml', n)
        if m:
            extra.setdefault('chart:' + m.group(1), []).append(n)

    for i, sname in enumerate(slides, 1):
        paras = paragraphs(z.read(sname))
        pics = z.read(sname).count(b'<p:pic>')
        # charts/SmartArt used by this slide
        rels = f'ppt/slides/_rels/slide{i}.xml.rels'
        linked = []
        if rels in names:
            rtxt = z.read(rels).decode('utf-8', 'ignore')
            for target in re.findall(r'Target="([^"]+)"', rtxt):
                base = os.path.basename(target)
                if base.startswith('chart') and base.endswith('.xml'):
                    linked += extra.get('chart:' + re.search(r'(\d+)', base).group(1), [])
                if base.startswith('data') and '/diagrams/' in target:
                    linked += extra.get('diagram:' + re.search(r'(\d+)', base).group(1), [])
        seen = set(paras)
        for l in linked:
            if l in names:
                for t in paragraphs(z.read(l)):
                    if t not in seen:
                        paras.append(t); seen.add(t)
        notes = []
        ns = notes_by_num.get(i)
        if ns:
            for t in paragraphs(z.read(ns)):
                if t not in paras and not re.fullmatch(r'\d+', t):
                    notes.append(t)
        pages.append({'n': i, 'text': paras, 'images': pics,
                      'notes': notes, 'kind': 'slide'})
    return pages


def docx_sections(path, max_words=450):
    z = zipfile.ZipFile(path)
    root = ET.fromstring(z.read('word/document.xml'))
    blocks = []  # (is_heading, text)
    body = root.find(W + 'body')
    for el in list(body):
        tag = el.tag.replace(W, '')
        if tag == 'p':
            txt = para_text(el, W + 't')
            if not txt:
                continue
            style = ''
            ppr = el.find(W + 'pPr')
            if ppr is not None:
                ps = ppr.find(W + 'pStyle')
                if ps is not None:
                    style = (ps.get(W + 'val') or '').lower()
            is_head = style.startswith('heading') or style == 'title'
            blocks.append((is_head, txt))
        elif tag == 'tbl':
            rows = []
            for tr in el.iter(W + 'tr'):
                cells = [para_text(tc, W + 't')
                         for tc in tr.iter(W + 'tc')]
                if any(cells):
                    rows.append(' | '.join(cells))
            if rows:
                blocks.append((False, '\n'.join(rows)))
    sections, cur, cur_words, title = [], [], 0, None
    for is_head, txt in blocks:
        if title is None and txt:
            title = txt
        words = len(txt.split())
        if cur and (cur_words + words > max_words) and (is_head or cur_words > max_words * 0.6):
            sections.append(cur); cur, cur_words = [], 0
        cur.append(txt); cur_words += words
        if is_head and cur_words > max_words * 0.5:
            sections.append(cur); cur, cur_words = [], 0
    if cur:
        sections.append(cur)
    pages = [{'n': i, 'text': s, 'images': 0, 'notes': [], 'kind': 'section'}
             for i, s in enumerate(sections, 1)]
    return pages, title


def pdf_pages(path, ocr=True):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True).stdout
    n = 0
    for l in info.splitlines():
        if l.startswith('Pages:'):
            n = int(l.split()[1]); break
    txt = subprocess.run(['pdftotext', '-layout', path, '-'],
                         capture_output=True, text=True).stdout.split('\f')
    txt += [''] * (n - len(txt))
    pages = []
    for i, t in enumerate(txt[:n], 1):
        paras = [clean(l) for l in t.splitlines()]
        paras = [p for p in paras if p]
        kind = 'text'
        if len(''.join(t.split())) < TEXT_MIN:
            kind = 'image'
            if ocr:
                paras = ocr_page(path, i) or []
        pages.append({'n': i, 'text': paras, 'images': 1 if kind == 'image' else 0,
                      'notes': [], 'kind': kind})
    return pages


def ocr_page(pdf, page):
    d = tempfile.mkdtemp(dir='/tmp')
    base = os.path.join(d, 'p')
    try:
        subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', str(DPI),
                        '-scale-to', str(MAXDIM), '-png', '-singlefile', pdf, base],
                       capture_output=True, timeout=180)
        img = base + '.png'
        if not os.path.exists(img):
            return []
        r = subprocess.run(['tesseract', img, 'stdout', '--psm', '3', '-l', 'eng'],
                           capture_output=True, text=True, timeout=180,
                           env={**os.environ, 'OMP_THREAD_LIMIT': '1'}).stdout
        return [clean(l) for l in r.splitlines() if clean(l)]
    except subprocess.TimeoutExpired:
        return []
    finally:
        shutil.rmtree(d, ignore_errors=True)


def ppt_to_pdf(path):
    d = tempfile.mkdtemp(dir='/tmp')
    subprocess.run(['libreoffice', '--headless', '--convert-to', 'pdf',
                    '--outdir', d, path], capture_output=True, timeout=600)
    out = os.path.join(d, os.path.splitext(os.path.basename(path))[0] + '.pdf')
    return out if os.path.exists(out) else None


def title_of(path, pages):
    if not pages:
        return os.path.splitext(os.path.basename(path))[0]
    first = ' '.join(pages[0]['text'][:3])
    first = re.sub(r'\s+', ' ', first)[:120]
    return first or os.path.splitext(os.path.basename(path))[0]


def to_markdown(path, pages, title=None, source_label=None):
    title = title or title_of(path, pages)
    n_text = sum(1 for p in pages if p['kind'] != 'image')
    n_img = sum(1 for p in pages if p['kind'] == 'image')
    marker = 'Section' if pages and pages[0]['kind'] == 'section' else 'Page'
    lines = [f'# {title}', '',
             f'> Source: `{source_label or os.path.basename(path)}` · {len(pages)} {marker.lower()}s'
             f' · text {n_text} · OCR {n_img}', '']
    for p in pages:
        lines += ['', f'## {marker} {p["n"]}', '']
        if not p['text']:
            lines.append(f'[{"image-only slide" if marker == "Page" else "empty section"} — '
                         f'{p["images"]} image(s), no extractable text]')
        for t in p['text']:
            lines.append(t)
        if p.get('notes'):
            lines += ['', '<!-- speaker notes -->'] + p['notes']
    return '\n'.join(lines).rstrip() + '\n'


def convert(path, outdir, source_label=None):
    ext = os.path.splitext(path)[1].lower()
    title = None
    if ext in ('.pptx', '.pptm'):
        pages = pptx_pages(path)
    elif ext == '.docx':
        pages, title = docx_sections(path)
    elif ext == '.pdf':
        pages = pdf_pages(path)
    elif ext == '.ppt':
        pdf = ppt_to_pdf(path)
        if not pdf:
            raise SystemExit(f'libreoffice failed: {path}')
        pages = pdf_pages(pdf)
        shutil.rmtree(os.path.dirname(pdf), ignore_errors=True)
    else:
        raise SystemExit(f'unsupported: {path}')
    md = to_markdown(path, pages, title, source_label)
    base = os.path.splitext(os.path.basename(path))[0] + '.md'
    os.makedirs(outdir, exist_ok=True)
    dest = os.path.join(outdir, base)
    with open(dest, 'w') as f:
        f.write(md)
    return dest, len(pages), sum(1 for p in pages if p['kind'] == 'image')


if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == '--pilot':
        for p in args[1:]:
            print('=' * 70)
            print(p)
            ext = os.path.splitext(p)[1].lower()
            if ext in ('.pptx', '.pptm'):
                pages = pptx_pages(p)
            elif ext == '.docx':
                pages, _ = docx_sections(p)
            elif ext == '.pdf':
                pages = pdf_pages(p)
            else:
                print('skip'); continue
            print(to_markdown(p, pages)[:2500])
        sys.exit(0)
    outdir = args[0]
    for p in args[1:]:
        dest, n, img = convert(p, outdir)
        print(f'{n:4d} pages ({img} image-only) -> {dest}', flush=True)
