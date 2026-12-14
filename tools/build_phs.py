#!/usr/bin/env python3
"""Convert ~/Documents/PHS-and-BCH lecture material into the Markdown corpus.

Layout produced (all under the repo root):
  biochemistry/<topic>/...
  physiology/<topic>/...
  community-medicine/...
  exam-questions/...
  misc/...

Resumable: existing .md files are skipped. Renders image-only slides to OCR.
"""
import os, re, sys, json, glob, shutil, subprocess, tempfile, zipfile, collections
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from office2md import (pptx_pages, docx_sections, pdf_pages, ocr_page,
                       to_markdown, clean, ppt_to_pdf, paragraphs, TEXT_MIN,
                       W)

SRC = os.path.expanduser('~/Documents/PHS-and-BCH')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, '.cache', 'pdf')
SKIP_NAMES = {'thumbs.db', 'desktop.ini'}
ANATOMY_ALLOW = {'anatomy of the mandibule', 'cranial fossa', 'the skull'}

def slug(s):
    s = s.lower().replace('&', ' and ')
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return re.sub(r'-{2,}', '-', s)

def tidy(name):
    base = os.path.splitext(os.path.basename(name))[0]
    base = re.sub(r'^\.[a-z]+-\d+-', '', base)
    base = re.sub(r'\s+', ' ', base).strip()
    return base

def route(rel):
    """Return (course, topic, level) for a source-relative path, or None to skip."""
    parts = rel.split(os.sep)
    base = os.path.basename(rel)
    stem = tidy(base).lower()
    ext = os.path.splitext(base)[1].lower()
    top = parts[0]

    if len(parts) > 1 and top in ('BIOCHEMISTRY', 'physiology'):
        course = 'biochemistry' if top == 'BIOCHEMISTRY' else 'physiology'
        topic = slug(parts[1]) if len(parts) > 2 else ''
        return course, topic, 200, None
    if len(parts) > 1 and top == '300 LVL':
        sub = parts[1]
        if sub == 'ANATOMY':
            if stem not in ANATOMY_ALLOW:
                return None
            return 'anatomy', '', 300, None
        if sub == 'BIOCHEMISTRY':
            return 'biochemistry', '300-level', 300, None
        if sub == 'PHYSIOLOGY':
            topic = slug(parts[2]) if len(parts) > 2 else ''
            return 'physiology', ('300-level/' + topic).strip('/'), 300, None
        if sub == 'MDH':
            return 'community-medicine', '', 300, None
        if sub == 'MB':
            if ext in ('.jpg', '.jpeg', '.png'):
                return 'exam-questions', 'mb-300', 300, 'Exam questions (photos of past papers)'
            return 'exam-questions', 'mb-300', 300, None
        if sub in ('MISCALLENOUS', 'Others 2'):
            topic = '300-level'
            if 'mcq' in stem or 'manual' in stem:
                return 'exam-questions', topic, 300, None
            if 'phs' in stem or 'ovarian' in stem or 'feedback mechanisms' in stem:
                return 'physiology', topic, 300, None
            if 'absorpt' in stem or 'small intestine' in stem or 'pharyngeal' in stem:
                return 'anatomy', '', 300, None
            return 'misc', topic, 300, None
    # loose files at the root
    if 'bch' in stem:
        return 'biochemistry', 'unfiled', 200, None
    if 'phs' in stem or 'physio' in stem:
        return 'physiology', 'unfiled', 200, None
    return 'misc', '', None, None

def all_sources():
    out = []
    for dirpath, dirnames, filenames in os.walk(SRC):
        dirnames[:] = [d for d in dirnames if not d.startswith('.')]
        for f in filenames:
            if f.startswith('~$') or f.lower() in SKIP_NAMES:
                continue
            ext = os.path.splitext(f)[1].lower()
            if ext not in ('.pptx', '.pptm', '.ppt', '.pdf', '.docx', '.jpg', '.jpeg', '.png', '.html'):
                continue
            full = os.path.join(dirpath, f)
            rel = os.path.relpath(full, SRC)
            r = route(rel)
            if not r:
                continue
            out.append((full, rel, r))
    return sorted(out, key=lambda x: x[1].lower())

# ---------- PDF cache ----------

def cache_key(path):
    return re.sub(r'[^A-Za-z0-9._-]+', '_', os.path.relpath(path, SRC))


def cache_pdf(path):
    dest = os.path.join(CACHE, cache_key(path) + '.pdf')
    if os.path.exists(dest):
        return dest
    os.makedirs(CACHE, exist_ok=True)
    if os.path.splitext(path)[1].lower() == '.pdf':
        return path
    tmpd = tempfile.mkdtemp(dir=os.path.join(ROOT, '.cache'))
    subprocess.run(['libreoffice', '--headless', '--convert-to', 'pdf', '--outdir', tmpd, path],
                   capture_output=True, timeout=900)
    made = os.path.join(tmpd, os.path.splitext(os.path.basename(path))[0] + '.pdf')
    if os.path.exists(made):
        shutil.move(made, dest)
    shutil.rmtree(tmpd, ignore_errors=True)
    return dest if os.path.exists(dest) else None


def warm_cache(decks, batch=25):
    """Convert many decks per LibreOffice launch (startup dominates single conversions)."""
    os.makedirs(CACHE, exist_ok=True)
    todo = [d for d in decks if not os.path.exists(os.path.join(CACHE, cache_key(d) + '.pdf'))]
    print(f'pdf cache: {len(decks) - len(todo)} present, {len(todo)} to convert', flush=True)
    for i in range(0, len(todo), batch):
        chunk = todo[i:i + batch]
        names = collections.Counter(os.path.basename(d).lower() for d in chunk)
        # a repeated basename would overwrite another deck's PDF in the shared outdir
        chunk = [d for d in chunk if names[os.path.basename(d).lower()] == 1] + \
                [d for d in chunk if names[os.path.basename(d).lower()] > 1]
        dupes = [d for d in chunk if names[os.path.basename(d).lower()] > 1]
        uniq = [d for d in chunk if d not in dupes]
        tmpd = tempfile.mkdtemp(dir=os.path.join(ROOT, '.cache'))
        if uniq:
            subprocess.run(['libreoffice', '--headless', '--convert-to', 'pdf',
                            '--outdir', tmpd] + uniq, capture_output=True, timeout=3600)
        for d in dupes:
            subprocess.run(['libreoffice', '--headless', '--convert-to', 'pdf',
                            '--outdir', tmpd, d], capture_output=True, timeout=900)
        for d in chunk:
            made = os.path.join(tmpd, os.path.splitext(os.path.basename(d))[0] + '.pdf')
            if os.path.exists(made):
                shutil.move(made, os.path.join(CACHE, cache_key(d) + '.pdf'))
        shutil.rmtree(tmpd, ignore_errors=True)
        print(f'  converted {min(i + batch, len(todo))}/{len(todo)}', flush=True)

# ---------- extraction ----------

def preprocess(img, dest):
    """Phone photos need greyscale, deskew and 2x upscale before Tesseract."""
    try:
        subprocess.run(['magick', img, '-bordercolor', 'white', '-border', '20',
                        '-colorspace', 'Gray', '-normalize', '-deskew', '40%',
                        '-sharpen', '0x1', '-resize', '200%', dest],
                       capture_output=True, timeout=180)
    except subprocess.TimeoutExpired:
        return img
    return dest if os.path.exists(dest) else img

def ocr_images(paths, dest_pages, start=1):
    texts = []
    for p in paths:
        tmp = p + '.pre.png'
        try:
            src = preprocess(p, tmp)
            r = subprocess.run(['tesseract', src, 'stdout', '--psm', '6', '-l', 'eng'],
                               capture_output=True, text=True, timeout=180,
                               env={**os.environ, 'OMP_THREAD_LIMIT': '1'})
            lines = [clean(l) for l in r.stdout.splitlines() if clean(l)]
        except subprocess.TimeoutExpired:
            lines = []
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
        if lines:
            texts.append(lines)
    for i, lines in enumerate(texts, start):
        dest_pages.append({'n': i, 'text': lines, 'images': 1, 'notes': [], 'kind': 'image'})

def docx_from_scratch(path):
    """Word file whose body is only a caption but carries scanned page images."""
    z = zipfile.ZipFile(path)
    media = sorted(n for n in z.namelist() if n.startswith('word/media/') and not n.endswith('/'))
    pages = []
    if not media:
        pages, title = docx_sections(path)
        return pages, title
    tmp = tempfile.mkdtemp(dir=os.path.join(ROOT, '.cache'))
    files = []
    for n in media:
        f = os.path.join(tmp, os.path.basename(n))
        with open(f, 'wb') as fh:
            fh.write(z.read(n))
        files.append(f)
    ocr_images(files, pages)
    shutil.rmtree(tmp, ignore_errors=True)
    return pages, None

def html_text(path):
    raw = open(path, 'r', errors='ignore').read()
    raw = re.sub(r'(?is)<(script|style).*?</\1>', ' ', raw)
    raw = re.sub(r'(?s)<[^>]+>', '\n', raw)
    raw = re.sub(r'(?is)&nbsp;', ' ', raw)
    lines = [clean(l) for l in raw.splitlines()]
    lines = [l for l in lines if l]
    return [{'n': 1, 'text': lines, 'images': 0, 'notes': [], 'kind': 'text'}]

def build_one(item):
    full, rel, (course, topic, level, note) = item
    ext = os.path.splitext(full)[1].lower()
    stem = tidy(full)
    outdir = os.path.join(ROOT, course, topic)
    dest = os.path.join(outdir, stem + '.md')
    if os.path.exists(dest):
        return dest, 0, 0, 'skip'

    if ext in ('.jpg', '.jpeg', '.png'):
        pages = []
        ocr_images([full], pages)
        title = f'Exam questions — {stem}'
    elif ext == '.html':
        pages = html_text(full)
        title = None
    elif ext == '.docx':
        pages, title = docx_sections(full)
        if sum(len(p['text']) for p in pages) < 3:
            pages, title = docx_from_scratch(full)
            title = title or stem
    elif ext == '.pdf':
        pages = pdf_pages(full)
        title = None
    else:  # pptx / pptm / ppt
        pages = pptx_pages(full) if ext in ('.pptx', '.pptm') else []
        pdf = cache_pdf(full)
        if ext == '.ppt' or not pages:
            pages = pdf_pages(pdf) if pdf else pages
        else:
            for p in pages:
                if p['images'] and len(''.join(p['text'])) < TEXT_MIN:
                    if pdf:
                        lines = ocr_page(pdf, p['n'])
                        if lines:
                            p['text'] = lines
                            p['kind'] = 'image'
        title = None

    if not pages:
        return dest, 0, 0, 'empty'
    md = to_markdown(full, pages, title, os.path.basename(full))
    os.makedirs(outdir, exist_ok=True)
    with open(dest, 'w') as f:
        f.write(md)
    n = len(pages)
    ocr = sum(1 for p in pages if p['kind'] == 'image')
    return dest, n, ocr, 'ok'

def main():
    items = all_sources()
    print(f'sources: {len(items)}', flush=True)
    # phase 1: warm the PDF cache for office formats (serial, one LibreOffice batch)
    decks = [full for full, rel, r in items
             if os.path.splitext(full)[1].lower() in ('.pptx', '.pptm', '.ppt')
             and not os.path.exists(os.path.join(ROOT, r[0], r[1], tidy(full) + '.md'))]
    print(f'office decks needing pdf: {len(decks)}', flush=True)
    os.makedirs(CACHE, exist_ok=True)
    warm_cache(decks)
    print('pdf cache warm', flush=True)

    # phase 2: extract in parallel
    written = skipped = failed = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(build_one, it): it for it in items}
        for k, fut in enumerate(as_completed(futs), 1):
            it = futs[fut]
            try:
                dest, n, ocr, status = fut.result()
            except Exception as e:
                print(f'FAIL {it[1]}: {e}', flush=True)
                failed += 1
                continue
            if status == 'ok':
                written += 1
                print(f'  {n:3d} pages, {ocr:3d} ocr -> {os.path.relpath(dest, ROOT)}', flush=True)
            elif status == 'skip':
                skipped += 1
            else:
                print(f'  {status}: {it[1]}', flush=True)
            if k % 25 == 0:
                print(f'progress {k}/{len(items)} (written {written}, skipped {skipped}, failed {failed})', flush=True)
    print(f'done: written {written}, skipped {skipped}, failed {failed}', flush=True)

if __name__ == '__main__':
    main()
