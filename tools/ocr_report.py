#!/usr/bin/env python3
"""Rank OCR pages by Tesseract confidence and write OCR-QUEUE.md."""
import os, json, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCORES = os.path.join(ROOT, '.ocr-scores.jsonl')
OUT = os.path.join(ROOT, 'ocr-report.md')
THRESH = float(os.environ.get('OCR_LOW', '0.50'))

rows = [json.loads(l) for l in open(SCORES)]
entries = json.load(open(os.path.join(ROOT, 'manifest.json')))
by_file = {os.path.splitext(e['file'])[0]: e for e in entries}

pages = [r for r in rows if os.path.splitext(r['file'])[0] in by_file and r['words'] >= 5]
by = collections.defaultdict(list)
for r in pages:
    by[os.path.splitext(r['file'])[0]].append(r)

verified = {os.path.splitext(e['file'])[0] for e in entries if e.get('verified_transcription')}
stats = []
for f, v in by.items():
    if f in verified:
        continue
    stats.append((sum(x['conf'] for x in v) / len(v), len(v),
                  sum(1 for x in v if x['conf'] < THRESH), f))
stats.sort()

low_pages = sorted(((r['conf'], r['file'], r['page'], r['words']) for r in pages
                    if r['conf'] < THRESH))[:300]

lines = ['# OCR quality report', '',
         f'Confidence comes from Tesseract on every OCR page ({len(pages)} pages scored). '
         'Typed slides with figures often score low without being wrong; a page below 30% '
         'usually means handwriting, a photo of a screen, or a diagram with labels.', '',
         '## Worst documents', '',
         '| Mean conf | OCR pages | Pages under 50% | File | Path |', '|---|---:|---:|---|---|']
for c, n, low, f in stats[:40]:
    e = by_file[f]
    lines.append(f'| {c*100:.0f}% | {n} | {low} | {f} | `{e["path"]}` |')

lines += ['', '## Worst pages (vision queue)', '',
          'Open the source page, compare with the Markdown, patch the text, then rerun the manifest.',
          '', '| Conf | File | Page | Words |', '|---|---|---:|---:|']
for c, f, p, w in low_pages[:200]:
    lines.append(f'| {c*100:.0f}% | `{by_file[os.path.splitext(f)[0]]["path"]}` | {p} | {w} |')

lines += ['', '## How to patch', '',
          'Write one JSON object per line to a `.jsonl` file:',
          '```json',
          '{"file": "anatomy/Some lecture.md", "page": 12, "text": "corrected page text"}',
          '```',
          'Then run `python3 tools/patch_md.py edits.jsonl` and rebuild with '
          '`tools/build_manifest.py`, `tools/build_all_notes.py`.']

open(OUT, 'w').write('\n'.join(lines) + '\n')
print(f'wrote ocr-report.md: {len(stats)} documents, {len(low_pages)} worst pages listed')
