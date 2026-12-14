#!/usr/bin/env python3
"""Concatenate the corpus into ALL-NOTES.md with a table of contents."""
import os, re, json, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
entries = json.load(open(os.path.join(ROOT, 'manifest.json')))

by_course = collections.defaultdict(list)
for e in entries:
    by_course[e['course']].append(e)

out = ['# University Slides — All Notes', '',
       f'{len(entries)} documents, text-only, page markers preserved. '
       'Generated from the per-lecture files; edit those, not this.', '',
       '## Contents', '']
for c in sorted(by_course):
    out += [f'### {c} ({len(by_course[c])})', '']
    for e in sorted(by_course[c], key=lambda e: e['path'].lower()):
        out.append(f"- {e['title']} — `{e['path']}`")
    out.append('')

for c in sorted(by_course):
    out += ['', f'# {c}', '']
    for e in sorted(by_course[c], key=lambda e: e['path'].lower()):
        body = open(os.path.join(ROOT, e['path']), encoding='utf-8', errors='replace').read()
        # demote the document H1 to H2 so the course stays the top level
        body = re.sub(r'^# ', '## ', body, count=1)
        out += [f'<!-- {e["path"]} -->', body.rstrip(), '', '---', '']

text = '\n'.join(out).rstrip() + '\n'
open(os.path.join(ROOT, 'ALL-NOTES.md'), 'w').write(text)
print(f'wrote ALL-NOTES.md: {len(text)/1e6:.2f} MB, {len(entries)} documents')
