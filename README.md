# University Slides — Markdown Notes

Text-only Markdown notes extracted from 119 anatomy lecture PDFs (1st–3rd semester: gross anatomy, histology, embryology, genetics, neuroanatomy). Page markers are kept, and text baked into slide images was OCR'd.

**Start here:** [`MANIFEST.md`](MANIFEST.md) (human-readable index) or [`manifest.json`](manifest.json) (machine-readable). Agents can also read [`llms.txt`](llms.txt).

## What's here

| File | Purpose |
|---|---|
| `MANIFEST.md` / `manifest.json` | Index: area, region, level, semester, page count, ~tokens, topics, near-duplicates |
| `llms.txt` | Short agent entry point with raw URLs |
| `ALL-NOTES.md` | Everything in one file with a table of contents (large; single-upload use) |
| `<Lecture>.md` | One file per lecture, `## Page N` matching the source slides |

## Using it from an agent

1. Fetch `MANIFEST.md` / `manifest.json`.
2. Pick the files whose `area` / `topics` / `region` match the question.
3. Fetch raw text: `https://raw.githubusercontent.com/diamondBelema/university-slides-md/main/<file>`
4. Cite as `<title>, page N`.

## Caveats

- Images are intentionally omitted; this corpus is for AI context, not for reading diagrams.
- OCR text from image-only slides may contain errors, especially on handwritten pages.
- Source PDFs: [university-slides](https://github.com/diamondBelema/university-slides).

See [NOTICE.md](NOTICE.md) for rights and usage.
