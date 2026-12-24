# University Slides — Markdown Notes

[![M8ven Score](https://m8ven.ai/badge/mcp/diamondbelema/compiled-university-slides-md)](https://m8ven.ai/mcp/diamondbelema/compiled-university-slides-md?s=readme)

Text-only Markdown notes from **572 lecture documents** (17,414 slides/pages, about 2.01M tokens)
for a Nigerian medical degree (100–300 level): anatomy, biochemistry, physiology, community
medicine, 100-level basic sciences, plus a bank of past exam questions. Page markers are kept,
and text baked into slide images was OCR'd.

**Start here:** [`MANIFEST.md`](MANIFEST.md) (human-readable index) or [`manifest.json`](manifest.json)
(machine-readable). Agents can read [`llms.txt`](llms.txt) first.

## What's here

| Folder | Documents | Contents |
|---|---:|---|
| `anatomy/` | 124 | Gross anatomy, histology, embryology, genetics, neuroanatomy (200 and 300 level) |
| `biochemistry/` | 58 | Amino acids, carbohydrates, lipids, nucleic acids, nutrition, 300-level special topics |
| `physiology/` | 65 | Blood, cardiovascular, respiratory, renal, GIT, neuro, endocrine, pathophysiology |
| `community-medicine/` | 19 | Epidemiology, demography, environmental health, research methods |
| `exam-questions/` | 43 | Past papers (photos, OCR'd) and MCQ collections |
| `100-level/` | 261 | BIO, CHM, PHY, MTH, COS, GST, MED, LSI — lecture slides, handouts, past questions |
| `misc/` | 2 | Mixed 300-level talks that fit no course folder |

Other files:

| File | Purpose |
|---|---|
| `MANIFEST.md` / `manifest.json` | Index: course, area, region, level, pages, ~tokens, topics, OCR confidence, duplicates |
| `llms.txt` | Short agent entry point with layout and raw URLs |
| `ALL-NOTES.md` | Everything in one file with a table of contents (large; single-upload use) |
| `ocr-report.md` | OCR pages ranked by confidence, for spot-checking |
| `HANDWRITTEN.md` | Handwritten/scanned sources staged outside the repo |

## Using it from an agent

1. Fetch `MANIFEST.md` or `manifest.json`.
2. Pick the smallest set of files whose `course` / `topics` / `region` match the question.
3. Fetch raw text: `https://raw.githubusercontent.com/diamondBelema/compiled-university-slides-md/main/<path>`
4. Cite as `<title>, page N` (`## Page N` marks the source slide; Word sources use `## Section N`).
5. Or query by MCP server (token-light search + single-page fetch), publicly hosted at
   `https://diamondbelema-slides-mcp.hf.space/mcp` — see `mcp-server/`.

Near-duplicates are not deleted; `near_duplicate_of` points at the more complete copy.

## OCR quality

Every OCR page was scored with Tesseract confidence. `manifest.json` carries `ocr_confidence`
(mean, 0–1) and `low_confidence_pages` per document, and [`ocr-report.md`](ocr-report.md) ranks
the worst pages. Low confidence usually means a figure-heavy typed slide, not a broken page;
handwriting was removed instead of guessed at (see [`HANDWRITTEN.md`](HANDWRITTEN.md)).

Thirty documents are human-verified transcriptions (handwritten notes and vision-transcribed
photos), marked `verified_transcription` in the manifest.

## Reproducing

| Tool | Job |
|---|---|
| `tools/office2md.py` | PPTX/PPT/DOCX/PDF → page-marked Markdown with LaTeX equations; renders + OCRs image-only slides |
| `tools/render_pages.py` | Render source pages to images for vision review |
| `tools/reocr_empty.py` | Second-pass OCR for blank/near-empty pages |
| `tools/ocr_conf.py` | Tesseract confidence for every OCR page (resumable) |
| `tools/build_phs.py` | Course routing, cache, batch conversion for the non-anatomy tree |
| `tools/build_manifest.py` | Rebuilds `manifest.json`, `MANIFEST.md`, `llms.txt` |
| `tools/build_all_notes.py` | Rebuilds `ALL-NOTES.md` |
| `tools/ocr_report.py` | Rebuilds `ocr-report.md` |
| `tools/patch_md.py` | Applies page-level corrections from JSONL |

Sources live in `~/Documents/anatomy-needom-pdfs` (anatomy originals), `~/Documents/PHS-and-BCH`
(physio/biochem originals) and `~/Documents/Slidraa/100 Level` (100-level originals).
`source_file` in the manifest points at one of them.

## Caveats

- Images are intentionally omitted; this corpus is for AI context and retrieval, not for reading diagrams.
- OCR text may contain errors, especially on low-confidence pages.
- Past-paper photos are OCR'd from phone pictures, so expect the most noise there.
- Slides are the lecturers' work. See [NOTICE.md](NOTICE.md).

Companion PDFs: [university-slides](https://github.com/diamondBelema/university-slides).
