# Vision queue — maths decks with equation images

MTH 101/102 PowerPoint decks store most equations as **images**, so text
extraction captures only titles/footers (MTH 101 averages ~60 chars/page
vs ~200+ for normal decks). These pages need vision transcription:
render the deck to PDF, read the page images, and patch the Markdown
with `tools/patch_md.py` (JSONL: `{"file", "page", "text"}`), writing
formulas as LaTeX `$…$`. Then rebuild the manifest.

**Candidate pages** = slide contains picture(s) and extracted text
(footer excluded) is under 200 chars.

## MTH 101 (284 candidate pages)

| Deck | Pages | Candidates | Status |
|---|---:|---:|---|
| MTH 101 Slides.9pptx | 46 | 43 | done — agent return (31–46) + vision fill (4–30) |
| MTH 101 Slides 5 | 75 | 72 | done — OCR-agent return applied (all 75 pages; p40 vision-filled) |
| MTH 101 Slides 3(1) | 42 | 39 | done — OCR-agent return applied (all 42 pages) |
| MTH 101 Slides.6 | 42 | 39 | done — OCR-agent return applied (pages 4–42) |
| MTH 101 Slides 4 | 41 | 38 | done — OCR-agent return applied (pages 4–41; 1–3 front matter as extracted) |
| MTH 101 Slides.10pptx. | 30 | 27 | done — agent batches 1–2 |
| MTH 101 Slides 7 | 29 | 26 | done — agent batches 2–3 |

## MTH 102 (256 candidate pages, incl. one duplicate deck)

| Deck | Pages | Candidates | Status |
|---|---:|---:|---|
| MTH 102 Slides.3pptx (1) | 133 | 110 | queued — duplicate of Comprehensive/PDFpptx twins; fix one canonical only |
| MTH 102 Slides.Integration 1ptx | 35 | 31 | partial — agent batches 5 done pp21–35; rest queued |
| MTH 102 Slides.2pptx (2) | 35 | 30 | done — agent batches 8–10 + p27 vision fill |
| MTH 102 Slides 1 (1) | 49 | 28 | done — agent batches 7–8 (all candidates) |
| MTH 102 Slides Integration 2 | 27 | 24 | done — agent batches 5–6 + p8 vision fill |
| Chisegum Owhoeli MTH 102 Slides | 21 | 8 | done — agent batches 3–4 |
| MTH 102 Slides | 48 | 6 | done — vision-verified (agent batch-10 headings were shifted; corrected manually) |
| MTH 102 Slides.Integration | 130 | 4 | done — agent batch 7 (all 4 candidates; deck remains sparse-typed overall) |
| MTH 102 Slides 1 / Slides 5 / INT APPLICATIONS / Slides.3pptx Comprehensive / Slides.9 APPLICATIONS | 35–133 | 3 each | Slides 1, Slides 5, INT APPLICATIONS, Comprehensive done (batches 5–10, s5/slides verified manually after agent heading shift); Slides.9 APPLICATIONS p20 remains |

MTH 102 `Slides.3 PDFpptx` extracts well already (avg ~208 chars/page,
0 candidates) and needs no vision pass.

## Method

```bash
soffice --headless --convert-to pdf --outdir /tmp/<deck> <deck.pptx>
pdftoppm -png -r 150 /tmp/<deck>/<deck>.pdf /tmp/<deck>/p
# read the candidate page images, write a JSONL of replacements
python3 tools/patch_md.py batch.jsonl
python3 tools/build_manifest.py && python3 tools/build_all_notes.py
```

## External OCR-agent workflow (preferred)

Same pages, but rendered once into labeled batches for an external OCR
agent (faster than in-session vision reads):

- Staging (outside repo): `~/Documents/mth-queue/`
  - `decks/<slug>/pNNN.jpg` — candidate page images per deck
  - `batches/batch-NN/` — 20 images each, filenames `<slug>--pNNN.jpg`
    encode deck + slide number, so returned headings map straight back
  - `PROMPT.md` — copy-paste prompt for the OCR agent
  - `returns/` — drop each batch's returned Markdown here
- Send a batch + the prompt to the OCR agent, save its Markdown under
  `returns/`, and the pages get patched into the corpus from the
  `## <slug>--pNNN` headings.
