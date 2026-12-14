#!/usr/bin/env python3
"""Score every OCR'd page with Tesseract confidence. Resumable via .ocr-scores.jsonl."""
import os, re, json, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed

SRC = os.path.expanduser('~/Documents/anatomy-pdfs')
MD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = '/tmp/opencode/confwork'
OUT = os.path.join(MD, '.ocr-scores.jsonl')
DPI, MAXDIM, TEXT_MIN = 150, 2000, 40
WORKERS = min(os.cpu_count() or 4, 8)

def pdf_pages(pdf):
    out = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
    for l in out.splitlines():
        if l.startswith('Pages:'):
            return int(l.split()[1])
    return 0

def ocr_conf(pdf, page):
    fd, img = tempfile.mkstemp(suffix='.png', dir=WORK)
    os.close(fd); os.unlink(img)
    base = img[:-4]
    try:
        subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', str(DPI),
                        '-scale-to', str(MAXDIM), '-png', '-singlefile', pdf, base],
                       capture_output=True, timeout=120)
        if not os.path.exists(img):
            return None
        r = subprocess.run(['tesseract', img, 'stdout', '--psm', '3', '-l', 'eng', 'tsv'],
                           capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return None
    finally:
        try: os.unlink(img)
        except OSError: pass
    confs, words = [], 0
    for line in r.stdout.splitlines()[1:]:
        cols = line.split('\t')
        if len(cols) < 12:
            continue
        txt, cf = cols[11].strip(), cols[10]
        if not txt:
            continue
        words += 1
        try:
            c = float(cf)
        except ValueError:
            continue
        if c >= 0:
            confs.append(c)
    return {'conf': (sum(confs) / len(confs) / 100 if confs else 0.0), 'words': words}

def main():
    os.makedirs(WORK, exist_ok=True)
    done = set()
    if os.path.exists(OUT):
        for line in open(OUT):
            try:
                o = json.loads(line)
                done.add((o['file'], o['page']))
            except Exception:
                pass
    tasks = []
    for name in sorted(os.listdir(SRC)):
        if not name.lower().endswith('.pdf'):
            continue
        pdf = os.path.join(SRC, name)
        n = pdf_pages(pdf)
        txt = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout.split('\f')
        txt += [''] * (n - len(txt))
        for i, t in enumerate(txt, 1):
            if len(''.join(t.split())) < TEXT_MIN and (name, i) not in done:
                tasks.append((pdf, name, i))
    print(f'ocr pages pending: {len(tasks)} (already scored {len(done)})', flush=True)
    if not tasks:
        print('done', flush=True)
        return
    fh = open(OUT, 'a', buffering=1)
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(ocr_conf, pdf, p): (name, p) for pdf, name, p in tasks}
        for k, fut in enumerate(as_completed(futs), 1):
            name, p = futs[fut]
            try:
                r = fut.result()
            except Exception:
                r = None
            fh.write(json.dumps({'file': name, 'page': p,
                                 'conf': r['conf'] if r else 0.0,
                                 'words': r['words'] if r else 0}) + '\n')
            if k % 100 == 0 or k == len(tasks):
                print(f'  scored {k}/{len(tasks)}', flush=True)
    fh.close()
    print('done', flush=True)

if __name__ == '__main__':
    main()
