# Handwritten and scanned documents (staged, not in the corpus)

These five sources could not be extracted reliably with OCR — they are handwriting or photos of
projected slides, so their text in the corpus would be noise. They are kept outside the repo in
`~/Documents/anatomy-handwritten/` with page images, so they can be run through a better OCR
(phone scanner app, Google Lens, Adobe Scan) and merged back later.

| Document | Pages | Why it is staged | Mean OCR confidence |
|---|---:|---|---:|
| Kidney and ureter note | 13 | Handwritten note | 35% |
| Anatomy lecturer note | 15 | Handwritten/annotated note | 40% |
| Biochemistry_Notes_Batch3 | 11 | Scanned handwritten pages (amino acid metabolism) | not in corpus |
| Biochemistry_Notes_Final | 20 | Scanned handwritten pages (amino acid metabolism) | not in corpus |
| DNA_RNA_by_DVC | 48 | Photos of projected DNA/RNA slides | not in corpus |

Two documents have been transcribed by hand and are back in the corpus, marked
`human-verified` in the manifest:

- `anatomy/Cervical vertebrae.md`
- `biochemistry/amino-acid-chemistry/Amino acid and nitrogen metabolism (handwritten notes).md`
  (transcription of the Batch3 + Final scans, 19 sections, 2,678 words)

`DNA RNA by DVC` is photos of projected slides rather than notes; its machine OCR was too noisy
to keep, so it is staged here for a manual pass.

Everything else that scored low (e.g. `Histology of Trachea and Lungs`, `PHALLUS ANATOMY`,
`ANTERIOR TRIANGLE OF THE NECK`) was checked visually and is ordinary typed slides with large
figures — the text is correct, only the OCR confidence is low. Those pages are listed in
[`ocr-report.md`](ocr-report.md) for a vision spot-check, not for re-OCR.

## Returning manual OCR

See `~/Documents/anatomy-handwritten/README.md`. Text files go in `ocr-output/`, one per
document, with `## Page N` markers; then `tools/patch_md.py` merges them and the document
rejoins the corpus with a `human-verified OCR` note.
