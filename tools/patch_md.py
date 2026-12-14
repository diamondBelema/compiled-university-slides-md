#!/usr/bin/env python3
"""Apply page-level corrections from a JSONL file.

Each line: {"file": "anatomy/X.md", "page": 12, "text": "corrected text"}
`page` can also be a `Section` marker for Word sources.
"""
import os, re, json, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def patch(text, page, new):
    pat = re.compile(rf'^(## (?:Page|Section) {page})[ \t]*$', re.M)
    m = pat.search(text)
    if not m:
        return None
    start = m.end()
    nxt = re.search(r'^## (?:Page|Section) \d+[ \t]*$', text[start:], re.M)
    end = start + nxt.start() if nxt else len(text)
    body = '\n\n' + new.strip() + '\n\n'
    return text[:start] + body + text[end:]


def main(path):
    edits = [json.loads(l) for l in open(path) if l.strip()]
    applied = missing = 0
    cache = {}
    for e in edits:
        f = e['file']
        full = f if os.path.isabs(f) else os.path.join(ROOT, f)
        if full not in cache:
            cache[full] = open(full, encoding='utf-8', errors='replace').read()
        out = patch(cache[full], e['page'], e['text'])
        if out is None:
            print(f'MISS {f} page {e["page"]}')
            missing += 1
        else:
            cache[full] = out
            applied += 1
    for full, text in cache.items():
        open(full, 'w').write(text)
    print(f'applied {applied}, missing {missing}, files {len(cache)}')


if __name__ == '__main__':
    main(sys.argv[1])
