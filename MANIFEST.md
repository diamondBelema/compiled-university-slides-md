# Manifest

119 lecture notes, text-only, page-aligned to the source PDFs.

## How an agent should use this

1. Read this file or `manifest.json` first — do not load `ALL-NOTES.md` unless you need everything.
2. Pick the smallest set of files by `area` / `topics` / `region` that answers the question.
3. Fetch raw Markdown from `https://raw.githubusercontent.com/diamondBelema/university-slides-md/main/<file>`.
4. Cite findings as `<title>, page N` using the `## Page N` markers.

## Fields (manifest.json)

| Field | Meaning |
|---|---|
| `file` | Markdown filename in the repo root |
| `title` | Lecture title (from the document H1) |
| `area` | Embryology, Histology, Gross Anatomy, Neuroanatomy, Genetics |
| `region` | Body region or course area when known |
| `level` | 200 or 300 level (null if unknown) |
| `semester` | 1 or 2 (null if unknown) |
| `course_code` | ANA course code when stated in the filename |
| `pages` | Slide count (page markers match this) |
| `text_pages` / `ocr_pages` | Pages with native text vs OCR of images |
| `tokens_est` | Rough token estimate (characters ÷ 4) |
| `topics` | Systems/topics for retrieval filtering |
| `near_duplicate_of` | Canonical file when this is a less complete copy |
| `source_pdf` | Path of the source PDF in the companion repo |

## Summary

| Area | Files | Pages | ~Tokens |
|---|---:|---:|---:|
| Embryology | 17 | 623 | 63,464 |
| Genetics | 2 | 144 | 13,001 |
| Gross Anatomy | 58 | 3182 | 284,245 |
| Histology | 29 | 1745 | 152,209 |
| Neuroanatomy | 13 | 917 | 84,956 |

## Files

| File | Area | Region / Course | Level | Sem | Pages | ~Tokens | Topics |
|---|---|---|---:|---:|---:|---:|---|
| `5. OVERVIEW OF MALE & FEMALE REPRODUCTIVE SYSTEM - Copy.md` | Embryology |  | 200 | 1 | 50 | 4,841 | embryology, reproductive |
| `8. THIRD WEEK OF DEVELOPMENT.md` | Embryology |  | 200 | 1 | 9 | 1,079 | embryology |
| `ANA 222 Musculoskeletal system 2023.md` | Embryology | ANA 222 | 200 | 2 | 138 | 9,018 | embryology, musculoskeletal |
| `DEVELOPMENT OF BODY CAVITIES.md` | Embryology |  | 200 | 2 | 12 | 1,371 | embryology |
| `DEVELOPMENT OF THE DIGESTIVE SYSTEM_071249.md` | Embryology |  | 200 | 2 | 48 | 5,208 | digestive, embryology |
| `Development of the ear and the eyes.md` | Embryology |  | 300 |  | 35 | 3,300 | embryology, special senses |
| `Development of the respiratory system.md` | Embryology |  | 200 | 2 | 14 | 1,544 | embryology, respiratory |
| `Development of the tongue and thyroid gland.md` | Embryology |  | 300 |  | 20 | 1,724 | embryology, endocrine |
| `Embryonic Period.md` | Embryology |  | 200 | 1 | 33 | 4,001 | embryology |
| `FERTILIZATION AND CLEAVAGE.md` | Embryology |  | 200 | 1 | 34 | 3,176 | embryology, reproductive |
| `FETAL MEMBRANE AND PLACENTATION.md` | Embryology |  | 200 | 1 | 44 | 4,808 | embryology |
| `HEART DIAGRAGM & URINARY SYSTEM.md` | Embryology |  | 200 | 2 | 62 | 12,066 | cardiovascular, embryology, renal/urinary, thorax |
| `INTEGUMENTARY.md` | Embryology |  | 200 | 2 | 18 | 1,662 | embryology, integumentary |
| `NEURO-EMBRYOGENESIS.md` | Embryology |  | 300 |  | 16 | 2,042 | embryology, neuroanatomy |
| `PHARYNGEAL APPARATUS LECTURE.md` | Embryology |  | 300 |  | 10 | 1,564 | embryology, head & neck |
| `SECOND WEEK OF HUMAN DEVELOPMENT.md` | Embryology |  | 200 | 1 | 13 | 1,173 | embryology |
| `DEVELOPMENT OF THE FACE '26.md` | Embryology | Head & Neck | 300 |  | 67 | 4,887 | embryology, head & neck, musculoskeletal |
| `ANA 310 CYTOGENETICS AND CHROMOSOMAL ABBERATION.md` | Genetics | ANA 310 | 300 |  | 96 | 7,556 | genetics |
| `INTRODUCTION ,HISTORICAL AND MEDICAL IMPORTANCE OF GENETICS IJEOMA.md` | Genetics |  | 300 |  | 48 | 5,445 | genetics |
| `Anatomy lecturer note.md` | Gross Anatomy |  | 300 |  | 14 | 2,917 | general anatomy |
| `ANATOMY OF D TRACHEA.md` | Gross Anatomy |  | 300 |  | 23 | 2,643 | head & neck, respiratory |
| `INFRATEMPORAL FOSSA 2.md` | Gross Anatomy |  | 300 |  | 28 | 2,398 | head & neck |
| `ANA 311 ORAL CAVITY [Autosaved].md` | Gross Anatomy | Head & Neck | 300 |  | 65 | 7,286 | digestive, head & neck |
| `ANATOMY OF THE HYOID BONE  (1).md` | Gross Anatomy | Head & Neck | 300 |  | 32 | 2,376 | head & neck, musculoskeletal |
| `ANTERIOR TRIANGLE OF THE NECK.md` | Gross Anatomy | Head & Neck | 300 |  | 27 | 3,267 | head & neck |
| `FASCIAL COVERING OF THE NECK.md` | Gross Anatomy | Head & Neck | 300 |  | 17 | 4,667 | head & neck |
| `NASAL CAVITY 26.md` | Gross Anatomy | Head & Neck | 300 |  | 61 | 3,815 | head & neck |
| `NEW  LARYNX  UNIVERSITY OF MEDICAL SCIENCES-2026.md` | Gross Anatomy | Head & Neck | 300 |  | 121 | 10,340 | head & neck, respiratory |
| `POSTERIOR TRIANGLE OF NECK.md` | Gross Anatomy | Head & Neck | 300 |  | 20 | 1,875 | head & neck |
| `Scalp and the face.md` | Gross Anatomy | Head & Neck | 300 |  | 52 | 4,088 | head & neck, musculoskeletal |
| `TEMPORAL INFRA TEM.md` | Gross Anatomy | Head & Neck | 300 |  | 37 | 2,248 | head & neck |
| `The Orbit and Eye.md` | Gross Anatomy | Head & Neck | 300 |  | 32 | 2,765 | head & neck, special senses |
| `14. Anatomy of the Leg and ankle.md` | Gross Anatomy | LOWER LIMB | 200 |  | 94 | 7,103 | lower limb, musculoskeletal |
| `ANTERIOR AND MEDIAL COMPARTMENTS OF THE THIGH.md` | Gross Anatomy | LOWER LIMB | 200 |  | 16 | 1,676 | lower limb, musculoskeletal |
| `FOOT & ITS ARCHES 211.md` | Gross Anatomy | LOWER LIMB | 200 |  | 32 | 2,710 | lower limb, musculoskeletal |
| `FOOT AND ITS MUSCLES.md` | Gross Anatomy | LOWER LIMB | 200 |  | 101 | 6,272 | lower limb, musculoskeletal |
| `GLUTEAL REGION.md` | Gross Anatomy | LOWER LIMB | 200 |  | 115 | 8,749 | lower limb, musculoskeletal |
| `Hip Joint '26.md` | Gross Anatomy | LOWER LIMB | 200 |  | 45 | 3,150 | lower limb, musculoskeletal |
| `LUMBOSACRAL PLEXUS_044701.md` | Gross Anatomy | LOWER LIMB | 200 |  | 35 | 4,140 | lower limb, musculoskeletal |
| `PAMO  KNEE UNIVERSITY OF MEDICAL SCIENCES UPDATED.md` | Gross Anatomy | LOWER LIMB | 200 |  | 95 | 9,308 | lower limb, musculoskeletal |
| `PAMO UNIVERSITY OF MEDICAL SCIENCES THIGH CURRENT ED.md` | Gross Anatomy | LOWER LIMB | 200 |  | 140 | 11,020 | lower limb, musculoskeletal |
| `The Anterior and Medial Thigh regions &.md` | Gross Anatomy | LOWER LIMB | 200 |  | 53 | 4,156 | lower limb, musculoskeletal |
| `THE POPLITEAL FOSSA UPDATED 2.md` | Gross Anatomy | LOWER LIMB | 200 |  | 22 | 2,274 | lower limb, musculoskeletal |
| `16 PERINEUM PPT.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 |  | 27 | 2,014 | pelvis & perineum |
| `NEW Male and Female Pelvic Viscera.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 |  | 66 | 4,930 | pelvis & perineum |
| `Pelvis, Pelvic Walls & Joints.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 |  | 72 | 6,771 | musculoskeletal, pelvis & perineum |
| `PERINEUM PPT.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 |  | 35 | 2,256 | pelvis & perineum |
| `PHALLUS ANATOMY_080956.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 |  | 33 | 2,977 | pelvis & perineum, reproductive |
| `PROSTATE GLAND AND SEMINAL VESSICLES_081028.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 |  | 37 | 3,212 | pelvis & perineum, reproductive |
| `RECTUM NEW.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 |  | 70 | 4,912 | pelvis & perineum |
| `SCROTUM_081031.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 |  | 22 | 1,451 | pelvis & perineum |
| `URINARY BLADDER PPT LECTURE_071401.md` | Gross Anatomy | PELVIS AND PERINEUM | 200 |  | 36 | 3,128 | pelvis & perineum, renal/urinary |
| `1 Thoracic Wall '25 1.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 45 | 4,164 | thorax ⧉ `1 Thoracic Wall '25 1 (2).md` |
| `1 Thoracic Wall '25 1 (2).md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 50 | 4,979 | thorax |
| `10 Liver I '25.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 54 | 7,594 | abdomen, digestive |
| `11 Gallbladder, Pancreas and Spleen '25.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 63 | 7,435 | abdomen, digestive |
| `2 Thoracic Wall '25 2.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 26 | 2,298 | thorax |
| `5 THE ANTEROLATERAL ABDOMINAL WALL PPT.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 35 | 3,210 | abdomen ⧉ `ANTEROLATERAL ABDOMINAL WALL PPT.md` |
| `ANA 221 stomach & intestine.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 153 | 13,654 | abdomen, digestive |
| `ANATOMY OF THE  POSTERIOR ABDOMINAL WALL.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 44 | 7,595 | abdomen |
| `ANTEROLATERAL ABDOMINAL WALL PPT.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 40 | 3,331 | abdomen |
| `Kidney and ureter note.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 12 | 1,949 | abdomen, renal/urinary |
| `NEW PUMS- MEDIASTINUM. NEW.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 80 | 5,316 | respiratory, thorax |
| `Plueral and Lungs New 200L.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 126 | 11,847 | respiratory, thorax |
| `The Overview of Mediastinum - middle mediastinum heart and pericardium .md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 85 | 7,645 | cardiovascular, respiratory, thorax |
| `The Peritoneum, Peritoneal cavity, Mesentery and abdominal blood vessels,.md` | Gross Anatomy | THORAX AND ABDOMEN | 200 |  | 101 | 7,500 | abdomen, digestive |
| `ARM, CUBITAL FOSSA & ELBOW JOINT 2.md` | Gross Anatomy | UPPER LIMB | 200 |  | 42 | 4,951 | musculoskeletal, upper limb |
| `ARM, CUBITAL FOSSA AND AXILLA 1.md` | Gross Anatomy | UPPER LIMB | 200 |  | 43 | 3,296 | musculoskeletal, upper limb |
| `AXILLA.md` | Gross Anatomy | UPPER LIMB | 200 |  | 97 | 9,484 | musculoskeletal, upper limb |
| `Forearm.md` | Gross Anatomy | UPPER LIMB | 200 |  | 58 | 5,378 | musculoskeletal, upper limb |
| `THE ARM.md` | Gross Anatomy | UPPER LIMB | 200 |  | 17 | 1,826 | musculoskeletal, upper limb |
| `The hand and the wrist joint .md` | Gross Anatomy | UPPER LIMB | 200 |  | 98 | 6,298 | musculoskeletal, upper limb |
| `The Pectoral Region and Mammary gland.md` | Gross Anatomy | UPPER LIMB | 200 |  | 87 | 7,251 | musculoskeletal, upper limb |
| `Cervical and Thoracic Osteology (7).md` | Gross Anatomy | Vertebral Column | 300 |  | 22 | 2,410 | musculoskeletal, thorax |
| `Cervical vertebrae.md` | Gross Anatomy | Vertebral Column | 300 |  | 5 | 639 | musculoskeletal |
| `VERTEBRAL COLUMN-CURRENT ;UPDATED - part1of2.md` | Gross Anatomy | Vertebral Column (part 1/2) | 300 |  | 62 | 4,712 | musculoskeletal |
| `VERTEBRAL COLUMN-CURRENT ;UPDATED - part2of2.md` | Gross Anatomy | Vertebral Column (part 2/2) | 300 |  | 62 | 6,589 | musculoskeletal |
| `4. Respiratory 1.md` | Histology |  | 200 | 2 | 45 | 3,365 | respiratory |
| `4. Respiratory 2.md` | Histology |  | 200 | 2 | 61 | 4,350 | respiratory |
| `Bone 1 '25 .md` | Histology |  | 200 | 1 | 47 | 3,429 | musculoskeletal |
| `Bone 2 '25 .md` | Histology |  | 200 | 1 | 42 | 3,315 | musculoskeletal |
| `Cartilage '23.md` | Histology |  | 200 | 1 | 36 | 1,931 | histology basics |
| `CELL I.md` | Histology |  | 200 | 1 | 44 | 3,778 | histology basics |
| `CELL II - IJEOMA - Copy.md` | Histology |  | 200 | 1 | 59 | 4,986 | histology basics |
| `CONNECTIVE TISSUE '23.md` | Histology |  | 200 | 1 | 82 | 7,567 | histology basics |
| `CVS '26 1_101721.md` | Histology |  | 200 | 2 | 35 | 3,107 | cardiovascular |
| `CVS '26 2_101919.md` | Histology |  | 200 | 2 | 60 | 5,748 | cardiovascular |
| `DIGESTIVE SYSTEM II S and L intestine NEW IJEOMA.md` | Histology |  | 200 | 2 | 115 | 13,950 | abdomen, digestive |
| `Endocrine System 1 '25.md` | Histology |  | 300 |  | 55 | 3,862 | endocrine |
| `Endocrine System 2.md` | Histology |  | 300 |  | 55 | 4,605 | endocrine |
| `EPITHELIAL GLANDS '23.md` | Histology |  | 200 | 1 | 70 | 3,144 | histology basics |
| `Female Reproductive System '24.md` | Histology |  | 200 | 2 | 57 | 4,985 | reproductive |
| `Histology of Blood 22 23.md` | Histology |  | 200 | 1 | 99 | 11,234 | histology basics |
| `Histology of the ear.md` | Histology |  | 300 |  | 34 | 4,089 | special senses |
| `Histology of Trachea and Lungs.md` | Histology |  | 200 | 2 | 45 | 3,764 | head & neck, respiratory, thorax |
| `INTEGUMENTARY SYSTEM.md` | Histology |  | 200 | 2 | 63 | 7,398 | integumentary |
| `INTRODUCTION TO EPITHELIAL TISSUES '23.md` | Histology |  | 200 | 1 | 78 | 5,027 | histology basics |
| `Male Reproductive System '24.md` | Histology |  | 200 | 2 | 46 | 3,506 | reproductive |
| `Muscle 1 skeletal.md` | Histology |  | 200 | 1 | 71 | 5,443 | musculoskeletal |
| `Muscle 2 cardiac and smooth.md` | Histology |  | 200 | 1 | 48 | 4,095 | cardiovascular, musculoskeletal |
| `Nervous Tissue (CNS).md` | Histology |  | 200 | 1 | 64 | 6,768 | histology basics, neuroanatomy |
| `Nervous Tissue (PNS).md` | Histology |  | 200 | 1 | 47 | 4,052 | histology basics |
| `Overview of the Histology of the CNS.md` | Histology |  | 300 |  | 30 | 2,246 | neuroanatomy |
| `The Lymphoid tissue.md` | Histology |  | 200 | 2 | 70 | 6,616 | histology basics |
| `Urinary System.md` | Histology |  | 200 | 2 | 94 | 7,955 | renal/urinary |
| `URINARY SYSTEM '25.md` | Histology |  | 300 |  | 93 | 7,894 | renal/urinary ⧉ `Urinary System.md` |
| `ASC_DESC PATHWAYS.md` | Neuroanatomy |  | 300 |  | 152 | 15,342 | neuroanatomy |
| `Autonomic Nervous System.md` | Neuroanatomy |  | 300 |  | 43 | 5,619 | neuroanatomy |
| `Blood Supply of the Brain. 2526.md` | Neuroanatomy |  | 300 |  | 33 | 3,048 | cardiovascular, neuroanatomy |
| `Cerebellum.md` | Neuroanatomy |  | 300 |  | 42 | 3,536 | neuroanatomy |
| `CEREBRUM1 ED.md` | Neuroanatomy |  | 300 |  | 114 | 10,773 | general anatomy |
| `CRANIAL NERVES '22.md` | Neuroanatomy |  | 300 |  | 141 | 13,960 | neuroanatomy |
| `INTRO. TO NERVOUS SYSTEM Real.md` | Neuroanatomy |  | 300 |  | 46 | 5,043 | neuroanatomy |
| `LIMBIC SYSTEM AND OLFACTORY.md` | Neuroanatomy |  | 300 |  | 41 | 4,088 | neuroanatomy |
| `MENINGES AND BLOOD SUPPLY TO THE BRAIN '25.md` | Neuroanatomy |  | 300 |  | 75 | 5,858 | cardiovascular, neuroanatomy |
| `Spinal Cord for 3rd year.md` | Neuroanatomy |  | 300 |  | 40 | 2,826 | neuroanatomy |
| `Thalamus 2026.md` | Neuroanatomy |  | 300 |  | 48 | 5,634 | neuroanatomy |
| `The Auditory Pathway.md` | Neuroanatomy |  | 300 |  | 13 | 994 | neuroanatomy, special senses |
| `1 osteology of the skull.md` | Neuroanatomy | Head & Neck | 300 |  | 129 | 8,235 | head & neck, musculoskeletal |

## Split files

These are page ranges of one long PDF. `pages` is the part; `source_pages` in `manifest.json` is the whole document.

- `VERTEBRAL COLUMN-CURRENT ;UPDATED - part1of2.md` — pages for part 1/2 of a 124-page source
- `VERTEBRAL COLUMN-CURRENT ;UPDATED - part2of2.md` — pages for part 2/2 of a 124-page source

## Duplicate groups

Canonical file first (most complete by page count). Others are near-copies; prefer the canonical file.

- **`1 Thoracic Wall '25 1 (2).md`**
  - `1 Thoracic Wall '25 1.md` (79% vocabulary overlap)
- **`ANTEROLATERAL ABDOMINAL WALL PPT.md`**
  - `5 THE ANTEROLATERAL ABDOMINAL WALL PPT.md` (64% vocabulary overlap)
- **`Urinary System.md`**
  - `URINARY SYSTEM '25.md` (99% vocabulary overlap)

## Related, not duplicates

Same body region / shared vocabulary but different lectures. Do not treat as copies.

- 75% — `ASC_DESC PATHWAYS.md` ↔ `CEREBRUM1 ED.md`
- 43% — `PAMO  KNEE UNIVERSITY OF MEDICAL SCIENCES UPDATED.md` ↔ `THE POPLITEAL FOSSA UPDATED 2.md`
- 42% — `GLUTEAL REGION.md` ↔ `Hip Joint '26.md`
- 42% — `16 PERINEUM PPT.md` ↔ `PERINEUM PPT.md`
