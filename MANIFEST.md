# Manifest

667 lecture documents across 8 courses: text-only, page-aligned to the sources.

## How an agent should use this

1. Read this file or `manifest.json` first — do not load `ALL-NOTES.md` unless you need everything.
2. Pick the smallest set of files by `course` / `area` / `topics` / `region` that answers the question.
3. Fetch raw Markdown from `https://raw.githubusercontent.com/diamondBelema/compiled-university-slides-md/main/<path>`.
4. Cite findings as `<title>, page N` using the `## Page N` markers (Word sources use `## Section N`).

## Fields (manifest.json)

| Field | Meaning |
|---|---|
| `path` | Markdown file path in the repo, e.g. `anatomy/...md` |
| `file` | Filename only |
| `title` | Document title (from the H1) |
| `course` | Anatomy, Biochemistry, Physiology, Community Medicine, Exam Questions, Misc |
| `area` | Anatomy sub-discipline (Gross, Histology, Embryology, Neuroanatomy, Genetics) |
| `region` | Body region or course topic folder |
| `level` | 200 or 300 level (null if unknown) |
| `semester` | 1 or 2 (null if unknown) |
| `course_code` | ANA/BCH/PHS/COM code when stated in the filename |
| `pages` | Slide/page count (markers match this) |
| `text_pages` / `ocr_pages` | Pages with native text vs OCR of images |
| `tokens_est` | Rough token estimate (characters ÷ 4) |
| `topics` | Systems/topics for retrieval filtering |
| `ocr_confidence` | Mean Tesseract confidence of OCR pages (0–1) |
| `low_confidence_pages` | OCR pages under 50% confidence |
| `verified_transcription` | True when a human corrected the OCR text |
| `near_duplicate_of` | Canonical path when this is a less complete copy |
| `source_file` | Original file in `anatomy-needom-pdfs` or `PHS-and-BCH` |

## Summary

| Course | Files | Pages | ~Tokens |
|---|---:|---:|---:|
| 100 Level | 261 | 4,955 | 679,229 |
| Anatomy | 163 | 7,395 | 984,563 |
| Biochemistry | 58 | 2,434 | 290,303 |
| Community Medicine | 19 | 677 | 81,723 |
| Course Outlines | 2 | 285 | 188,612 |
| Exam Questions | 43 | 321 | 95,616 |
| Misc | 2 | 67 | 5,896 |
| Physiology | 119 | 4,113 | 2,072,624 |
| **All** | **667** | **20,247** | **4,398,566** |

## 100 Level (261 files)

| Path | Area | Region / Topic | Level | Sem | Pages | ~Tokens | OCR conf | Topics |
|---|---|---|---:|---:|---:|---:|---:|---|
| `100-level/1-first-semester/BIO 101 - General Biology/Lecture Slides/1a Cell Struct And Fxn 1.md` |  | First Semester | 100 | 1 | 22 | 1,502 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Lecture Slides/1c Cell Str And Fxn 1.md` |  | First Semester | 100 | 1 | 39 | 2,259 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Lecture Slides/2 Cell Interations 1.md` |  | First Semester | 100 | 1 | 19 | 1,343 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Lecture Slides/3 Xtics Of Living Things.md` |  | First Semester | 100 | 1 | 39 | 3,050 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Lecture Slides/6 General Reproduction.md` |  | First Semester | 100 | 1 | 31 | 2,670 | — | reproductive |
| `100-level/1-first-semester/PHY 101 - General Physics/Past Questions/Phy I0i Ca22.md` |  | First Semester | 100 | 1 | 2 | 823 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Past Questions/BIO 101- 20201028 194108 Copy.md` |  | First Semester | 100 | 1 | 1 | 397 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Past Questions/BIO 101- 20201028 194117 Copy.md` |  | First Semester | 100 | 1 | 1 | 466 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Past Questions/BIO 101- IMG 20220509 WA0023.md` |  | First Semester | 100 | 1 | 1 | 74 | human | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Past Questions/BIO 101- IMG 20220509 WA0024.md` |  | First Semester | 100 | 1 | 1 | 101 | human | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Past Questions/BIO 101- IMG 20220509 WA0025.md` |  | First Semester | 100 | 1 | 1 | 180 | human | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Past Questions/BIO 101-20201028 194046 Copy.md` |  | First Semester | 100 | 1 | 1 | 474 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Past Questions/BIO 101-20201028 194128 Copy.md` |  | First Semester | 100 | 1 | 1 | 413 | — | general |
| `100-level/1-first-semester/BIO 107 - Biology Practical/Lecture Slides/BIOLOGICAL DRAWINGS 1.md` |  | First Semester | 100 | 1 | 23 | 2,135 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Other Resources/Biology.md` |  | First Semester | 100 | 1 | 22 | 1,484 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Lecture Slides/BL 3 HEREDITY AND EVOLUTION 091915.md` |  | First Semester | 100 | 1 | 41 | 2,851 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Lecture Slides/BL 3a Cell.md` |  | First Semester | 100 | 1 | 20 | 1,338 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Lecture Slides/BL 3b Cell Str And Fxn 2.md` |  | First Semester | 100 | 1 | 34 | 2,284 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Lecture Slides/BL 3c Cell Str And Fxn 1.md` |  | First Semester | 100 | 1 | 39 | 2,259 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Lecture Slides/BL 4 Cell Interations.md` |  | First Semester | 100 | 1 | 16 | 1,128 | — | general |
| `100-level/1-first-semester/CHM 101 - General Chemistry/Past Questions/Chem C.A 1 And 2 Questions.md` |  | First Semester | 100 | 1 | 1 | 146 | — | general |
| `100-level/1-first-semester/CHM 101 - General Chemistry/Past Questions/Chemistry QA SamuelSunny.md` |  | First Semester | 100 | 1 | 19 | 14,981 | — | general |
| `100-level/1-first-semester/CHM 101 - General Chemistry/Past Questions/CHM101 107 QA StudyGuide SamuelSunny.md` |  | First Semester | 100 | 1 | 22 | 14,968 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Lecture Slides/Chromosomes LN (1) Pdf Version 1.md` |  | First Semester | 100 | 1 | 23 | 1,878 | — | genetics |
| `100-level/1-first-semester/GST 111 - Communication in English/Lecture Slides/Collocations.md` |  | First Semester | 100 | 1 | 9 | 541 | — | general |
| `100-level/1-first-semester/GST 111 - Communication in English/Lecture Slides/Comprehension Skills 015130 (1).md` |  | First Semester | 100 | 1 | 22 | 2,822 | — | general |
| `100-level/1-first-semester/GST 111 - Communication in English/Lecture Slides/Concord.md` |  | First Semester | 100 | 1 | 43 | 3,952 | — | general |
| `100-level/1-first-semester/LSI 109 - Use of Library/Lecture Slides/Copyright And Its Implications.md` |  | First Semester | 100 | 1 | 28 | 2,383 | — | general |
| `100-level/1-first-semester/COS 101 - Introduction to Computer Science/Handouts/COS 101 First 34 Pages Questions And Answers.md` |  | First Semester | 100 | 1 | 3 | 937 | — | general |
| `100-level/1-first-semester/COS 101 - Introduction to Computer Science/Lecture Slides/COS 101 Slides.md` |  | First Semester | 100 | 1 | 44 | 20,704 | — | general |
| `100-level/1-first-semester/COS 101 - Introduction to Computer Science/Past Questions/COS101 QA StudyGuide (1).md` |  | First Semester | 100 | 1 | 32 | 16,203 | — | general |
| `100-level/1-first-semester/GST 111 - Communication in English/Lecture Slides/English Word Classes WEEK 2A.md` |  | First Semester | 100 | 1 | 55 | 5,048 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Lecture Slides/GENE Lecure Notes Pdf Version.md` |  | First Semester | 100 | 1 | 23 | 2,458 | — | general |
| `100-level/1-first-semester/BIO 101 - General Biology/Lecture Slides/GENE QA SamuellSunny.md` |  | First Semester | 100 | 1 | 14 | 5,387 | — | general |
| `100-level/1-first-semester/MED 111 - History of Medicine/Handouts/H Med Practice Questions.md` |  | First Semester | 100 | 1 | 5 | 2,904 | — | general |
| `100-level/1-first-semester/MED 111 - History of Medicine/Lecture Slides/HISTORY OF MEDICINE (MED 111). Edited 1.md` |  | First Semester | 100 | 1 | 82 | 11,372 | — | general |
| `100-level/1-first-semester/MED 111 - History of Medicine/Handouts/History Of Medicine QA Guide.md` |  | First Semester | 100 | 1 | 32 | 12,335 | — | general |
| `100-level/1-first-semester/MED 111 - History of Medicine/Handouts/History Of Medicine QA SamuelSunny.md` |  | First Semester | 100 | 1 | 31 | 14,836 | — | general |
| `100-level/1-first-semester/CHM 101 - General Chemistry/Past Questions/IMG 20201018 150925 258.md` |  | First Semester | 100 | 1 | 1 | 388 | — | general |
| `100-level/1-first-semester/CHM 101 - General Chemistry/Past Questions/IMG 20210623 WA0005.md` |  | First Semester | 100 | 1 | 1 | 259 | — | general |
| `100-level/1-first-semester/CHM 101 - General Chemistry/Past Questions/IMG 20210623 WA0006.md` |  | First Semester | 100 | 1 | 1 | 288 | — | general |
| `100-level/1-first-semester/CHM 101 - General Chemistry/Past Questions/IMG 20210624 WA0018.md` |  | First Semester | 100 | 1 | 1 | 290 | — | general |
| `100-level/1-first-semester/CHM 101 - General Chemistry/Past Questions/IMG 20210704 140607 6.md` |  | First Semester | 100 | 1 | 1 | 1,545 | human | general |
| `100-level/1-first-semester/CHM 101 - General Chemistry/Past Questions/IMG 20210704 140613 6.md` |  | First Semester | 100 | 1 | 1 | 153 | — | general |
| `100-level/1-first-semester/CHM 101 - General Chemistry/Past Questions/IMG 20210704 140621 5.md` |  | First Semester | 100 | 1 | 1 | 863 | human | general |
| `100-level/1-first-semester/CHM 101 - General Chemistry/Past Questions/IMG 20210704 140700 3.md` |  | First Semester | 100 | 1 | 1 | 134 | — | general |
| `100-level/1-first-semester/CHM 101 - General Chemistry/Past Questions/IMG 20210704 140706 0.md` |  | First Semester | 100 | 1 | 1 | 474 | human | general |
| `100-level/1-first-semester/CHM 101 - General Chemistry/Past Questions/IMG 2436.md` |  | First Semester | 100 | 1 | 1 | 402 | — | general |
| `100-level/1-first-semester/COS 101 - Introduction to Computer Science/Lecture Slides/1.CSC101 Course Pamo.md` |  | First Semester | 100 | 1 | 15 | 9,641 | — | general |
| `100-level/1-first-semester/BIO 107 - Biology Practical/Lecture Slides/LAB HAZARD AND SAFETY.md` |  | First Semester | 100 | 1 | 28 | 4,487 | — | general |
| `100-level/1-first-semester/LSI 109 - Use of Library/Past Questions/LSI Practice Questions.md` |  | First Semester | 100 | 1 | 3 | 1,656 | — | general |
| `100-level/1-first-semester/MED 111 - History of Medicine/Handouts/MED111 Historical Dates Samuel Sunny.md` |  | First Semester | 100 | 1 | 12 | 6,626 | — | general |
| `100-level/1-first-semester/BIO 107 - Biology Practical/Lecture Slides/MICROSCOPY.md` |  | First Semester | 100 | 1 | 27 | 2,758 | — | general |
| `100-level/1-first-semester/MTH 101 - Elementary Mathematics/Lecture Slides/MTH 101 Slides 3(1).md` |  | First Semester | 100 | 1 | 42 | 3,191 | — | general |
| `100-level/1-first-semester/MTH 101 - Elementary Mathematics/Lecture Slides/MTH 101 Slides 4.md` |  | First Semester | 100 | 1 | 41 | 2,710 | — | general |
| `100-level/1-first-semester/MTH 101 - Elementary Mathematics/Lecture Slides/MTH 101 Slides 5.md` |  | First Semester | 100 | 1 | 75 | 5,295 | — | general |
| `100-level/1-first-semester/MTH 101 - Elementary Mathematics/Lecture Slides/MTH 101 Slides 7.md` |  | First Semester | 100 | 1 | 29 | 2,470 | — | general |
| `100-level/1-first-semester/MTH 101 - Elementary Mathematics/Lecture Slides/MTH 101 Slides.10pptx..md` |  | First Semester | 100 | 1 | 30 | 2,810 | — | general |
| `100-level/1-first-semester/MTH 101 - Elementary Mathematics/Lecture Slides/MTH 101 Slides.6.md` |  | First Semester | 100 | 1 | 42 | 3,075 | — | general |
| `100-level/1-first-semester/MTH 101 - Elementary Mathematics/Lecture Slides/MTH 101 Slides.9pptx.md` |  | First Semester | 100 | 1 | 46 | 3,686 | — | general |
| `100-level/1-first-semester/PHY 101 - General Physics/Lecture Slides/PAMO PHY101.md` |  | First Semester | 100 | 1 | 397 | 36,031 | — | general |
| `100-level/1-first-semester/PHY 101 - General Physics/Past Questions/PHY101 Solutions.md` |  | First Semester | 100 | 1 | 5 | 2,494 | — | general |
| `100-level/1-first-semester/GST 111 - Communication in English/Lecture Slides/Sound Patterns In English Week One.md` |  | First Semester | 100 | 1 | 56 | 4,819 | — | general |
| `100-level/1-first-semester/GST 111 - Communication in English/Lecture Slides/The English Sentence (Types) Week Four 125524.md` |  | First Semester | 100 | 1 | 14 | 1,184 | — | general |
| `100-level/1-first-semester/GST 111 - Communication in English/Lecture Slides/The English Sentence (Structure) Week 4 125528.md` |  | First Semester | 100 | 1 | 21 | 1,530 | — | general |
| `100-level/1-first-semester/GST 111 - Communication in English/Lecture Slides/WORD CLASSES THE CLOSED CLASS 010813.md` |  | First Semester | 100 | 1 | 43 | 3,328 | — | general |
| `100-level/1-first-semester/LSI 109 - Use of Library/Past Questions/Use Of Library QA Samuel Sunny.md` |  | First Semester | 100 | 1 | 34 | 14,895 | — | general |
| `100-level/2-second-semester/CHM 102 - General Chemistry II/Lecture Slides/25 26 CHEM 102 COURSE OUTLINE.md` |  | Second Semester | 100 | 2 | 1 | 388 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/2nd Test-IMG 20211009 121211 5 (1).md` |  | Second Semester | 100 | 2 | 1 | 471 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/2nd Test-IMG 20211009 121223 8 (1).md` |  | Second Semester | 100 | 2 | 1 | 336 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/2nd Test-IMG 20211009 121232 3 (1).md` |  | Second Semester | 100 | 2 | 1 | 328 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/2nd Test-IMG 20211109 WA0070 (1).md` |  | Second Semester | 100 | 2 | 1 | 419 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/2nd Test-IMG 20211109 WA0071 (1).md` |  | Second Semester | 100 | 2 | 1 | 248 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/2nd Test-IMG 20211109 WA0072 (1).md` |  | Second Semester | 100 | 2 | 1 | 316 | human | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/2nd Test-IMG 20211109 WA0073 (1).md` |  | Second Semester | 100 | 2 | 1 | 175 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/2nd Test-IMG 20211109 WA0083.md` |  | Second Semester | 100 | 2 | 1 | 338 | human | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/2nd Test-IMG 20211109 WA0084.md` |  | Second Semester | 100 | 2 | 1 | 162 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/2nd Test-IMG 20211109 WA0085.md` |  | Second Semester | 100 | 2 | 1 | 366 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/Bacteria LN 2 (1).md` |  | Second Semester | 100 | 2 | 27 | 3,047 | — | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102 CA 1.md` |  | Second Semester | 100 | 2 | 2 | 685 | — | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/Phy02 Pamo Ca2 202.md` |  | Second Semester | 100 | 2 | 1 | 649 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Lecture Slides/BASIC STRATEGIES OF COLONIAL DOMINATION.md` |  | Second Semester | 100 | 2 | 7 | 3,918 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Past Questions/Biology Exam. Subjectivedocx.md` |  | Second Semester | 100 | 2 | 12 | 9,181 | — | past questions |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/Bio 102 Updated.md` |  | Second Semester | 100 | 2 | 9 | 5,804 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 10 Germination(1).md` |  | Second Semester | 100 | 2 | 30 | 2,556 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 4 Intro To Animal Phyla.md` |  | Second Semester | 100 | 2 | 22 | 2,227 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 4 Thallophytes (1).md` |  | Second Semester | 100 | 2 | 37 | 2,386 | — | general ⧉ `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 6 Thallophytes (1).md` |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 5 Plant Tissues.md` |  | Second Semester | 100 | 2 | 25 | 1,933 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 5 Protista.md` |  | Second Semester | 100 | 2 | 25 | 2,137 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 6 Ciliophora.md` |  | Second Semester | 100 | 2 | 19 | 2,207 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 6 Thallophytes (1).md` |  | Second Semester | 100 | 2 | 37 | 2,387 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 6 Thallophytes (1) 1749228695960.md` |  | Second Semester | 100 | 2 | 37 | 2,386 | — | general ⧉ `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 6 Thallophytes (1).md` |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 7 Bryophytes.md` |  | Second Semester | 100 | 2 | 27 | 1,622 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 7 Eumatazoans.md` |  | Second Semester | 100 | 2 | 29 | 2,491 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 8 Nematods Molluscs (1).md` |  | Second Semester | 100 | 2 | 29 | 1,871 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 8 PTERIDOPHYTES 1.md` |  | Second Semester | 100 | 2 | 20 | 1,282 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 9 Spermetophyte.md` |  | Second Semester | 100 | 2 | 22 | 1,113 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 9 Spermetophyte 2.md` |  | Second Semester | 100 | 2 | 22 | 1,109 | — | general ⧉ `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 9 Spermetophyte.md` |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL10 Chordate Fish Amphibians.md` |  | Second Semester | 100 | 2 | 32 | 2,462 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL11 Reptilia.md` |  | Second Semester | 100 | 2 | 15 | 1,650 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL12 Annelids.md` |  | Second Semester | 100 | 2 | 21 | 2,064 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL12 Aves.md` |  | Second Semester | 100 | 2 | 13 | 1,256 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL14 Digestion And Absorbtion Mammals.md` |  | Second Semester | 100 | 2 | 29 | 1,868 | — | gastrointestinal physiology |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL15 Respiratory System.md` |  | Second Semester | 100 | 2 | 21 | 1,401 | — | respiratory, respiratory physiology |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL16 Circulatory System.md` |  | Second Semester | 100 | 2 | 29 | 1,504 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL2 Ani Diver 1.md` |  | Second Semester | 100 | 2 | 26 | 1,998 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL3 Diversity In Plants 1.md` |  | Second Semester | 100 | 2 | 36 | 2,390 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL9 Chordate Fish Amphibians.md` |  | Second Semester | 100 | 2 | 21 | 1,808 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/Bryophytes.md` |  | Second Semester | 100 | 2 | 24 | 1,617 | — | general |
| `100-level/2-second-semester/CHM 102 - General Chemistry II/Lecture Slides/CHEM 102 MADE EASY.md` |  | Second Semester | 100 | 2 | 5 | 854 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/Chisegum Owhoeli MTH 102 Slides.md` |  | Second Semester | 100 | 2 | 21 | 1,824 | — | general |
| `100-level/2-second-semester/CHM 102 - General Chemistry II/Handouts/CHM Answers.md` |  | Second Semester | 100 | 2 | 8 | 2,896 | — | general |
| `100-level/2-second-semester/CHM 102 - General Chemistry II/Handouts/CHM102 General Chemistry II.md` |  | Second Semester | 100 | 2 | 30 | 3,697 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/PAMO ONLINE MEDICAL SOCIOLOGY 1ST CA YEAR 1 2ND SEMESTER.md` |  | Second Semester | 100 | 2 | 2 | 881 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Past Questions/Q&A Fungi.md` |  | Second Semester | 100 | 2 | 18 | 13,190 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Past Questions/Questions On Ciliphora.md` |  | Second Semester | 100 | 2 | 2 | 1,328 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Handouts/FUNGI BIO102 StudyGuide.md` |  | Second Semester | 100 | 2 | 18 | 8,459 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Past Questions/IMG 20200601 WA0024.md` |  | Second Semester | 100 | 2 | 1 | 413 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0096.md` |  | Second Semester | 100 | 2 | 1 | 979 | human | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0097.md` |  | Second Semester | 100 | 2 | 1 | 110 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0098.md` |  | Second Semester | 100 | 2 | 1 | 85 | — | general ⧉ `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0028.md` |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0109.md` |  | Second Semester | 100 | 2 | 1 | 96 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0110.md` |  | Second Semester | 100 | 2 | 1 | 93 | — | general ⧉ `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0028.md` |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0111.md` |  | Second Semester | 100 | 2 | 1 | 125 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0112.md` |  | Second Semester | 100 | 2 | 1 | 117 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0113.md` |  | Second Semester | 100 | 2 | 1 | 116 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0114.md` |  | Second Semester | 100 | 2 | 1 | 103 | — | general ⧉ `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0015.md` |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0115.md` |  | Second Semester | 100 | 2 | 1 | 131 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0116.md` |  | Second Semester | 100 | 2 | 1 | 116 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 20200602 WA0354.md` |  | Second Semester | 100 | 2 | 1 | 334 | — | general ⧉ `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 4470.md` |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 20200602 WA0355.md` |  | Second Semester | 100 | 2 | 1 | 260 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 20200602 WA0356.md` |  | Second Semester | 100 | 2 | 1 | 294 | — | general ⧉ `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 4469.md` |
| `100-level/2-second-semester/CHM 102 - General Chemistry II/Past Questions/IMG 20201122 WA0004.md` |  | Second Semester | 100 | 2 | 1 | 318 | — | general |
| `100-level/2-second-semester/CHM 102 - General Chemistry II/Past Questions/IMG 20201122 WA0005.md` |  | Second Semester | 100 | 2 | 1 | 174 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0015.md` |  | Second Semester | 100 | 2 | 1 | 105 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0019.md` |  | Second Semester | 100 | 2 | 1 | 84 | — | general ⧉ `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0098.md` |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0020.md` |  | Second Semester | 100 | 2 | 1 | 129 | — | general ⧉ `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0115.md` |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0021.md` |  | Second Semester | 100 | 2 | 1 | 116 | — | general ⧉ `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0113.md` |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0022.md` |  | Second Semester | 100 | 2 | 1 | 416 | human | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0023.md` |  | Second Semester | 100 | 2 | 1 | 134 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0024.md` |  | Second Semester | 100 | 2 | 1 | 125 | — | general ⧉ `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0111.md` |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0025.md` |  | Second Semester | 100 | 2 | 1 | 119 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0026.md` |  | Second Semester | 100 | 2 | 1 | 117 | — | general ⧉ `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0112.md` |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0028.md` |  | Second Semester | 100 | 2 | 1 | 94 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 20211009 121147 5 (1).md` |  | Second Semester | 100 | 2 | 1 | 537 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 20211009 121201 1 (1).md` |  | Second Semester | 100 | 2 | 1 | 539 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 20211109 WA0082.md` |  | Second Semester | 100 | 2 | 1 | 257 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Past Questions/IMG 20211109 WA0104.md` |  | Second Semester | 100 | 2 | 1 | 512 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Past Questions/IMG 20211129 WA0020.md` |  | Second Semester | 100 | 2 | 1 | 482 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Past Questions/IMG 20220719 WA0022.md` |  | Second Semester | 100 | 2 | 1 | 428 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Past Questions/IMG 20220801 WA0001.md` |  | Second Semester | 100 | 2 | 1 | 613 | human | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Past Questions/IMG 20220924 WA0003.md` |  | Second Semester | 100 | 2 | 1 | 443 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Past Questions/IMG 20220926 WA0016.md` |  | Second Semester | 100 | 2 | 1 | 335 | — | general |
| `100-level/2-second-semester/CHM 102 - General Chemistry II/Past Questions/IMG 20230716 WA0037.md` |  | Second Semester | 100 | 2 | 1 | 432 | human | general |
| `100-level/2-second-semester/CHM 102 - General Chemistry II/Past Questions/IMG 20240125 WA0004.md` |  | Second Semester | 100 | 2 | 1 | 204 | — | general |
| `100-level/2-second-semester/CHM 102 - General Chemistry II/Past Questions/IMG 20240125 WA0005.md` |  | Second Semester | 100 | 2 | 1 | 150 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 2405.md` |  | Second Semester | 100 | 2 | 1 | 67 | human | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 2410.md` |  | Second Semester | 100 | 2 | 1 | 365 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 4467.md` |  | Second Semester | 100 | 2 | 1 | 452 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 4468.md` |  | Second Semester | 100 | 2 | 1 | 528 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 4469.md` |  | Second Semester | 100 | 2 | 1 | 295 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 4470.md` |  | Second Semester | 100 | 2 | 1 | 335 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 4471.md` |  | Second Semester | 100 | 2 | 1 | 260 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Past Questions/InkedIMG 20211026 WA0043 LI.md` |  | Second Semester | 100 | 2 | 1 | 213 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Past Questions/InkedInkedIMG 20211026 WA0043 LI.md` |  | Second Semester | 100 | 2 | 1 | 232 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/LN 3 FUNGI.md` |  | Second Semester | 100 | 2 | 39 | 3,527 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL13 Summary Of Mammals.md` |  | Second Semester | 100 | 2 | 6 | 523 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/Mathssss.md` |  | Second Semester | 100 | 2 | 1 | 253 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/MED 112-EXAM-PREP.md` |  | Second Semester | 100 | 2 | 22 | 11,818 | — | past questions |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/Med Question 1.md` |  | Second Semester | 100 | 2 | 1 | 449 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Handouts/MED112 Medical Sociology CA With Answers.md` |  | Second Semester | 100 | 2 | 8 | 4,114 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/MEDICAL SOCIOLOGY 2020 E LEARNING.md` |  | Second Semester | 100 | 2 | 69 | 7,182 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/MEDICAL SOCIOLOGY 2021 YEAR 2.md` |  | Second Semester | 100 | 2 | 67 | 6,314 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/MEDICAL SOCIOLOGY 2025-26.md` |  | Second Semester | 100 | 2 | 69 | 7,063 | — | general ⧉ `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/MEDICAL SOCIOLOGY 2020 E LEARNING.md` |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Handouts/Medical Sociology QA Samuell Sunny.md` |  | Second Semester | 100 | 2 | 15 | 8,758 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Handouts/Medical Sociology QA SamuelSunny.md` |  | Second Semester | 100 | 2 | 19 | 6,107 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Handouts/MedSociology QA Guide.md` |  | Second Semester | 100 | 2 | 42 | 4,792 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Handouts/Microbiology Masterclass(bacteria,virus,protista,fungi).md` |  | Second Semester | 100 | 2 | 45 | 8,740 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides.md` |  | Second Semester | 100 | 2 | 48 | 2,281 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides 1 (1).md` |  | Second Semester | 100 | 2 | 49 | 3,580 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides 1.md` |  | Second Semester | 100 | 2 | 49 | 2,836 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides 4.md` |  | Second Semester | 100 | 2 | 63 | 1,588 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides 5.md` |  | Second Semester | 100 | 2 | 52 | 2,285 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides Integration 2.md` |  | Second Semester | 100 | 2 | 27 | 1,656 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides. INT APPLICATIONS.md` |  | Second Semester | 100 | 2 | 34 | 795 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides.2pptx (2).md` |  | Second Semester | 100 | 2 | 35 | 2,327 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides.2pptx 1.md` |  | Second Semester | 100 | 2 | 40 | 1,658 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides.3 PDFpptx.md` |  | Second Semester | 100 | 2 | 133 | 7,065 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides.3pptx (1).md` |  | Second Semester | 100 | 2 | 133 | 2,968 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides.3pptx Comprehensive.md` |  | Second Semester | 100 | 2 | 133 | 4,572 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides.6 Pptx Int 1.md` |  | Second Semester | 100 | 2 | 35 | 604 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides.7 Ppt Int 2.md` |  | Second Semester | 100 | 2 | 27 | 418 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides.9 APPLICATIONS.md` |  | Second Semester | 100 | 2 | 34 | 751 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides.Integration.md` |  | Second Semester | 100 | 2 | 130 | 2,746 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Slides.Integration 1ptx.md` |  | Second Semester | 100 | 2 | 35 | 2,640 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/MTH 102 Tutorial Slides....X.md` |  | Second Semester | 100 | 2 | 58 | 849 | — | general |
| `100-level/2-second-semester/CHM 102 - General Chemistry II/Lecture Slides/Nomenclature 1.md` |  | Second Semester | 100 | 2 | 35 | 2,846 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Lecture Slides/NPC.md` |  | Second Semester | 100 | 2 | 7 | 2,620 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/Npc 1.md` |  | Second Semester | 100 | 2 | 1 | 704 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Lecture Slides/NPC 101 (25 26) Study Guide Updated.md` |  | Second Semester | 100 | 2 | 35 | 19,041 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Lecture Slides/NPC 101 List And Explain QA.md` |  | Second Semester | 100 | 2 | 13 | 6,496 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/Npc 2.md` |  | Second Semester | 100 | 2 | 1 | 620 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Lecture Slides/NPC 26 STUDY NOTE.md` |  | Second Semester | 100 | 2 | 21 | 14,555 | — | general ⧉ `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Lecture Slides/NPC 101 (25 26) Study Guide Updated.md` |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Lecture Slides/NPC EXAM PREP(2025 26).md` |  | Second Semester | 100 | 2 | 14 | 7,164 | — | past questions |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/Npc Past Question.md` |  | Second Semester | 100 | 2 | 1 | 617 | human | past questions ⧉ `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/Npc 2.md` |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Lecture Slides/Course Notes For Nigerian People And Culture.md` |  | Second Semester | 100 | 2 | 31 | 18,460 | — | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102 CA 2.md` |  | Second Semester | 100 | 2 | 2 | 812 | — | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102 CA 2 2022.md` |  | Second Semester | 100 | 2 | 1 | 636 | — | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0150.md` |  | Second Semester | 100 | 2 | 1 | 73 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0154.md` |  | Second Semester | 100 | 2 | 1 | 57 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0155.md` |  | Second Semester | 100 | 2 | 1 | 181 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0156.md` |  | Second Semester | 100 | 2 | 1 | 50 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0158.md` |  | Second Semester | 100 | 2 | 1 | 42 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0159.md` |  | Second Semester | 100 | 2 | 1 | 100 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0162.md` |  | Second Semester | 100 | 2 | 1 | 76 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0163.md` |  | Second Semester | 100 | 2 | 1 | 74 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0164.md` |  | Second Semester | 100 | 2 | 1 | 66 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0165.md` |  | Second Semester | 100 | 2 | 1 | 54 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0166.md` |  | Second Semester | 100 | 2 | 1 | 129 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0167.md` |  | Second Semester | 100 | 2 | 1 | 50 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0168.md` |  | Second Semester | 100 | 2 | 1 | 44 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20200602 WA0169.md` |  | Second Semester | 100 | 2 | 1 | 77 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20210913 WA0007.md` |  | Second Semester | 100 | 2 | 1 | 258 | — | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20210913 WA0008.md` |  | Second Semester | 100 | 2 | 1 | 180 | — | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20230905 WA0047.md` |  | Second Semester | 100 | 2 | 1 | 238 | — | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20230905 WA0048.md` |  | Second Semester | 100 | 2 | 1 | 144 | — | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20230905 WA0049.md` |  | Second Semester | 100 | 2 | 1 | 113 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-IMG 20230905 WA0050.md` |  | Second Semester | 100 | 2 | 1 | 298 | human | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102-WhatsApp Image 2023 06 29 At 18.01.12.md` |  | Second Semester | 100 | 2 | 1 | 416 | — | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Past Questions/PHY 102WhatsApp Image 2023 06 29 At 18.01.13.md` |  | Second Semester | 100 | 2 | 1 | 400 | — | general |
| `100-level/2-second-semester/PHY 108 - Physics Practical II/Past Questions/PHY 108.md` |  | Second Semester | 100 | 2 | 2 | 804 | — | general |
| `100-level/2-second-semester/PHY 108 - Physics Practical II/Past Questions/PHY 108-IMG 20230830 WA0018.md` |  | Second Semester | 100 | 2 | 1 | 257 | — | general |
| `100-level/2-second-semester/PHY 108 - Physics Practical II/Past Questions/PHY 108-IMG 20230830 WA0019.md` |  | Second Semester | 100 | 2 | 1 | 132 | — | general |
| `100-level/2-second-semester/PHY 108 - Physics Practical II/Past Questions/PHY 108-IMG 20230830 WA0020.md` |  | Second Semester | 100 | 2 | 1 | 62 | human | general |
| `100-level/2-second-semester/PHY 108 - Physics Practical II/Past Questions/PHY 108-IMG 20230830 WA0021.md` |  | Second Semester | 100 | 2 | 1 | 171 | — | general |
| `100-level/2-second-semester/PHY 108 - Physics Practical II/Past Questions/PHY 108-IMG 20230830 WA0022.md` |  | Second Semester | 100 | 2 | 1 | 158 | — | general |
| `100-level/2-second-semester/PHY 108 - Physics Practical II/Past Questions/PHY 108-IMG 20230830 WA0023.md` |  | Second Semester | 100 | 2 | 1 | 292 | — | general |
| `100-level/2-second-semester/PHY 108 - Physics Practical II/Past Questions/PHY 108-IMG 20230905 WA0033.md` |  | Second Semester | 100 | 2 | 1 | 976 | human | general |
| `100-level/2-second-semester/PHY 108 - Physics Practical II/Past Questions/PHY 108-IMG 20230905 WA0034.md` |  | Second Semester | 100 | 2 | 1 | 132 | — | general |
| `100-level/2-second-semester/PHY 108 - Physics Practical II/Past Questions/PHY 108-IMG 20230905 WA0035.md` |  | Second Semester | 100 | 2 | 1 | 121 | — | general |
| `100-level/2-second-semester/PHY 108 - Physics Practical II/Past Questions/PHY 108-QUESTIONS.md` |  | Second Semester | 100 | 2 | 1 | 673 | — | general |
| `100-level/2-second-semester/PHY 102 - General Physics II/Lecture Slides/Phy102.md` |  | Second Semester | 100 | 2 | 338 | 13,102 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Handouts/PlantBiology Masterclass.md` |  | Second Semester | 100 | 2 | 50 | 7,972 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Past Questions/Q&A Bacteria.md` |  | Second Semester | 100 | 2 | 6 | 4,386 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Past Questions/Q&A Bryophytes.md` |  | Second Semester | 100 | 2 | 6 | 3,859 | — | general |
| `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/Q&A Med.md` |  | Second Semester | 100 | 2 | 12 | 8,933 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Past Questions/Q&A Pteridophytes.md` |  | Second Semester | 100 | 2 | 7 | 4,921 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Past Questions/Q&A Thallophytes.md` |  | Second Semester | 100 | 2 | 6 | 4,559 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Past Questions/Q&A Virus.md` |  | Second Semester | 100 | 2 | 2 | 1,018 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Past Questions/Questions On Protists.md` |  | Second Semester | 100 | 2 | 2 | 1,228 | — | general |
| `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/Sir F.md` |  | Second Semester | 100 | 2 | 1 | 614 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Past Questions/Bio 102 2nd Test. Q A.md` |  | Second Semester | 100 | 2 | 48 | 26,750 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Past Questions/Snapchat 1328630741.md` |  | Second Semester | 100 | 2 | 1 | 293 | human | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Past Questions/Snapchat 396835842.md` |  | Second Semester | 100 | 2 | 1 | 274 | human | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Past Questions/Snapchat 475330777.md` |  | Second Semester | 100 | 2 | 1 | 268 | human | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/Spermatophytes Presentation B10 102.md` |  | Second Semester | 100 | 2 | 12 | 701 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Past Questions/Fungi Questions.md` |  | Second Semester | 100 | 2 | 4 | 2,376 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/VIRUSES.md` |  | Second Semester | 100 | 2 | 20 | 1,479 | — | general |
| `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/VIRUSES 1.md` |  | Second Semester | 100 | 2 | 22 | 2,058 | — | general |
| `100-level/2-second-semester/CHM 102 - General Chemistry II/Past Questions/WhatsApp Image 2023 06 29 At 18.04.24.md` |  | Second Semester | 100 | 2 | 1 | 180 | — | general |
| `100-level/2-second-semester/MTH 102 - Elementary Mathematics II/Lecture Slides/Functions  Limits and continuity - Slidra.md` |  | Second Semester | 100 | 2 | 20 | 2,295 | — | general |

## Anatomy (163 files)

| Path | Area | Region / Topic | Level | Sem | Pages | ~Tokens | OCR conf | Topics |
|---|---|---|---:|---:|---:|---:|---:|---|
| `anatomy/ABSORPTION IN THE SMALL INTESTINE.md` |  |  | 300 |  | 11 | 1,076 | — | abdomen, anatomy, digestive, gastrointestinal physiology |
| `anatomy/ANATOMY OF THE EXTERNAL EAR AND AUDITORY TUBE.md` |  | ANA 301 | 300 | 1 | 31 | 3,608 | — | anatomy, special senses |
| `anatomy/anatomy of the middle ear.md` |  | ANA 301 | 300 | 1 | 12 | 1,561 | — | anatomy, special senses |
| `anatomy/Fetal Circulation and Heart Development (handwritten notes).md` |  | ANA 205 | 200 | 1 | 29 | 7,783 | human | anatomy, cardiovascular, thorax |
| `anatomy/GROUP_20_INNER EAR.md` |  | ANA 301 | 300 | 1 | 36 | 3,355 | — | anatomy, special senses |
| `anatomy/Introduction of the small intestine.md` |  |  | 300 |  | 4 | 448 | — | abdomen, anatomy, digestive |
| `anatomy/Kidney, Ureter and Suprarenal Glands (handwritten notes).md` |  |  |  |  | 3 | 3,085 | human | abdomen, anatomy, renal/urinary |
| `anatomy/PTERYGOPALATINE FOSSA & PTERYGOID CANAL.md` |  | ANA 301 | 300 | 1 | 22 | 2,226 | — | anatomy |
| `anatomy/ANATOMY OF THE MANDIBULE.md` |  |  | 300 |  | 24 | 2,516 | — | anatomy |
| `anatomy/THE ANATOMY OF THE PAROTID GLAND.md` |  | ANA 301 | 300 | 1 | 26 | 1,722 | — | anatomy |
| `anatomy/The Infratemporal FOSSA (87 & 88).md` |  | ANA 301 | 300 | 1 | 13 | 2,042 | — | anatomy, head & neck |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 10 Infratemporal Fossa, Temporomandibular Joint, and Pterygopalatine Fossa.md` |  | ANA 301 | 300 | 1 | 23 | 17,917 | — | anatomy, head & neck, musculoskeletal |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 11 Thyroid and Parathyroid Glands, Trachea, and Esophagus.md` |  | ANA 301 | 300 | 1 | 12 | 8,713 | — | anatomy, digestive, endocrine, head & neck, respiratory |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 17 Nose and Paranasal Air Sinuses.md` |  | ANA 301 | 300 | 1 | 14 | 9,485 | — | anatomy |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 18 Ear.md` |  | ANA 301 | 300 | 1 | 17 | 13,958 | — | anatomy, special senses |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 21 Cranial Cavity.md` |  | ANA 301 | 300 | 1 | 18 | 14,773 | — | anatomy |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 22 Cranial Nerves.md` |  | ANA 301 | 300 | 1 | 20 | 17,304 | — | anatomy, neuroanatomy |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 23 General Plan and Membranes of the Brain.md` |  | ANA 301 | 300 | 1 | 10 | 8,118 | — | anatomy, neuroanatomy |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 24 Brainstem.md` |  | ANA 301 | 300 | 1 | 12 | 10,185 | — | anatomy |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 25 Cerebellum and Fourth Ventricle.md` |  | ANA 301 | 300 | 1 | 7 | 5,764 | — | anatomy, neuroanatomy |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 26 Diencephalon and Third Ventricle.md` |  | ANA 301 | 300 | 1 | 7 | 6,416 | — | anatomy |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 27 Cerebrum.md` |  | ANA 301 | 300 | 1 | 10 | 9,343 | — | anatomy, neuroanatomy |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 28 Basal Nuclei and Limbic System.md` |  | ANA 301 | 300 | 1 | 6 | 4,746 | — | anatomy, neuroanatomy |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 29 Blood Supply of the Brain.md` |  | ANA 301 | 300 | 1 | 8 | 6,555 | — | anatomy, blood physiology, cardiovascular, neuroanatomy |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 8 Parotid Region.md` |  | ANA 301 | 300 | 1 | 8 | 6,344 | — | anatomy |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 9 Submandibular Region.md` |  | ANA 301 | 300 | 1 | 14 | 10,438 | — | anatomy |
| `anatomy/Vishram Singh Textbook of Anatomy - Multiple Choice Questions.md` |  | ANA 301 | 300 | 1 | 22 | 16,310 | — | anatomy |
| `anatomy/CRANIAL FOSSA.md` |  | Head & Neck | 300 |  | 53 | 2,231 | — | anatomy, head & neck |
| `anatomy/Mandible and Muscles of Mastication (handwritten notes).md` |  | Head & Neck | 300 | 1 | 7 | 2,557 | human | anatomy, head & neck, musculoskeletal |
| `anatomy/Surface Anatomy of the Neck (handwritten notes).md` |  | Head & Neck |  |  | 4 | 3,545 | human | anatomy, head & neck |
| `anatomy/Vishram Singh Textbook of Anatomy - Index.md` |  | Head & Neck | 300 | 1 | 11 | 7,189 | — | anatomy, head & neck, neuroanatomy |
| `anatomy/THE SKULL.md` |  | Head & Neck | 300 |  | 90 | 4,304 | — | anatomy, head & neck |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 1 Living Anatomy of the Head and Neck.md` |  | Head & Neck | 300 | 1 | 11 | 8,655 | — | anatomy, head & neck |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 12 Pre- and Paravertebral Regions and Root of the Neck.md` |  | Head & Neck | 300 | 1 | 12 | 8,422 | — | anatomy, head & neck |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 13 Oral Cavity.md` |  | Head & Neck | 300 | 1 | 19 | 13,654 | — | anatomy, digestive, head & neck |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 14 Pharynx and Palate.md` |  | Head & Neck | 300 | 1 | 19 | 13,900 | — | anatomy, head & neck |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 15 Larynx.md` |  | Head & Neck | 300 | 1 | 13 | 9,458 | — | anatomy, head & neck, respiratory |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 16 Blood Supply and Lymphatic Drainage of the Head and Neck.md` |  | Head & Neck | 300 | 1 | 20 | 15,572 | — | anatomy, blood physiology, cardiovascular, head & neck |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 19 Orbit and Eyeball.md` |  | Head & Neck | 300 | 1 | 20 | 14,800 | — | anatomy, head & neck, special senses |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 2 Osteology of the Head and Neck.md` |  | Head & Neck | 300 | 1 | 34 | 26,512 | — | anatomy, head & neck, musculoskeletal |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 3 Scalp, Temple, and Face.md` |  | Head & Neck | 300 | 1 | 22 | 18,378 | — | anatomy, head & neck, musculoskeletal |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 4 Skin, Superficial Fascia, and Deep Fascia of the Neck.md` |  | Head & Neck | 300 | 1 | 9 | 7,216 | — | anatomy, head & neck, integumentary |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 5 Side of the Neck.md` |  | Head & Neck | 300 | 1 | 9 | 6,261 | — | anatomy, head & neck |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 6 Anterior Region of the Neck.md` |  | Head & Neck | 300 | 1 | 10 | 7,887 | — | anatomy, head & neck |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 20 Vertebral Canal and Its Contents.md` |  | Vertebral Column | 300 | 1 | 13 | 12,032 | — | anatomy, musculoskeletal |
| `anatomy/Vishram Singh Textbook of Anatomy - Chapter 7 Back of the Neck and Cervical Spinal Column.md` |  | Vertebral Column | 300 | 1 | 15 | 11,085 | — | anatomy, head & neck, musculoskeletal |
| `anatomy/5. OVERVIEW OF MALE & FEMALE REPRODUCTIVE SYSTEM - Copy.md` | Embryology |  | 200 | 1 | 50 | 4,841 | 47% | embryology, reproductive |
| `anatomy/8. THIRD WEEK OF DEVELOPMENT.md` | Embryology | ANA 305 | 300 | 1 | 9 | 1,079 | 63% | embryology |
| `anatomy/ANA 222 Musculoskeletal system 2023.md` | Embryology | ANA 222 | 200 | 2 | 138 | 9,018 | 77% | embryology, musculoskeletal |
| `anatomy/DEVELOPMENT OF BODY CAVITIES.md` | Embryology | ANA 305 | 300 | 1 | 12 | 1,371 | 46% | embryology |
| `anatomy/DEVELOPMENT OF THE DIGESTIVE SYSTEM_071249.md` | Embryology | ANA 305 | 300 | 1 | 48 | 5,208 | 69% | digestive, embryology |
| `anatomy/Development of the ear and the eyes.md` | Embryology | ANA 305 | 300 | 1 | 35 | 3,300 | 61% | embryology, special senses |
| `anatomy/Development of the respiratory system.md` | Embryology | ANA 305 | 300 | 1 | 14 | 1,544 | 46% | embryology, respiratory, respiratory physiology |
| `anatomy/Development of the tongue and thyroid gland.md` | Embryology | ANA 305 | 300 | 1 | 20 | 1,724 | 61% | embryology, endocrine |
| `anatomy/Embryonic Period.md` | Embryology | ANA 205 | 200 | 1 | 33 | 4,001 | 61% | embryology |
| `anatomy/FERTILIZATION AND CLEAVAGE.md` | Embryology | ANA 205 | 200 | 1 | 34 | 3,176 | 58% | embryology, reproductive |
| `anatomy/FETAL MEMBRANE AND PLACENTATION.md` | Embryology | ANA 205 | 200 | 1 | 44 | 4,808 | 47% | embryology |
| `anatomy/HEART DIAGRAGM & URINARY SYSTEM.md` | Embryology | ANA 202b | 200 | 2 | 62 | 12,066 | 75% | cardiovascular, embryology, renal/urinary, thorax |
| `anatomy/INTEGUMENTARY.md` | Embryology |  | 200 | 2 | 18 | 1,662 | 61% | embryology, integumentary |
| `anatomy/NEURO-EMBRYOGENESIS.md` | Embryology | ANA 305 | 300 | 1 | 16 | 2,042 | 63% | embryology, neuroanatomy |
| `anatomy/PHARYNGEAL APPARATUS LECTURE.md` | Embryology | ANA 305 | 300 | 1 | 10 | 1,564 | 0% | embryology, head & neck |
| `anatomy/SECOND WEEK OF HUMAN DEVELOPMENT.md` | Embryology | ANA 305 | 300 | 1 | 13 | 1,173 | 70% | embryology |
| `anatomy/DEVELOPMENT OF THE FACE '26.md` | Embryology | Head & Neck | 300 | 1 | 67 | 4,887 | 71% | embryology, head & neck, musculoskeletal |
| `anatomy/ANA 310 CYTOGENETICS AND CHROMOSOMAL ABBERATION.md` | Genetics | ANA 310 | 300 |  | 96 | 7,586 | 61% | genetics |
| `anatomy/INTRODUCTION ,HISTORICAL AND MEDICAL IMPORTANCE OF GENETICS IJEOMA.md` | Genetics |  | 300 |  | 48 | 5,445 | 53% | genetics |
| `anatomy/ANATOMY OF D TRACHEA.md` | Gross Anatomy |  | 300 |  | 23 | 2,643 | 0% | gross anatomy, head & neck, respiratory |
| `anatomy/INFRATEMPORAL FOSSA 2.md` | Gross Anatomy | ANA 301 | 300 | 1 | 28 | 2,444 | 42% | gross anatomy, head & neck |
| `anatomy/ANA 311 ORAL CAVITY [Autosaved].md` | Gross Anatomy | Head & Neck | 300 | 1 | 65 | 7,286 | 75% | digestive, gross anatomy, head & neck |
| `anatomy/ANATOMY OF THE HYOID BONE  (1).md` | Gross Anatomy | Head & Neck | 300 | 1 | 32 | 2,376 | 69% | gross anatomy, head & neck, musculoskeletal |
| `anatomy/ANTERIOR TRIANGLE OF THE NECK.md` | Gross Anatomy | Head & Neck | 300 |  | 27 | 3,267 | 27% | gross anatomy, head & neck |
| `anatomy/FASCIAL COVERING OF THE NECK.md` | Gross Anatomy | Head & Neck | 300 | 1 | 17 | 4,667 | 46% | gross anatomy, head & neck |
| `anatomy/NASAL CAVITY 26.md` | Gross Anatomy | Head & Neck | 300 |  | 61 | 3,815 | 71% | gross anatomy, head & neck |
| `anatomy/NEW  LARYNX  UNIVERSITY OF MEDICAL SCIENCES-2026.md` | Gross Anatomy | Head & Neck | 300 | 1 | 121 | 10,340 | 80% | gross anatomy, head & neck, respiratory |
| `anatomy/POSTERIOR TRIANGLE OF NECK.md` | Gross Anatomy | Head & Neck | 300 | 1 | 20 | 1,875 | 36% | gross anatomy, head & neck |
| `anatomy/Scalp and the face.md` | Gross Anatomy | Head & Neck | 300 |  | 52 | 4,088 | 58% | gross anatomy, head & neck, musculoskeletal |
| `anatomy/TEMPORAL INFRA TEM.md` | Gross Anatomy | Head & Neck | 300 |  | 37 | 2,314 | 42% | gross anatomy, head & neck |
| `anatomy/The Orbit and Eye.md` | Gross Anatomy | Head & Neck | 300 |  | 32 | 2,765 | 47% | gross anatomy, head & neck, special senses |
| `anatomy/14. Anatomy of the Leg and ankle.md` | Gross Anatomy | LOWER LIMB | 200 | 1 | 94 | 7,103 | — | gross anatomy, lower limb, musculoskeletal |
| `anatomy/ANTERIOR AND MEDIAL COMPARTMENTS OF THE THIGH.md` | Gross Anatomy | LOWER LIMB | 200 | 1 | 16 | 1,676 | 0% | gross anatomy, lower limb, musculoskeletal |
| `anatomy/FOOT & ITS ARCHES 211.md` | Gross Anatomy | LOWER LIMB | 200 | 1 | 32 | 2,710 | 65% | gross anatomy, lower limb, musculoskeletal |
| `anatomy/FOOT AND ITS MUSCLES.md` | Gross Anatomy | LOWER LIMB | 200 | 1 | 101 | 6,311 | 58% | gross anatomy, lower limb, musculoskeletal |
| `anatomy/GLUTEAL REGION.md` | Gross Anatomy | LOWER LIMB | 200 | 1 | 115 | 8,749 | 81% | gross anatomy, lower limb, musculoskeletal |
| `anatomy/Hip Joint '26.md` | Gross Anatomy | LOWER LIMB | 200 | 1 | 45 | 3,150 | 77% | gross anatomy, lower limb, musculoskeletal |
| `anatomy/LUMBOSACRAL PLEXUS_044701.md` | Gross Anatomy | LOWER LIMB | 200 |  | 35 | 4,156 | 46% | gross anatomy, lower limb, musculoskeletal |
| `anatomy/PAMO  KNEE UNIVERSITY OF MEDICAL SCIENCES UPDATED.md` | Gross Anatomy | LOWER LIMB | 200 | 1 | 95 | 9,308 | 72% | gross anatomy, lower limb, musculoskeletal |
| `anatomy/PAMO UNIVERSITY OF MEDICAL SCIENCES THIGH CURRENT ED.md` | Gross Anatomy | LOWER LIMB | 200 |  | 140 | 11,065 | 64% | gross anatomy, lower limb, musculoskeletal |
| `anatomy/The Anterior and Medial Thigh regions &.md` | Gross Anatomy | LOWER LIMB | 200 | 1 | 53 | 4,156 | 68% | gross anatomy, lower limb, musculoskeletal |
| `anatomy/THE POPLITEAL FOSSA UPDATED 2.md` | Gross Anatomy | LOWER LIMB | 200 | 1 | 22 | 2,274 | 58% | gross anatomy, lower limb, musculoskeletal |
| `anatomy/16 PERINEUM PPT.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 | 2 | 27 | 2,014 | 63% | gross anatomy, pelvis & perineum |
| `anatomy/NEW Male and Female Pelvic Viscera.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 | 2 | 66 | 4,930 | 71% | gross anatomy, pelvis & perineum |
| `anatomy/Pelvis, Pelvic Walls & Joints.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 | 2 | 72 | 6,771 | — | gross anatomy, musculoskeletal, pelvis & perineum |
| `anatomy/PERINEUM PPT.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 | 2 | 35 | 2,256 | 76% | gross anatomy, pelvis & perineum |
| `anatomy/PHALLUS ANATOMY_080956.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 | 2 | 33 | 3,022 | 33% | gross anatomy, pelvis & perineum, reproductive |
| `anatomy/PROSTATE GLAND AND SEMINAL VESSICLES_081028.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 | 2 | 37 | 3,212 | 43% | gross anatomy, pelvis & perineum, reproductive |
| `anatomy/RECTUM NEW.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 | 2 | 70 | 4,912 | 81% | gross anatomy, pelvis & perineum |
| `anatomy/SCROTUM_081031.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 | 2 | 22 | 1,451 | 71% | gross anatomy, pelvis & perineum |
| `anatomy/URINARY BLADDER PPT LECTURE_071401.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 | 2 | 36 | 3,128 | 71% | gross anatomy, pelvis & perineum, renal/urinary |
| `anatomy/1 Thoracic Wall '25 1.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 | 2 | 45 | 4,164 | 70% | gross anatomy, thorax |
| `anatomy/1 Thoracic Wall '25 1 (2).md` | Gross Anatomy | THORAX AND ABDOMEN | 200 | 2 | 50 | 4,979 | 70% | gross anatomy, thorax |
| `anatomy/10 Liver I '25.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 | 2 | 54 | 7,594 | 70% | abdomen, digestive, gross anatomy |
| `anatomy/11 Gallbladder, Pancreas and Spleen '25.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 | 2 | 63 | 7,435 | 77% | abdomen, digestive, gross anatomy |
| `anatomy/2 Thoracic Wall '25 2.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 | 2 | 26 | 2,298 | 43% | gross anatomy, thorax |
| `anatomy/5 THE ANTEROLATERAL ABDOMINAL WALL PPT.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 | 2 | 35 | 3,210 | 77% | abdomen, gross anatomy |
| `anatomy/ANA 221 stomach & intestine.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 153 | 13,654 | 75% | abdomen, digestive, gross anatomy |
| `anatomy/ANATOMY OF THE  POSTERIOR ABDOMINAL WALL.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 | 2 | 44 | 7,595 | 45% | abdomen, gross anatomy |
| `anatomy/ANTEROLATERAL ABDOMINAL WALL PPT.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 | 2 | 40 | 3,331 | 49% | abdomen, gross anatomy |
| `anatomy/NEW PUMS- MEDIASTINUM. NEW.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 | 2 | 80 | 5,316 | 80% | gross anatomy, respiratory, thorax |
| `anatomy/Plueral and Lungs New 200L.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 | 2 | 126 | 11,926 | 66% | gross anatomy, respiratory, thorax |
| `anatomy/The Overview of Mediastinum - middle mediastinum heart and pericardium .md` | Gross Anatomy | THORAX AND ABDOMEN | 200 | 2 | 85 | 7,645 | 58% | cardiovascular, gross anatomy, respiratory, thorax |
| `anatomy/The Peritoneum, Peritoneal cavity, Mesentery and abdominal blood vessels,.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 | 2 | 101 | 7,500 | 62% | abdomen, blood physiology, digestive, gross anatomy |
| `anatomy/ARM, CUBITAL FOSSA & ELBOW JOINT 2.md` | Gross Anatomy | UPPER LIMB | 200 | 1 | 42 | 4,951 | 76% | gross anatomy, musculoskeletal, upper limb |
| `anatomy/ARM, CUBITAL FOSSA AND AXILLA 1.md` | Gross Anatomy | UPPER LIMB | 200 | 1 | 43 | 3,499 | 42% | gross anatomy, musculoskeletal, upper limb |
| `anatomy/AXILLA.md` | Gross Anatomy | UPPER LIMB | 200 | 1 | 97 | 9,499 | 57% | gross anatomy, musculoskeletal, upper limb |
| `anatomy/Forearm.md` | Gross Anatomy | UPPER LIMB | 200 | 1 | 58 | 5,378 | 73% | gross anatomy, musculoskeletal, upper limb |
| `anatomy/THE ARM.md` | Gross Anatomy | UPPER LIMB | 200 | 1 | 17 | 1,826 | 73% | gross anatomy, musculoskeletal, upper limb |
| `anatomy/The hand and the wrist joint .md` | Gross Anatomy | UPPER LIMB | 200 |  | 98 | 6,402 | 63% | gross anatomy, musculoskeletal, upper limb |
| `anatomy/The Pectoral Region and Mammary gland.md` | Gross Anatomy | UPPER LIMB | 200 | 2 | 87 | 7,251 | 73% | gross anatomy, musculoskeletal, upper limb |
| `anatomy/Cervical and Thoracic Osteology (7).md` | Gross Anatomy | Vertebral Column | 300 | 1 | 22 | 2,410 | 75% | gross anatomy, musculoskeletal, thorax |
| `anatomy/Cervical vertebrae.md` | Gross Anatomy | Vertebral Column | 300 | 1 | 5 | 1,264 | human | gross anatomy, head & neck, musculoskeletal |
| `anatomy/VERTEBRAL COLUMN-CURRENT ;UPDATED - part1of2.md` | Gross Anatomy | Vertebral Column (part 1/2) | 200 | 2 | 62 | 4,745 | 62% | gross anatomy, musculoskeletal |
| `anatomy/VERTEBRAL COLUMN-CURRENT ;UPDATED - part2of2.md` | Gross Anatomy | Vertebral Column (part 2/2) | 300 |  | 62 | 6,682 | 64% | gross anatomy, musculoskeletal |
| `anatomy/4. Respiratory 1.md` | Histology |  | 200 | 2 | 45 | 3,365 | 71% | histology, respiratory, respiratory physiology |
| `anatomy/4. Respiratory 2.md` | Histology |  | 200 | 2 | 61 | 4,350 | 52% | histology, respiratory, respiratory physiology |
| `anatomy/Bone 1 '25 .md` | Histology | ANA 203 | 200 | 1 | 47 | 3,398 | 56% | histology, musculoskeletal |
| `anatomy/Bone 2 '25 .md` | Histology | ANA 203 | 200 | 1 | 42 | 3,315 | 65% | histology, musculoskeletal |
| `anatomy/Cartilage '23.md` | Histology | ANA 203 | 200 | 1 | 36 | 1,931 | 66% | histology, histology basics |
| `anatomy/CELL I.md` | Histology | ANA 203 | 200 | 1 | 44 | 3,778 | 44% | histology, histology basics |
| `anatomy/CELL II - IJEOMA - Copy.md` | Histology | ANA 203 | 200 | 1 | 59 | 5,016 | 58% | histology, histology basics |
| `anatomy/CONNECTIVE TISSUE '23.md` | Histology | ANA 203 | 200 | 1 | 82 | 7,567 | 76% | histology, histology basics |
| `anatomy/CVS '26 1_101721.md` | Histology | ANA 204 | 200 | 2 | 35 | 3,107 | 71% | cardiovascular, histology |
| `anatomy/CVS '26 2_101919.md` | Histology | ANA 204 | 200 | 2 | 60 | 5,760 | 73% | cardiovascular, histology |
| `anatomy/DIGESTIVE SYSTEM II S and L intestine NEW IJEOMA.md` | Histology | ANA 204 | 200 | 2 | 115 | 14,063 | 44% | abdomen, digestive, histology |
| `anatomy/Endocrine System 1 '25.md` | Histology |  | 300 |  | 55 | 3,862 | 55% | endocrine, histology |
| `anatomy/Endocrine System 2.md` | Histology |  | 300 |  | 55 | 4,605 | 62% | endocrine, histology |
| `anatomy/EPITHELIAL GLANDS '23.md` | Histology | ANA 203 | 200 | 1 | 70 | 3,144 | 47% | histology, histology basics |
| `anatomy/Female Reproductive System '24.md` | Histology |  | 200 | 2 | 57 | 5,020 | 52% | histology, reproductive |
| `anatomy/Histology of Blood 22 23.md` | Histology | ANA 203 | 200 | 1 | 99 | 11,234 | 0% | blood physiology, histology, histology basics |
| `anatomy/Histology of the ear.md` | Histology |  | 300 |  | 34 | 4,089 | 46% | histology, special senses |
| `anatomy/Histology of Trachea and Lungs.md` | Histology | ANA 204 | 200 | 2 | 45 | 3,764 | 23% | head & neck, histology, respiratory, thorax |
| `anatomy/INTEGUMENTARY SYSTEM.md` | Histology |  | 200 | 2 | 63 | 7,398 | 70% | histology, integumentary |
| `anatomy/INTRODUCTION TO EPITHELIAL TISSUES '23.md` | Histology | ANA 203 | 200 | 1 | 78 | 5,027 | 81% | histology, histology basics |
| `anatomy/Male Reproductive System '24.md` | Histology | ANA 204 | 200 | 2 | 46 | 3,561 | 57% | histology, reproductive |
| `anatomy/Muscle 1 skeletal.md` | Histology | ANA 203 | 200 | 1 | 71 | 5,525 | 57% | histology, musculoskeletal |
| `anatomy/Muscle 2 cardiac and smooth.md` | Histology | ANA 203 | 200 | 1 | 48 | 4,095 | 53% | cardiovascular, histology, musculoskeletal |
| `anatomy/Nervous Tissue (CNS).md` | Histology | ANA 203 | 200 | 1 | 64 | 6,768 | 74% | histology, histology basics, neuroanatomy |
| `anatomy/Nervous Tissue (PNS).md` | Histology | ANA 203 | 200 | 1 | 47 | 4,052 | 72% | histology, histology basics |
| `anatomy/Overview of the Histology of the CNS.md` | Histology | ANA 303 | 300 | 1 | 30 | 2,262 | 52% | histology, neuroanatomy |
| `anatomy/The Lymphoid tissue.md` | Histology | ANA 204 | 200 | 2 | 70 | 6,616 | 74% | histology, histology basics |
| `anatomy/Urinary System.md` | Histology |  | 200 | 2 | 94 | 7,955 | 68% | histology, renal/urinary |
| `anatomy/URINARY SYSTEM '25.md` | Histology |  | 300 |  | 93 | 7,894 | 64% | histology, renal/urinary |
| `anatomy/ASC_DESC PATHWAYS.md` | Neuroanatomy | ANA 301 | 300 | 1 | 152 | 15,404 | 73% | neuroanatomy |
| `anatomy/Autonomic Nervous System.md` | Neuroanatomy |  | 300 |  | 43 | 5,619 | 47% | neuroanatomy, neurophysiology |
| `anatomy/Blood Supply of the Brain. 2526.md` | Neuroanatomy |  | 300 |  | 33 | 3,048 | 56% | blood physiology, cardiovascular, neuroanatomy |
| `anatomy/Cerebellum.md` | Neuroanatomy |  | 300 |  | 42 | 3,536 | 44% | neuroanatomy |
| `anatomy/CEREBRUM1 ED.md` | Neuroanatomy | ANA 301 | 300 | 1 | 114 | 10,777 | 69% | neuroanatomy |
| `anatomy/CRANIAL NERVES '22.md` | Neuroanatomy |  | 300 |  | 141 | 14,225 | 71% | neuroanatomy |
| `anatomy/INTRO. TO NERVOUS SYSTEM Real.md` | Neuroanatomy | ANA 301 | 300 | 1 | 46 | 5,043 | 62% | neuroanatomy |
| `anatomy/LIMBIC SYSTEM AND OLFACTORY.md` | Neuroanatomy |  | 300 |  | 41 | 4,088 | 63% | neuroanatomy |
| `anatomy/MENINGES AND BLOOD SUPPLY TO THE BRAIN '25.md` | Neuroanatomy | ANA 301 | 300 | 1 | 75 | 5,858 | 64% | blood physiology, cardiovascular, neuroanatomy |
| `anatomy/Spinal Cord for 3rd year.md` | Neuroanatomy |  | 300 |  | 40 | 2,826 | 54% | neuroanatomy |
| `anatomy/Thalamus 2026.md` | Neuroanatomy | ANA 301 | 300 | 1 | 48 | 5,634 | 43% | neuroanatomy |
| `anatomy/The Auditory Pathway.md` | Neuroanatomy |  | 300 |  | 13 | 994 | 46% | neuroanatomy, special senses |
| `anatomy/1 osteology of the skull.md` | Neuroanatomy | Head & Neck | 300 |  | 129 | 8,258 | 63% | head & neck, musculoskeletal, neuroanatomy |

## Biochemistry (58 files)

| Path | Area | Region / Topic | Level | Sem | Pages | ~Tokens | OCR conf | Topics |
|---|---|---|---:|---:|---:|---:|---:|---|
| `biochemistry/300-level/BCH 339, Special topics PAMO 2026.md` |  | 300 Level | 300 |  | 4 | 3,002 | — | general |
| `biochemistry/300-level/BCH 331. Metabolism of Nucleic Acids and Protein Synthesis. PAMO.2025.md` |  | 300 Level | 300 |  | 7 | 4,820 | — | general |
| `biochemistry/300-level/BCH 228-MBBS PROTEIN SYNTHESIS CONTROL AND REGULATION OF PROTEIN SYNTHESIS.md` |  | 300 Level | 300 |  | 90 | 10,583 | — | amino acids & proteins |
| `biochemistry/300-level/BCH 319 Hargreaves2020 Skeletal muscle energy metabolism during exercise.md` |  | 300 Level | 300 |  | 12 | 22,676 | — | muscle physiology, musculoskeletal |
| `biochemistry/300-level/001 Nutrition.md` |  | 300 Level | 300 |  | 92 | 8,613 | — | general |
| `biochemistry/300-level/BCH_331_Metabolism_of_Nucleic_acid_and_Protein_Synthesis_PAMO_2026.md` |  | 300 Level | 300 |  | 60 | 2,396 | — | amino acids & proteins, nucleic acids |
| `biochemistry/300-level/BCH 331 pamo 2025.md` |  | 300 Level | 300 |  | 4 | 1,157 | — | general |
| `biochemistry/300-level/BCH 331 PURINE pamo 2025 BIOSYNTHESIS.md` |  | 300 Level | 300 |  | 5 | 1,328 | — | nucleic acids |
| `biochemistry/300-level/BCH 337 –Biochemical Genetics and Molecular Biology.md` |  | 300 Level | 300 |  | 61 | 5,106 | — | genetics, molecular biology |
| `biochemistry/300-level/BCH 337-11-2025.md` |  | 300 Level | 300 |  | 80 | 7,946 | — | general |
| `biochemistry/300-level/BCH 337-111.md` |  | 300 Level | 300 |  | 95 | 10,725 | — | general |
| `biochemistry/300-level/MBBS 319.md` |  | 300 Level | 300 |  | 90 | 12,526 | — | general |
| `biochemistry/300-level/CANCER BCH 337.md` |  | 300 Level | 300 |  | 32 | 2,982 | — | general |
| `biochemistry/300-level/BCH 337 BIOCHEMICAL GENETICES.md` |  | 300 Level | 300 |  | 95 | 6,853 | — | genetics, molecular biology |
| `biochemistry/300-level/BCH 319 part 2_Dr Francis.md` |  | 300 Level | 300 |  | 17 | 2,252 | — | musculoskeletal |
| `biochemistry/300-level/bch 319 mbbs- Dr Francis.md` |  | 300 Level | 300 |  | 31 | 4,326 | — | musculoskeletal |
| `biochemistry/300-level/CANCER.md` |  | 300 Level | 300 |  | 13 | 2,958 | — | general |
| `biochemistry/300-level/Dr_Obinna_Oje_BCH_339_BCH_319_SPECIAL_TOPICS_IN_BIOCHEMISTRY_PAMO.md` |  | 300 Level | 300 |  | 44 | 4,271 | — | general |
| `biochemistry/300-level/G-Proteins BCH 339- BCH319. Special Topics PAMO. Nov. 2025.md` |  | 300 Level | 300 |  | 3 | 1,518 | — | amino acids & proteins |
| `biochemistry/300-level/BCH 339-319 HORMONAL CONTROL OF GLYCOGEN AND ADIPOSE TISSUE METABOLISM. PAMO NOV 2025.md` |  | 300 Level | 300 |  | 1 | 566 | — | carbohydrate metabolism, endocrine |
| `biochemistry/300-level/immunology slide [Autosaved].md` |  | 300 Level | 300 |  | 80 | 13,296 | — | general |
| `biochemistry/300-level/Integration of Metabolism BCM 313.md` |  | 300 Level | 300 | 1 | 66 | 3,687 | — | general |
| `biochemistry/300-level/BCH 335 NUTRITION MBBS.md` |  | 300 Level | 300 |  | 48 | 4,081 | — | general |
| `biochemistry/300-level/BCH 339-BCH 319 Special Topics. Second Messenger. PAMO . November .2025.md` |  | 300 Level | 300 |  | 2 | 1,323 | — | general |
| `biochemistry/300-level/BCH 319 PAMO Special Topics February 2020.md` |  | 300 Level | 300 |  | 28 | 5,350 | — | general |
| `biochemistry/amino-acid-chemistry/Amino acid and nitrogen metabolism (handwritten notes).md` |  | Amino Acid Chemistry | 200 | 2 | 19 | 4,652 | human | amino acids & proteins |
| `biochemistry/amino-acid-chemistry/BCH 235 AMINO ACID CHEMISTRY.md` |  | Amino Acid Chemistry | 200 |  | 16 | 1,120 | — | amino acids & proteins |
| `biochemistry/amino-acid-chemistry/BCH 228 PUMS Inborn error of metab.md` |  | Amino Acid Chemistry | 200 |  | 49 | 3,023 | — | amino acids & proteins, molecular biology |
| `biochemistry/amino-acid-chemistry/BCH 235 –MINO ACID CHEMISTRY MBBS-2023-34.md` |  | Amino Acid Chemistry | 200 |  | 41 | 4,450 | — | amino acids & proteins |
| `biochemistry/amino-acid-chemistry/BIOCHEMICAL BASIS OF INHERITED DISEASES AND MANAGEMENT BCH 228. 2022.md` |  | Amino Acid Chemistry | 200 |  | 60 | 5,973 | — | amino acids & proteins |
| `biochemistry/amino-acid-chemistry/2. Inborn Errors of Metabolism.md` |  | Amino Acid Chemistry | 200 | 2 | 15 | 1,814 | — | amino acids & proteins, molecular biology |
| `biochemistry/amino-acid-chemistry/Nitrogen Metabolism and Amino Acid Biosynthesis (handwritten notes).md` |  | Amino Acid Chemistry | 200 | 1 | 9 | 2,852 | human | amino acids & proteins |
| `biochemistry/amino-acid-chemistry/PROTEIN STRUCTURE 1.md` |  | Amino Acid Chemistry | 200 | 1 | 22 | 1,226 | — | amino acids & proteins |
| `biochemistry/bioenegertics/BCH 204 - BCH 234 MBBS.md` |  | Bioenegertics | 200 | 2 | 58 | 4,378 | — | general |
| `biochemistry/bioenegertics/BCH 234.CCMAS PAMO 2026 Enzyme Assay in Clinical Medicine. June 2026..md` |  | Bioenegertics | 200 |  | 10 | 7,061 | — | amino acids & proteins |
| `biochemistry/bioenegertics/BCH 234 mbbs.md` |  | Bioenegertics | 200 |  | 70 | 7,238 | — | general |
| `biochemistry/bioenegertics/bch 234 mbbs enzymes.md` |  | Bioenegertics | 200 |  | 49 | 5,541 | — | general |
| `biochemistry/bioenegertics/bch 234 oxidatiive phosphorylation.md` |  | Bioenegertics | 200 |  | 43 | 5,456 | — | general |
| `biochemistry/carbohydrate-1/BCH 203-CARBS.md` |  | Carbohydrate 1 | 200 | 1 | 36 | 4,876 | — | carbohydrate metabolism |
| `biochemistry/carbohydrate-1/BCH 203 MBBS Reactions of sugars.md` |  | Carbohydrate 1 | 200 |  | 57 | 5,390 | — | carbohydrate metabolism |
| `biochemistry/carbohydrate-1/BCH 233 PAMO 2025 DR NWAKAKU-1.md` |  | Carbohydrate 1 | 200 |  | 42 | 5,344 | — | carbohydrate metabolism |
| `biochemistry/carbohydrate-biochemistry/BCH 208 MBBS.md` |  | Carbohydrate Biochemistry | 200 | 2 | 69 | 12,054 | — | carbohydrate metabolism |
| `biochemistry/carbohydrate-biochemistry/BCH 208 URONIC ACID_091127.md` |  | Carbohydrate Biochemistry | 200 | 2 | 102 | 9,358 | — | carbohydrate metabolism, neuroanatomy |
| `biochemistry/carbohydrate-biochemistry/BCH 208 CORI AND ALANINE CYCLES.md` |  | Carbohydrate Biochemistry | 200 | 2 | 22 | 1,712 | — | carbohydrate metabolism |
| `biochemistry/carbohydrate-biochemistry/BCH 208-MBBS-GLYCOLYSIS &TCA.md` |  | Carbohydrate Biochemistry | 200 | 2 | 91 | 7,740 | — | carbohydrate metabolism |
| `biochemistry/carbohydrate-biochemistry/2 BCH 208 PAMO 2025.docxPresentation Lecturing.md` |  | Carbohydrate Biochemistry | 200 | 2 | 33 | 2,835 | — | carbohydrate metabolism |
| `biochemistry/carbohydrate-biochemistry/3 GLUCONEOGENESIS BCH 208 PAMO 2025.md` |  | Carbohydrate Biochemistry | 200 | 2 | 32 | 1,898 | — | carbohydrate metabolism |
| `biochemistry/carbohydrate-biochemistry/4 BCH 208 GLYCOGENESIS PAMO 2025.md` |  | Carbohydrate Biochemistry | 200 | 2 | 12 | 130 | — | carbohydrate metabolism |
| `biochemistry/carbohydrate-biochemistry/5 BCH 208 GLYCOGENOLYSIS PAMO 2025.md` |  | Carbohydrate Biochemistry | 200 | 2 | 7 | 622 | — | carbohydrate metabolism |
| `biochemistry/carbohydrate-biochemistry/6 BCH 208 HEXOSE MONOPHOSPHATE SHUNT PAMO 2025.md` |  | Carbohydrate Biochemistry | 200 | 2 | 20 | 2,395 | — | carbohydrate metabolism |
| `biochemistry/cell-buffer-and-ph/BCH 217 2023(water).md` |  | Cell Buffer And Ph | 200 |  | 40 | 3,367 | — | general |
| `biochemistry/cell-buffer-and-ph/Biomolecules PUMS 231.md` |  | Cell Buffer And Ph | 200 | 1 | 70 | 5,101 | — | general |
| `biochemistry/cell-buffer-and-ph/BCH 220.md` |  | Cell Buffer And Ph | 200 |  | 11 | 1,410 | — | general |
| `biochemistry/cell-buffer-and-ph/Water, hydrogen bonding.md` |  | Cell Buffer And Ph | 200 |  | 22 | 1,832 | — | general |
| `biochemistry/lipid-biochemistry/fqtty acid oxidation.md` |  | Lipid Biochemistry | 200 |  | 64 | 5,591 | — | lipid metabolism |
| `biochemistry/lipid-biochemistry/BCH 239 Lipid Metabolism PAMO new.md` |  | Lipid Biochemistry | 200 |  | 101 | 11,507 | — | lipid metabolism |
| `biochemistry/nucliec-acid/BCH 202 [Autosaved].md` |  | Nucliec Acid | 200 | 2 | 34 | 2,519 | — | general |
| `biochemistry/nucliec-acid/DNA RNA conformations and modifications (handwritten notes).md` |  | Nucliec Acid |  |  | 48 | 5,497 | human | genetics |

## Community Medicine (19 files)

| Path | Area | Region / Topic | Level | Sem | Pages | ~Tokens | OCR conf | Topics |
|---|---|---|---:|---:|---:|---:|---:|---|
| `community-medicine/Group 2.md` |  | 300 Level | 300 |  | 26 | 4,001 | — | general |
| `community-medicine/pdf_Comm_diag_Research_PAMO_Mariere.md` |  | 300 Level | 300 | 2 | 39 | 3,848 | — | research methods |
| `community-medicine/group 4.md` |  | 300 Level | 300 |  | 31 | 2,122 | — | general |
| `community-medicine/Foundations of _MDH.md` |  | 300 Level | 300 |  | 27 | 2,431 | — | general |
| `community-medicine/MDH.md` |  | 300 Level | 300 | 2 | 23 | 12,161 | — | general |
| `community-medicine/Group 1.md` |  | 300 Level | 300 | 2 | 31 | 1,967 | — | general |
| `community-medicine/Group 7.md` |  | 300 Level | 300 |  | 29 | 3,308 | — | general |
| `community-medicine/Group 8 MDH.md` |  | 300 Level | 300 | 2 | 32 | 3,540 | — | general |
| `community-medicine/Group 9.md` |  | 300 Level | 300 |  | 38 | 3,982 | — | general |
| `community-medicine/Group 5.md` |  | 300 Level | 300 |  | 43 | 4,900 | — | general |
| `community-medicine/Introduction to Demography_Mariere_3Y_BMU.md` |  | 300 Level | 300 | 2 | 65 | 6,418 | — | demography |
| `community-medicine/ENV301_Introduction to Environmental Health_300L.md` |  | 300 Level | 300 |  | 21 | 2,127 | — | environmental health |
| `community-medicine/COM308_Introduction to General_Epidemiology_300L-3rd class.md` |  | 300 Level | 300 | 2 | 36 | 2,105 | — | epidemiology |
| `community-medicine/Group 10.md` |  | 300 Level | 300 |  | 46 | 5,382 | — | general |
| `community-medicine/Group 3.md` |  | 300 Level | 300 |  | 33 | 5,281 | — | general |
| `community-medicine/Group 12.md` |  | 300 Level | 300 |  | 56 | 6,548 | — | general |
| `community-medicine/Group 11.md` |  | 300 Level | 300 |  | 49 | 5,710 | — | general |
| `community-medicine/Group 13.md` |  | 300 Level | 500 | 1 | 28 | 2,995 | — | research methods |
| `community-medicine/Group 6.md` |  | 300 Level | 300 |  | 24 | 2,897 | — | general |

## Course Outlines (2 files)

| Path | Area | Region / Topic | Level | Sem | Pages | ~Tokens | OCR conf | Topics |
|---|---|---|---:|---:|---:|---:|---:|---|
| `course-outlines/Medicine and Dentistry-CCMAS 2023-FINAL.md` |  |  |  |  | 275 | 183,772 | — | general |
| `course-outlines/course allocation 2026-2027 1st semester_261215_130458.md` |  |  |  |  | 10 | 4,840 | — | general |

## Exam Questions (43 files)

| Path | Area | Region / Topic | Level | Sem | Pages | ~Tokens | OCR conf | Topics |
|---|---|---|---:|---:|---:|---:|---:|---|
| `exam-questions/300-level/300lvl gross manual.md` |  | 300 Level | 300 |  | 71 | 1,818 | — | past questions |
| `exam-questions/300-level/anatomy-mcq.md` |  | 300 Level | 300 |  | 63 | 32,789 | — | past questions |
| `exam-questions/300-level/Anatomy-MCQ-ThoraxAbdomenandPelvis.md` |  | 300 Level | 300 |  | 146 | 45,016 | — | abdomen, past questions, pelvis & perineum, thorax |
| `exam-questions/mb-300/mb_high_yield_topics_checklist.md` |  | MB past papers (300L) | 300 |  | 1 | 9 | — | past questions |
| `exam-questions/mb-300/1000138511.md` |  | MB past papers (300L) | 300 |  | 1 | 338 | — | past questions |
| `exam-questions/mb-300/1000306953.md` |  | MB past papers (300L) | 300 |  | 1 | 418 | — | past questions |
| `exam-questions/mb-300/1000307095.md` |  | MB past papers (300L) | 300 |  | 1 | 248 | — | past questions |
| `exam-questions/mb-300/1000307307.md` |  | MB past papers (300L) | 300 |  | 1 | 268 | — | past questions |
| `exam-questions/mb-300/1000307799.md` |  | MB past papers (300L) | 300 |  | 1 | 378 | — | past questions |
| `exam-questions/mb-300/1000307802.md` |  | MB past papers (300L) | 300 |  | 1 | 504 | — | past questions |
| `exam-questions/mb-300/1000307805.md` |  | MB past papers (300L) | 300 |  | 1 | 404 | — | past questions |
| `exam-questions/mb-300/1000307808.md` |  | MB past papers (300L) | 300 |  | 1 | 645 | — | past questions |
| `exam-questions/mb-300/1000307811.md` |  | MB past papers (300L) | 300 |  | 1 | 485 | — | past questions |
| `exam-questions/mb-300/1000307814.md` |  | MB past papers (300L) | 300 |  | 1 | 585 | — | past questions |
| `exam-questions/mb-300/1000307817.md` |  | MB past papers (300L) | 300 |  | 1 | 598 | — | past questions |
| `exam-questions/mb-300/1000307820.md` |  | MB past papers (300L) | 300 |  | 1 | 406 | — | past questions |
| `exam-questions/mb-300/1000307823.md` |  | MB past papers (300L) | 300 |  | 1 | 527 | — | past questions |
| `exam-questions/mb-300/1000307826.md` |  | MB past papers (300L) | 300 |  | 1 | 230 | — | past questions |
| `exam-questions/mb-300/1000307829.md` |  | MB past papers (300L) | 300 |  | 1 | 340 | — | past questions |
| `exam-questions/mb-300/1000307832.md` |  | MB past papers (300L) | 300 |  | 1 | 121 | — | past questions |
| `exam-questions/mb-300/1000307833.md` |  | MB past papers (300L) | 300 |  | 1 | 226 | — | past questions |
| `exam-questions/mb-300/1000307834.md` |  | MB past papers (300L) | 300 |  | 1 | 134 | — | past questions |
| `exam-questions/mb-300/1000307835.md` |  | MB past papers (300L) | 300 |  | 1 | 224 | — | past questions |
| `exam-questions/mb-300/1000307837.md` |  | MB past papers (300L) | 300 |  | 1 | 121 | — | past questions |
| `exam-questions/mb-300/1000307838.md` |  | MB past papers (300L) | 300 |  | 1 | 191 | — | past questions |
| `exam-questions/mb-300/1000307845.md` |  | MB past papers (300L) | 300 |  | 1 | 459 | — | past questions |
| `exam-questions/mb-300/1000307846.md` |  | MB past papers (300L) | 300 |  | 1 | 348 | — | past questions |
| `exam-questions/mb-300/1000307847.md` |  | MB past papers (300L) | 300 |  | 1 | 687 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0005.md` |  | MB past papers (300L) | 300 |  | 1 | 578 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0006.md` |  | MB past papers (300L) | 300 |  | 1 | 317 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0007.md` |  | MB past papers (300L) | 300 |  | 1 | 402 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0008.md` |  | MB past papers (300L) | 300 |  | 1 | 357 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0020.md` |  | MB past papers (300L) | 300 |  | 1 | 233 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0023.md` |  | MB past papers (300L) | 300 |  | 1 | 465 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0032.md` |  | MB past papers (300L) | 300 |  | 1 | 560 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0034.md` |  | MB past papers (300L) | 300 |  | 1 | 452 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0038.md` |  | MB past papers (300L) | 300 |  | 1 | 468 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0060.md` |  | MB past papers (300L) | 300 |  | 1 | 364 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0076.md` |  | MB past papers (300L) | 300 |  | 1 | 199 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0079.md` |  | MB past papers (300L) | 300 |  | 1 | 263 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0082.md` |  | MB past papers (300L) | 300 |  | 1 | 732 | — | past questions |
| `exam-questions/mb-300/IMG-20251123-WA0083.md` |  | MB past papers (300L) | 300 |  | 1 | 938 | — | past questions |
| `exam-questions/mb-300/MB_High_Yield_Topics.md` |  | MB past papers (300L) | 300 |  | 2 | 771 | — | past questions |

## Misc (2 files)

| Path | Area | Region / Topic | Level | Sem | Pages | ~Tokens | OCR conf | Topics |
|---|---|---|---:|---:|---:|---:|---:|---|
| `misc/300-level/DISORDERS.md` |  | 300 Level | 300 |  | 4 | 211 | — | general |
| `misc/300-level/INTRODUCTION TO MLS 212 NEW.md` |  | 300 Level | 300 |  | 63 | 5,685 | — | general |

## Physiology (119 files)

| Path | Area | Region / Topic | Level | Sem | Pages | ~Tokens | OCR conf | Topics |
|---|---|---|---:|---:|---:|---:|---:|---|
| `physiology/300-level/git-physiology/GIT GROUP 12 - The Stomach.pptx.md` |  | 300 Level | 300 | 1 | 64 | 5,194 | — | abdomen, digestive, gastrointestinal physiology |
| `physiology/300-level/git-physiology/GIT GROUP 4.md` |  | 300 Level | 300 |  | 22 | 2,550 | — | carbohydrate metabolism |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 1 Cell Structure and Function.md` |  | 300 Level | 300 | 1 | 23 | 26,489 | — | general |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 10 Alterations in the Immune Response.md` |  | 300 Level | 300 | 1 | 23 | 31,669 | — | general |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 11 Alterations in White Blood Cells.md` |  | 300 Level | 300 | 1 | 14 | 17,402 | — | blood physiology |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 12 Alterations in Hemostasis and Blood Coagulation.md` |  | 300 Level | 300 | 1 | 11 | 12,737 | — | blood physiology |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 13 Alterations in Red Blood Cells.md` |  | 300 Level | 300 | 1 | 15 | 20,192 | — | blood physiology |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 14 Structure and Function of the Cardiovascular System.md` |  | 300 Level | 300 | 1 | 23 | 25,597 | — | cardiovascular |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 15 Alterations in Blood Flow.md` |  | 300 Level | 300 | 1 | 20 | 24,678 | — | blood physiology |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 16 Alterations in Blood Pressure.md` |  | 300 Level | 300 | 1 | 17 | 22,964 | — | blood physiology, cardiovascular, cardiovascular physiology |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 17 Alterations in Cardiac Function.md` |  | 300 Level | 300 | 1 | 29 | 38,267 | — | cardiovascular |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 18 Heart Failure and Circulatory Shock.md` |  | 300 Level | 300 | 1 | 19 | 25,773 | — | cardiovascular, thorax |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 19 Structure and Function of the Respiratory System.md` |  | 300 Level | 300 | 1 | 20 | 23,643 | — | respiratory, respiratory physiology |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 2 Tissue Adaptation and Injury.md` |  | 300 Level | 300 | 1 | 12 | 15,590 | — | general |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 20 Alterations in Respiratory Function - Infectious Disorders and Neoplasia.md` |  | 300 Level | 300 | 1 | 17 | 23,341 | — | respiratory, respiratory physiology |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 21 Alterations in Respiratory Function - Disorders of Gas Exchange.md` |  | 300 Level | 300 | 1 | 25 | 32,367 | — | respiratory, respiratory physiology |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 22 Control of Kidney Function.md` |  | 300 Level | 300 | 1 | 14 | 16,199 | — | abdomen, renal/urinary |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 23 Alterations in Renal Function.md` |  | 300 Level | 300 | 1 | 18 | 24,843 | — | renal/urinary |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 24 Renal Failure.md` |  | 300 Level | 300 | 1 | 13 | 17,864 | — | renal/urinary |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 25 Alterations in Urine Elimination.md` |  | 300 Level | 300 | 1 | 12 | 16,107 | — | general |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 26 Structure and Function of the Gastrointestinal System.md` |  | 300 Level | 300 | 1 | 14 | 15,660 | — | gastrointestinal physiology |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 27 Alterations in Gastrointestinal Function.md` |  | 300 Level | 300 | 1 | 21 | 27,873 | — | gastrointestinal physiology |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 28 Alterations in Hepatobiliary Function.md` |  | 300 Level | 300 | 1 | 23 | 29,434 | — | general |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 29 Alterations in Body Nutrition.md` |  | 300 Level | 300 | 1 | 12 | 16,810 | — | nutrition & vitamins |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 3 Genetic Control of Cell Function.md` |  | 300 Level | 300 | 1 | 14 | 16,026 | — | genetics |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 30 Organization and Control of the Endocrine System.md` |  | 300 Level | 300 | 1 | 9 | 9,638 | — | endocrine |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 31 Alterations in Pituitary, Thyroid, Parathyroid, and Adrenal Function.md` |  | 300 Level | 300 | 1 | 22 | 27,092 | — | endocrine |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 33 Alterations in the Male Reproductive System.md` |  | 300 Level | 300 | 1 | 21 | 27,846 | — | reproductive |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 34 Alterations in the Female Reproductive System.md` |  | 300 Level | 300 | 1 | 25 | 33,706 | — | reproductive |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 35 Sexually Transmitted Diseases.md` |  | 300 Level | 300 | 1 | 10 | 13,539 | — | general |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 36 Organization and Control of the Nervous System.md` |  | 300 Level | 300 | 1 | 30 | 33,575 | — | neuroanatomy |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 37 Alterations in Brain Function.md` |  | 300 Level | 300 | 1 | 29 | 38,306 | — | neuroanatomy |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 38 Alterations in Neuromuscular Function.md` |  | 300 Level | 300 | 1 | 29 | 37,116 | — | general |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 39 Pain.md` |  | 300 Level | 300 | 1 | 22 | 30,087 | — | general |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 4 Genetic and Congenital Disorders.md` |  | 300 Level | 300 | 1 | 14 | 17,986 | — | genetics |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 40 Alterations in Special Sensory Function.md` |  | 300 Level | 300 | 1 | 31 | 39,494 | — | neurophysiology |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 41 Structure and Function of the Skeletal System.md` |  | 300 Level | 300 | 1 | 10 | 11,248 | — | musculoskeletal |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 42 Alterations in the Skeletal System - Trauma, Infection, and Developmental Disorders.md` |  | 300 Level | 300 | 1 | 25 | 32,275 | — | musculoskeletal |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 43 Alterations in the Skeletal System - Metabolic and Rheumatoid Disorders.md` |  | 300 Level | 300 | 1 | 21 | 28,682 | — | musculoskeletal |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 44 Alterations in Skin Function and Integrity.md` |  | 300 Level | 300 | 1 | 27 | 32,042 | — | integumentary |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 5 Alterations in Cell Growth and Replication - Neoplasia.md` |  | 300 Level | 300 | 1 | 20 | 27,756 | — | nucleic acids |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 6 Alterations in Fluids, Electrolytes, and Acid-Base Balance.md` |  | 300 Level | 300 | 1 | 37 | 46,887 | — | renal physiology, respiratory physiology |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 7 Stress and Adaptation.md` |  | 300 Level | 300 | 1 | 13 | 17,041 | — | general |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 8 The Immune Response.md` |  | 300 Level | 300 | 1 | 16 | 18,034 | — | general |
| `physiology/300-level/pathophysiology/Essentials of Pathophysiology - Chapter 9 Inflammation, Tissue Repair, and Fever.md` |  | 300 Level | 300 | 1 | 18 | 22,674 | — | general |
| `physiology/300-level/Feedback Mechanisms in Neuroendocrinology.md` |  | 300 Level | 300 |  | 1 | 660 | — | homeostasis |
| `physiology/300-level/git-physiology/INTRODUCTION TO GIT.md` |  | 300 Level | 300 | 1 | 25 | 4,920 | — | gastrointestinal physiology |
| `physiology/300-level/git-physiology/GIT GROUP 2.md` |  | 300 Level | 300 |  | 120 | 16,882 | — | gastrointestinal physiology |
| `physiology/300-level/git-physiology/GIT HORMONES.md` |  | 300 Level | 300 |  | 16 | 2,665 | — | endocrine, gastrointestinal physiology |
| `physiology/300-level/git-physiology/GIT GROUP 3.md` |  | 300 Level | 300 | 1 | 47 | 9,177 | — | endocrine, gastrointestinal physiology |
| `physiology/300-level/neuroendocrinology/HISTORICAL ORIGINS AND CURRENT CONCEPTS OF CHANNELS OF...-1.md` |  | 300 Level | 300 |  | 58 | 7,059 | — | general |
| `physiology/300-level/git-physiology/GIT GROUP 8.md` |  | 300 Level | 300 |  | 65 | 6,399 | — | abdomen, digestive |
| `physiology/300-level/git-physiology/GIT GROUP 6.md` |  | 300 Level | 300 |  | 39 | 5,356 | — | gastrointestinal physiology, lipid metabolism |
| `physiology/300-level/git-physiology/GIT GROUP 7.md` |  | 300 Level | 300 | 1 | 62 | 9,257 | — | gastrointestinal physiology |
| `physiology/300-level/git-physiology/MOVEMENT IN THE SMALL INTESTINE.md` |  | 300 Level | 300 |  | 42 | 7,542 | — | general |
| `physiology/300-level/neuroendocrinology/Neuroendo x Pineal gland by Dr Nwangwa.md` |  | 300 Level | 300 |  | 63 | 2,040 | — | general |
| `physiology/300-level/neuroendocrinology/Neuroendocrine.md` |  | 300 Level | 300 |  | 81 | 6,042 | — | general |
| `physiology/300-level/OVARIAN PHYSIOLOGY AND OOGENESIS.md` |  | 300 Level | 300 |  | 13 | 894 | — | reproductive |
| `physiology/300-level/git-physiology/GIT GROUP 11.md` |  | 300 Level | 300 |  | 41 | 4,648 | — | abdomen, digestive, gastrointestinal physiology |
| `physiology/300-level/endocrinology/Parathyroid Gland and Calcium Metabolism (1).md` |  | 300 Level | 200 | 2 | 20 | 1,390 | — | general |
| `physiology/300-level/pathophysiology/PHS 305 -pathophysiology I (MBBS 300L).md` |  | 300 Level | 300 | 1 | 18 | 3,572 | — | general |
| `physiology/300-level/pathophysiology/PHS 311 Pathophs (MBBS 300L).md` |  | 300 Level | 300 | 1 | 29 | 6,620 | — | general |
| `physiology/300-level/endocrinology/Pregnancy, Parturition and Lactation.md` |  | 300 Level | 300 |  | 44 | 4,635 | — | general |
| `physiology/300-level/git-physiology/GIT GROUP 5.md` |  | 300 Level | 300 | 1 | 30 | 2,244 | — | amino acids & proteins, gastrointestinal physiology |
| `physiology/300-level/endocrinology/Endocrine system. Dr. Nwagwa.md` |  | 300 Level | 300 |  | 20 | 1,967 | — | general |
| `physiology/300-level/git-physiology/GIT GROUP 1 - GBA.md` |  | 300 Level | 300 | 1 | 22 | 2,297 | — | neuroanatomy |
| `physiology/300-level/git-physiology/GIT GROUP 9 - The Large Intestine.md` |  | 300 Level | 300 | 1 | 45 | 4,498 | — | abdomen, digestive, environmental health |
| `physiology/300-level/git-physiology/SALIVARY GLAND.md` |  | 300 Level | 300 |  | 20 | 2,815 | — | digestive |
| `physiology/300-level/git-physiology/GASTRIC SECRETION.md` |  | 300 Level | 300 |  | 31 | 5,158 | — | abdomen, digestive, gastrointestinal physiology |
| `physiology/300-level/endocrinology/THE THYROID GLAND.md` |  | 300 Level | 300 | 1 | 18 | 2,056 | — | endocrine, reproductive |
| `physiology/300-level/git-physiology/GIT GROUP 13.md` |  | 300 Level | 300 |  | 53 | 6,900 | — | general |
| `physiology/blood-physiology/AIDS Note.md` |  | Blood Physiology | 200 |  | 36 | 4,037 | — | blood physiology |
| `physiology/blood-physiology/Essentials of Medical Physiology - Section 2 Blood and Body Fluids.md` |  | Blood Physiology |  |  | 112 | 72,193 | — | blood physiology, homeostasis |
| `physiology/blood-physiology/HEMATOPOIESIS AND RED BLOOD CELLS.md` |  | Blood Physiology | 200 |  | 34 | 7,625 | — | blood physiology |
| `physiology/blood-physiology/HEMOGLOBIN.md` |  | Blood Physiology | 200 |  | 7 | 964 | — | amino acids & proteins, blood physiology |
| `physiology/blood-physiology/Lecture note on Platelets.md` |  | Blood Physiology | 200 |  | 128 | 9,009 | — | blood physiology |
| `physiology/blood-physiology/reticuloendothelialsystem.md` |  | Blood Physiology | 200 |  | 34 | 1,728 | — | blood physiology |
| `physiology/cardiovascular-system/Essentials of Medical Physiology - Section 8 Cardiovascular System.md` |  | Cardiovascular System |  |  | 153 | 99,755 | — | cardiovascular |
| `physiology/cardiovascular-system/PHS 205 (MBBS) - CVS.md` |  | Cardiovascular System | 200 | 1 | 69 | 9,313 | — | cardiovascular |
| `physiology/cardiovascular-system/PHS 212 and 216.md` |  | Cardiovascular System | 200 |  | 34 | 4,079 | — | cardiovascular |
| `physiology/endocrine-system/Essentials of Medical Physiology - Section 6 Endocrinology.md` |  | Endocrine System |  |  | 91 | 63,521 | — | endocrine |
| `physiology/gastrointestinal-system/Essentials of Medical Physiology - Section 4 Digestive System.md` |  | Gastrointestinal System | 300 | 1 | 85 | 53,874 | — | digestive, gastrointestinal physiology |
| `physiology/intro-to-physiology/AUTONOMIC DYSFUNCTION.md` |  | Intro To Physiology | 200 |  | 12 | 1,708 | — | neuroanatomy |
| `physiology/intro-to-physiology/CARDIAC MUSCLE.md` |  | Intro To Physiology | 200 |  | 23 | 3,492 | — | cardiovascular, musculoskeletal |
| `physiology/intro-to-physiology/Essentials of Medical Physiology - Section 1 General Physiology.md` |  | Intro To Physiology |  |  | 51 | 36,949 | — | general |
| `physiology/intro-to-physiology/HOMEOSTASIS.md` |  | Intro To Physiology | 200 |  | 11 | 1,990 | — | homeostasis |
| `physiology/intro-to-physiology/Mechanism of Skeletal.md` |  | Intro To Physiology | 200 |  | 34 | 5,960 | — | muscle physiology, musculoskeletal |
| `physiology/intro-to-physiology/NEURON.md` |  | Intro To Physiology | 200 |  | 32 | 6,066 | — | neuroanatomy |
| `physiology/intro-to-physiology/INTRODUCTION TO PHYSIOLOGY OF EXCITABLE TISSUE.md` |  | Intro To Physiology | 200 |  | 10 | 1,336 | — | general |
| `physiology/intro-to-physiology/skeletal muscle.md` |  | Intro To Physiology | 200 |  | 44 | 7,235 | — | muscle physiology, musculoskeletal |
| `physiology/intro-to-physiology/SMOOTH MUSCLE.md` |  | Intro To Physiology | 200 |  | 20 | 3,706 | — | muscle physiology, musculoskeletal |
| `physiology/intro-to-physiology/Sympathetic and Parasympathetic blockers.md` |  | Intro To Physiology | 300 | 1 | 24 | 1,836 | — | general |
| `physiology/intro-to-physiology/Synaptic Transmission.md` |  | Intro To Physiology | 200 |  | 26 | 4,255 | — | neuroanatomy, neurophysiology |
| `physiology/intro-to-physiology/The Cell and its function 2.md` |  | Intro To Physiology | 200 | 1 | 56 | 8,337 | — | general |
| `physiology/intro-to-physiology/TRANSPORT OF SUBSTANCE THROUGH THE CELL MEMBRANE [Autosaved].md` |  | Intro To Physiology | 200 |  | 52 | 8,976 | — | general |
| `physiology/muscle-physiology/Essentials of Medical Physiology - Section 3 Muscle Physiology.md` |  | Muscle Physiology |  |  | 52 | 32,560 | — | muscle physiology, musculoskeletal |
| `physiology/neuro-physiology/NEUROPHYSIOLOGY.md` |  | Neuro Physiology | 200 |  | 22 | 3,902 | — | neuroanatomy |
| `physiology/neuro-physiology/Essentials of Medical Physiology - Section 10 Nervous System.md` |  | Neuro Physiology | 200 | 2 | 207 | 133,015 | — | neuroanatomy |
| `physiology/neuro-physiology/HYPOTHALAMUS_075537.md` |  | Neuro Physiology | 200 |  | 14 | 3,399 | — | endocrine, neuroanatomy |
| `physiology/neuro-physiology/INTRODUCTION to neurophysiology.md` |  | Neuro Physiology | 200 | 2 | 21 | 2,552 | — | neuroanatomy, neurophysiology |
| `physiology/neuro-physiology/Sensory System and Physiology of Receptors_075618.md` |  | Neuro Physiology | 200 |  | 23 | 4,277 | — | neuroanatomy |
| `physiology/neuro-physiology/PROPRIOCEPTORS_075556.md` |  | Neuro Physiology | 200 |  | 27 | 6,010 | — | neuroanatomy |
| `physiology/neuro-physiology/REFELEX ACTIVITY_075612.md` |  | Neuro Physiology | 200 | 2 | 17 | 3,599 | — | neuroanatomy |
| `physiology/neuro-physiology/sensory system_075645.md` |  | Neuro Physiology | 200 |  | 40 | 6,688 | — | neuroanatomy |
| `physiology/neuro-physiology/VESTIBULAR APPARATUS_075822.md` |  | Neuro Physiology | 200 |  | 25 | 6,267 | — | neuroanatomy |
| `physiology/renal-physiology/Essentials of Medical Physiology - Section 5 Renal Physiology and Skin.md` |  | Renal Physiology | 200 | 2 | 63 | 39,468 | — | integumentary, renal physiology, renal/urinary |
| `physiology/renal-physiology/BODY FLUID_084128.md` |  | Renal Physiology | 200 | 2 | 17 | 3,001 | — | renal physiology, renal/urinary |
| `physiology/renal-physiology/RENAL PHYSIOLOGY_084631.md` |  | Renal Physiology | 200 | 2 | 64 | 11,687 | — | renal physiology, renal/urinary |
| `physiology/reproductive-system/Essentials of Medical Physiology - Section 7 Reproductive System.md` |  | Reproductive System |  |  | 64 | 42,733 | — | reproductive |
| `physiology/respiratory-physiology/Resp IV (Pics)_072357.md` |  | Respiratory Physiology | 200 |  | 9 | 716 | — | respiratory, respiratory physiology |
| `physiology/respiratory-physiology/Essentials of Medical Physiology - Section 9 Respiratory System and Environmental Physiology.md` |  | Respiratory Physiology |  |  | 80 | 52,385 | — | respiratory, respiratory physiology |
| `physiology/respiratory-physiology/RESP III (Gas Ex).md` |  | Respiratory Physiology | 200 | 2 | 10 | 854 | — | respiratory, respiratory physiology |
| `physiology/respiratory-physiology/RESP Vb (Control; MBBS.)_070021.md` |  | Respiratory Physiology | 200 |  | 30 | 2,562 | — | respiratory, respiratory physiology |
| `physiology/respiratory-physiology/RESP VI (Appl Physiol)_070036.md` |  | Respiratory Physiology | 200 | 2 | 8 | 695 | — | respiratory, respiratory physiology |
| `physiology/respiratory-physiology/RESP VIa (Deep Sea + High Altitude)_070038.md` |  | Respiratory Physiology | 200 |  | 16 | 1,230 | — | respiratory, respiratory physiology |
| `physiology/respiratory-physiology/RESP VIb (EXERCISE AND RESPIRATION)_070043.md` |  | Respiratory Physiology | 200 | 2 | 8 | 517 | — | respiratory, respiratory physiology |
| `physiology/respiratory-physiology/RESP IV (Transp)_072425.md` |  | Respiratory Physiology | 200 | 2 | 24 | 2,092 | — | respiratory, respiratory physiology |
| `physiology/respiratory-physiology/Ventilation - Perfussion Ratio.md` |  | Respiratory Physiology | 200 | 2 | 16 | 1,405 | — | respiratory, respiratory physiology |
| `physiology/special-senses/Essentials of Medical Physiology - Section 11 Special Senses.md` |  | Special Senses |  |  | 131 | 91,080 | — | general |

## Duplicate groups

Canonical file first (most complete by page count).

- **`100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 6 Thallophytes (1).md`**
  - `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 4 Thallophytes (1).md` (49% vocabulary overlap)
  - `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 6 Thallophytes (1) 1749228695960.md` (49% vocabulary overlap)
- **`100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 9 Spermetophyte.md`**
  - `100-level/2-second-semester/BIO 102 - General Biology II/Lecture Slides/BL 9 Spermetophyte 2.md` (51% vocabulary overlap)
- **`100-level/2-second-semester/GST 112 - Nigerian People and Culture/Lecture Slides/NPC 101 (25 26) Study Guide Updated.md`**
  - `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Lecture Slides/NPC 26 STUDY NOTE.md` (55% vocabulary overlap)
- **`100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0098.md`**
  - `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0019.md` (67% vocabulary overlap)
- **`100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0111.md`**
  - `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0024.md` (67% vocabulary overlap)
- **`100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0112.md`**
  - `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0026.md` (59% vocabulary overlap)
- **`100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0113.md`**
  - `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0021.md` (70% vocabulary overlap)
- **`100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0115.md`**
  - `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0020.md` (62% vocabulary overlap)
- **`100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0015.md`**
  - `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0114.md` (53% vocabulary overlap)
- **`100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0028.md`**
  - `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0098.md` (67% vocabulary overlap)
  - `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20200601 WA0110.md` (67% vocabulary overlap)
  - `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/IMG 20210913 WA0019.md` (67% vocabulary overlap)
- **`100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/Npc 2.md`**
  - `100-level/2-second-semester/GST 112 - Nigerian People and Culture/Past Questions/Npc Past Question.md` (59% vocabulary overlap)
- **`100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/MEDICAL SOCIOLOGY 2020 E LEARNING.md`**
  - `100-level/2-second-semester/MED 112 - Medical Sociology/Lecture Slides/MEDICAL SOCIOLOGY 2025-26.md` (62% vocabulary overlap)
- **`100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 4469.md`**
  - `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 20200602 WA0356.md` (49% vocabulary overlap)
- **`100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 4470.md`**
  - `100-level/2-second-semester/MED 112 - Medical Sociology/Past Questions/IMG 20200602 WA0354.md` (46% vocabulary overlap)

## OCR quality

Documents with pages under 50% OCR confidence are worth checking before quoting them. Full ranking: `ocr-report.md` (generated by `tools/ocr_report.py`).

| Path | Mean OCR conf | Low-confidence pages |
|---|---:|---:|
| `anatomy/ANATOMY OF D TRACHEA.md` | 0% | 1 |
| `anatomy/ANTERIOR AND MEDIAL COMPARTMENTS OF THE THIGH.md` | 0% | 2 |
| `anatomy/Histology of Blood 22 23.md` | 0% | 2 |
| `anatomy/PHARYNGEAL APPARATUS LECTURE.md` | 0% | 1 |
| `anatomy/Histology of Trachea and Lungs.md` | 23% | 3 |
| `anatomy/ANTERIOR TRIANGLE OF THE NECK.md` | 27% | 2 |
| `anatomy/PHALLUS ANATOMY_080956.md` | 33% | 10 |
| `anatomy/POSTERIOR TRIANGLE OF NECK.md` | 36% | 1 |
| `anatomy/ARM, CUBITAL FOSSA AND AXILLA 1.md` | 42% | 3 |
| `anatomy/INFRATEMPORAL FOSSA 2.md` | 42% | 3 |
| `anatomy/TEMPORAL INFRA TEM.md` | 42% | 5 |
| `anatomy/2 Thoracic Wall '25 2.md` | 43% | 2 |
| `anatomy/PROSTATE GLAND AND SEMINAL VESSICLES_081028.md` | 43% | 5 |
| `anatomy/Thalamus 2026.md` | 43% | 2 |
| `anatomy/CELL I.md` | 44% | 3 |
| `anatomy/Cerebellum.md` | 44% | 1 |
| `anatomy/DIGESTIVE SYSTEM II S and L intestine NEW IJEOMA.md` | 44% | 7 |
| `anatomy/ANATOMY OF THE  POSTERIOR ABDOMINAL WALL.md` | 45% | 4 |
| `anatomy/DEVELOPMENT OF BODY CAVITIES.md` | 46% | 1 |
| `anatomy/Development of the respiratory system.md` | 46% | 1 |
| `anatomy/FASCIAL COVERING OF THE NECK.md` | 46% | 1 |
| `anatomy/Histology of the ear.md` | 46% | 1 |
| `anatomy/LUMBOSACRAL PLEXUS_044701.md` | 46% | 3 |
| `anatomy/The Auditory Pathway.md` | 46% | 1 |
| `anatomy/5. OVERVIEW OF MALE & FEMALE REPRODUCTIVE SYSTEM - Copy.md` | 47% | 1 |
