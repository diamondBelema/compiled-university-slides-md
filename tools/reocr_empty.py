#!/usr/bin/env python3
"""Second-chance OCR for pages where the first pass found no words.

psm 3 (automatic segmentation) fails on full-page images of text; psm 6 treats the page as a
single block and recovers much more. Tries plain and preprocessed renders, keeps the more
confident result, and only patches pages that clear a quality bar.

Usage: python3 tools/reocr_empty.py [--limit N]
"""
import os, re, sys, json, subprocess, tempfile, shutil
from concurrent.futures import ThreadPoolExecutor, as_completed
from render_pages import source_pdf
from patch_md import patch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIN_WORDS, MIN_CONF = 8, 60.0
WORK = os.path.join(ROOT, '.cache', 'reocr')


def ocr(img, psm):
    env = {**os.environ, 'OMP_THREAD_LIMIT': '1'}
    r = subprocess.run(['tesseract', img, 'stdout', '--psm', str(psm), '-l', 'eng', 'tsv'],
                       capture_output=True, text=True, timeout=240, env=env)
    lines = r.stdout.splitlines()
    # reconstruct text lines + confidence
    out, cur_y, cur = [], None, []
    confs = []
    for line in lines[1:]:
        c = line.split('\t')
        if len(c) < 12:
            continue
        txt = c[11].strip()
        if not txt:
            continue
        try:
            cf = float(c[10])
        except ValueError:
            cf = -1
        y = int(c[7]) if c[7].isdigit() else 0
        if cur_y is not None and y > cur_y + 10:
            if cur:
                out.append(' '.join(cur)); cur = []
        cur_y = y
        cur.append(txt)
        if cf >= 0:
            confs.append(cf)
    if cur:
        out.append(' '.join(cur))
    words = sum(len(l.split()) for l in out)
    mean = sum(confs) / len(confs) if confs else 0.0
    return words, mean, out


def attempt(pdf, page):
    d = tempfile.mkdtemp(dir=WORK)
    base = os.path.join(d, 'p')
    try:
        subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', '150',
                        '-scale-to', '2000', '-png', '-singlefile', pdf, base],
                       capture_output=True, timeout=180)
        img = base + '.png'
        if not os.path.exists(img):
            return 0, 0, []
        pre = base + '.pre.png'
        best = (0, 0, [])
        for psm in (6, 4):
            for src in (img, pre):
                if src == pre:
                    if not os.path.exists(pre):
                        subprocess.run(['magick', img, '-colorspace', 'Gray', '-normalize',
                                        '-sharpen', '0x1', pre], capture_output=True)
                    if not os.path.exists(pre):
                        continue
                w, c, lines = ocr(src, psm)
                if w > best[0] or (w == best[0] and c > best[1]):
                    best = (w, c, lines)
        return best
    finally:
        shutil.rmtree(d, ignore_errors=True)


def page_body(text, n):
    m = re.search(rf'^## (?:Page|Section) {n}\s*$', text, re.M)
    if not m:
        return None
    rest = text[m.end():]
    nxt = re.search(r'^## (?:Page|Section) \d+\s*$', rest, re.M)
    return rest[:nxt.start() if nxt else len(rest)]


def main(limit=None):
    os.makedirs(WORK, exist_ok=True)
    rows = [json.loads(l) for l in open(os.path.join(ROOT, '.ocr-scores.jsonl'))]
    entries = {os.path.splitext(e['file'])[0]: e for e in json.load(open(os.path.join(ROOT, 'manifest.json')))}
    todo = []
    for r in rows:
        e = entries.get(os.path.splitext(r['file'])[0])
        if not e or r['words'] != 0:
            continue
        body = page_body(open(os.path.join(ROOT, e['path']), encoding='utf-8').read(), r['page']) or ''
        if len(body.split()) >= MIN_WORDS:
            continue
        todo.append((e, r['page'], r['conf']))
    if limit:
        todo = todo[:limit]
    print(f'pages to retry: {len(todo)}', flush=True)

    def work(item):
        e, page, _ = item
        pdf = source_pdf(e)
        if not pdf:
            return item, None
        return item, attempt(pdf, page)

    accepted = 0
    updates = {}
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(work, it) for it in todo]
        for k, fut in enumerate(as_completed(futs), 1):
            item, res = fut.result()
            e, page, _ = item
            if res:
                words, conf, lines = res
                if words >= MIN_WORDS and conf >= MIN_CONF:
                    full = os.path.join(ROOT, e['path'])
                    text = open(full, encoding='utf-8').read()
                    new = patch(text, page, '\n'.join(lines))
                    if new:
                        open(full, 'w', encoding='utf-8').write(new)
                        accepted += 1
                        updates[(e['file'], page)] = (round(conf / 100, 4), words)
                        print(f'  + p{page} {words}w conf {conf:.0f} {e["path"]}', flush=True)
            if k % 25 == 0:
                print(f'  {k}/{len(todo)} accepted {accepted}', flush=True)
    if updates:
        sf = os.path.join(ROOT, '.ocr-scores.jsonl')
        lines = open(sf).read().splitlines()
        out = []
        for line in lines:
            try:
                r = json.loads(line)
            except Exception:
                out.append(line); continue
            key = (r['file'], r['page'])
            if key in updates:
                r['conf'], r['words'] = updates[key]
            out.append(json.dumps(r))
        open(sf, 'w').write('\n'.join(out) + '\n')
    print(f'done: accepted {accepted}/{len(todo)}', flush=True)


if __name__ == '__main__':
    lim = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else None
    main(lim)
