# Handwritten and scanned documents (all transcribed)

All eight handwritten/scanned sources that OCR could not handle reliably have now been
transcribed by hand and are back in the corpus (below). Their source scans remain outside
the repo in `~/Documents/anatomy-handwritten/` (with page images in `scanned-pages/`), and
the two WhatsApp photo sets in `~/Documents/vision-queue/`; nothing is currently staged
awaiting transcription.

These documents have been transcribed by hand and are back in the corpus, marked
`human-verified` in the manifest:

- `anatomy/Cervical vertebrae.md`
- `biochemistry/amino-acid-chemistry/Amino acid and nitrogen metabolism (handwritten notes).md`
  (transcription of the Batch3 + Final scans, 19 sections, 2,678 words)
- `biochemistry/amino-acid-chemistry/Nitrogen Metabolism and Amino Acid Biosynthesis (handwritten notes).md`
  (fuller Batch 3 transcription, 9 sections, 1,681 words; complements the entry above)
- `biochemistry/nucliec-acid/DNA RNA conformations and modifications (handwritten notes).md`
  (transcription of the 48 photographed DNA/RNA slides, 48 pages, 3,597 words)
- `anatomy/Kidney, Ureter and Suprarenal Glands (handwritten notes).md`
  (transcription of the handwritten kidney/ureter note, 12 pages, 2,164 words;
  split into 3 sections at the kidneys/ureter/suprarenal headings)
- `anatomy/Surface Anatomy of the Neck (handwritten notes).md`
  (transcription of the handwritten anatomy lecturer note, 14 pages, 2,403 words;
  split into 4 sections at the surface-marking/fascial-planes/superficial-muscles headings)
- `anatomy/Mandible and Muscles of Mastication (handwritten notes).md`
  (transcription of the 7 WhatsApp note photos IMG-20261226-WA0004–WA0010, in original
  note order)
- `anatomy/Fetal Circulation and Heart Development (handwritten notes).md`
  (29-page transcription in original note order from two WhatsApp batches:
  IMG-20261228-WA0092–WA0105 except the WA0104 duplicate of original p14 supplies pages
  1–13, and IMG-20261226-WA0012–WA0027 supplies pages 14–29)

Everything else that scored low (e.g. `Histology of Trachea and Lungs`, `PHALLUS ANATOMY`,
`ANTERIOR TRIANGLE OF THE NECK`) was checked visually and is ordinary typed slides with large
figures — the text is correct, only the OCR confidence is low. Those pages are listed in
[`ocr-report.md`](ocr-report.md) for a vision spot-check, not for re-OCR.

## Returning manual OCR

See `~/Documents/anatomy-handwritten/README.md`. Text files go in `ocr-output/`, one per
document, with `## Page N` markers; then `tools/patch_md.py` merges them and the document
rejoins the corpus with a `human-verified OCR` note.
