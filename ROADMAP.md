# Roadmap / future prospects

Living backlog so nothing gets forgotten. Corpus snapshot at writing:
583 docs, 18,503 pages, 2.74M tokens (builder-regenerated counts in
`manifest.json` are authoritative). MCP live at
`https://diamondbelema-slides-mcp.hf.space/mcp` (5 tools:
`search_notes`, `get_page`, `list_documents`, `browse_topics`,
`corpus_stats`).

## Content queues (vision/OCR)

Staging: `~/Documents/mth-queue/` (MTH decks + 20-image batches),
`~/Documents/vision-queue/` (physics batches, past-question JPGs,
MTH symlinks). Prompt: `~/Documents/mth-queue/PROMPT.md`.
Returns go in the deck/batch folder; patch + rebuild + commit per return.

- [ ] MTH 102 residuals: `Slides.9 APPLICATIONS` p20; sparse-typed decks
      (`Tutorial Slides`, `Slides 4`, `Slides.2pptx 1`, `Slides.Integration`
      130pp — fragmented typed text, triage before queueing)
- [ ] Physics lecture decks: `vision-queue/physics/` phy101-batch-01..11
      (201 candidates incl. 95 image-only), phy102-batch-01..11 (206).
      Feed one deck per agent run (batch-10 showed adjacent-deck heading
      shift); verify first page of each deck segment against its image.
- [ ] Mediocre JPGs: `vision-queue/past-jpgs-batches/` jpgs-batch-01..02
      (33 files, mostly GST 112 past questions)
- [ ] MTH 101: complete (s3–s10 all done). MTH 102 candidate pages:
      essentially complete except app9 p20 + residuals above.

## MCP improvements

- [ ] Search relevance: phrase boosting, exact-phrase bonus, synonym
      expansion (e.g. GFR ↔ glomerular filtration), verified/textbook boost
- [ ] Extra `search_notes` filters: `topic_path` contains, `level`,
      `verified_only`
- [ ] Heading-level search (index slide headings; return section titles)
- [ ] Keep-warm ping for the free HF Space (sleeps when idle; first call
      20–60s) or migrate to always-on hosting
- [ ] Per-buyer token auth + rate limits (see parked product item)

## Course outlines (new, 2026-12-15)

Sources in `~/Downloads/course-outlines/`:
- `Medicine and Dentistry-CCMAS 2023-FINAL.pdf` (275pp, NUC curriculum,
  CC-BY-SA 3.0 IGO — publishable with attribution): per-level course
  tables + content outlines for the whole MBBS programme
- `course allocation 2026-2027 1st semester` (10pp, Physiology dept:
  BSc 200/300/400 + MBBS 200/300 with lecturers + content bullets)

Ideas:
- [x] Ingest both as corpus docs under `course-outlines/` (attribution
      headers; CCMAS is CC-BY-SA) — done 2026-12-15
- [x] MCP `get_course_outline(course_code)`: CCMAS entry (260 courses
      parsed into `mcp-server/outlines.json`), code-matched coverage,
      keyword-related fallback, textbook sections for physiology,
      allocation bullets with zero hits returned as gaps — live
- [ ] Gap analysis report: syllabus topics with no corpus coverage →
      targeted acquisition list (Slidraa/library requests) — tool
      support exists (`gaps` field); full sweep report pending
- [~] Align `topic_path` taxonomy with official course codes/content —
      CCMAS levels now override manifest `level` by code; full topic
      alignment pending
- [ ] Auto-generated study paths: outline bullet → best corpus pages

## Project additions

- [ ] OCR confidence scores for JPG-origin docs (currently null;
      extend `ocr_conf.py` coverage so `ocr-report.md` flags them)
- [ ] De-duplicate/canonicalise near-duplicate groups (38 in 100-level;
      MTH 102 integration cluster overlaps heavily)
- [ ] GitHub Pages browser over the manifest topic tree (no-MCP access)
- [ ] CI drift check: rebuild manifest in GitHub Actions, fail on diff
- [ ] Flashcard/Anki export from Q&A docs (COS 101, GST, textbook Q&A)
- [ ] Textbook two-column reading-order improvement (raw-mode test)

## Parked / later

- [ ] One-time-access product gate (single-use redeem links → per-buyer
      MCP token, watermarked downloads, payment webhook minting).
      Design agreed 2026-12-15; build on request. See git history /
      chat: Supabase token store (hashed codes, burn-on-redeem,
      24–72h expiry), Gumroad license keys or Paystack webhook mint.
- [ ] Rename local folder `~/Documents/anatomy-notes-md` →
      `compiled-university-slides-md` (safe now: all tools resolve
      paths relative to themselves; cosmetic only)
- [ ] Revoke HF tokens after each deploy (they are posted in chat;
      the Space never needs them at runtime)
