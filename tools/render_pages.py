#!/usr/bin/env python3
"""Render requested corpus pages for vision review.

Usage: python3 tools/render_pages.py OUTDIR "path.md:page" [...]
Prints the current Markdown text of each page and writes OUTDIR/NN.png.
"""
import os, re, sys, json, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANAT = os.path.expanduser('~/Documents/anatomy-needom-pdfs')
PHS = os.path.expanduser('~/Documents/PHS-and-BCH')
CACHE = os.path.join(ROOT, '.cache', 'pdf')
entries = {e['path']: e for e in json.load(open(os.path.join(ROOT, 'manifest.json')))}


def source_pdf(e):
    src = e.get('source_file')
    if not src:
        return None
    if e['source_root'] == 'anatomy-needom-pdfs':
        p = os.path.join(ANAT, src)
        return p if p.lower().endswith('.pdf') else None
    p = os.path.join(PHS, src)
    if p.lower().endswith('.pdf'):
        return p
    key = re.sub(r'[^A-Za-z0-9._-]+', '_', src)
    cached = os.path.join(CACHE, key + '.pdf')
    return cached if os.path.exists(cached) else None


def page_text(md, n):
    t = open(os.path.join(ROOT, md), encoding='utf-8').read()
    m = re.search(rf'^## (?:Page|Section) {n}\s*$', t, re.M)
    if not m:
        return '(no marker)'
    rest = t[m.end():]
    nxt = re.search(r'^## (?:Page|Section) \d+\s*$', rest, re.M)
    return rest[:nxt.start() if nxt else len(rest)].strip()


def main(outdir, specs):
    os.makedirs(outdir, exist_ok=True)
    for i, spec in enumerate(specs, 1):
        md, _, pg = spec.rpartition(':')
        pg = int(pg)
        e = entries[md]
        pdf = source_pdf(e)
        print(f'--- {i}: {md} page {pg} | {pdf}')
        print(page_text(md, pg)[:1200])
        if not pdf:
            print('  !! no pdf')
            continue
        subprocess.run(['pdftoppm', '-f', str(pg), '-l', str(pg), '-r', '150',
                        '-scale-to', '1500', '-png', '-singlefile', pdf,
                        os.path.join(outdir, f'{i:02d}')], capture_output=True)
    print('rendered to', outdir)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
