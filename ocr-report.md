# OCR quality report

Confidence comes from Tesseract on every OCR page (1048 pages scored). Typed slides with figures often score low without being wrong; a page below 30% usually means handwriting, a photo of a screen, or a diagram with labels.

## Worst documents

| Mean conf | OCR pages | Pages under 50% | File | Path |
|---|---:|---:|---|---|
| 19% | 1 | 1 | TEMPORAL INFRA TEM | `anatomy/TEMPORAL INFRA TEM.md` |
| 54% | 3 | 1 | FERTILIZATION AND CLEAVAGE | `anatomy/FERTILIZATION AND CLEAVAGE.md` |
| 55% | 6 | 3 | PHALLUS ANATOMY_080956 | `anatomy/PHALLUS ANATOMY_080956.md` |
| 61% | 10 | 3 | DIGESTIVE SYSTEM II S and L intestine NEW IJEOMA | `anatomy/DIGESTIVE SYSTEM II S and L intestine NEW IJEOMA.md` |
| 64% | 6 | 1 | PROSTATE GLAND AND SEMINAL VESSICLES_081028 | `anatomy/PROSTATE GLAND AND SEMINAL VESSICLES_081028.md` |
| 65% | 4 | 1 | Overview of the Histology of the CNS | `anatomy/Overview of the Histology of the CNS.md` |
| 68% | 17 | 2 | ANA 310 CYTOGENETICS AND CHROMOSOMAL ABBERATION | `anatomy/ANA 310 CYTOGENETICS AND CHROMOSOMAL ABBERATION.md` |
| 70% | 3 | 1 | INFRATEMPORAL FOSSA 2 | `anatomy/INFRATEMPORAL FOSSA 2.md` |
| 70% | 14 | 4 | VERTEBRAL COLUMN-CURRENT ;UPDATED - part1of2 | `anatomy/VERTEBRAL COLUMN-CURRENT ;UPDATED - part1of2.md` |
| 70% | 6 | 1 | Female Reproductive System '24 | `anatomy/Female Reproductive System '24.md` |
| 71% | 24 | 4 | CEREBRUM1 ED | `anatomy/CEREBRUM1 ED.md` |
| 71% | 5 | 0 | The Lymphoid tissue | `anatomy/The Lymphoid tissue.md` |
| 72% | 19 | 3 | The hand and the wrist joint  | `anatomy/The hand and the wrist joint .md` |
| 73% | 1 | 0 | POSTERIOR TRIANGLE OF NECK | `anatomy/POSTERIOR TRIANGLE OF NECK.md` |
| 73% | 15 | 2 | Muscle 1 skeletal | `anatomy/Muscle 1 skeletal.md` |
| 73% | 5 | 0 | LUMBOSACRAL PLEXUS_044701 | `anatomy/LUMBOSACRAL PLEXUS_044701.md` |
| 73% | 18 | 3 | FOOT AND ITS MUSCLES | `anatomy/FOOT AND ITS MUSCLES.md` |
| 73% | 7 | 1 | Bone 1 '25  | `anatomy/Bone 1 '25 .md` |
| 74% | 27 | 3 | ASC_DESC PATHWAYS | `anatomy/ASC_DESC PATHWAYS.md` |
| 74% | 3 | 0 | URINARY BLADDER PPT LECTURE_071401 | `anatomy/URINARY BLADDER PPT LECTURE_071401.md` |
| 74% | 3 | 0 | NEURO-EMBRYOGENESIS | `anatomy/NEURO-EMBRYOGENESIS.md` |
| 75% | 47 | 2 | 1 osteology of the skull | `anatomy/1 osteology of the skull.md` |
| 75% | 4 | 1 | Cartilage '23 | `anatomy/Cartilage '23.md` |
| 75% | 6 | 0 | Blood Supply of the Brain. 2526 | `anatomy/Blood Supply of the Brain. 2526.md` |
| 75% | 6 | 1 | INTEGUMENTARY SYSTEM | `anatomy/INTEGUMENTARY SYSTEM.md` |
| 75% | 5 | 0 | Muscle 2 cardiac and smooth | `anatomy/Muscle 2 cardiac and smooth.md` |
| 77% | 6 | 0 | Endocrine System 2 | `anatomy/Endocrine System 2.md` |
| 77% | 9 | 0 | 1 Thoracic Wall '25 1 | `anatomy/1 Thoracic Wall '25 1.md` |
| 77% | 9 | 0 | 1 Thoracic Wall '25 1 (2) | `anatomy/1 Thoracic Wall '25 1 (2).md` |
| 77% | 17 | 1 | CVS '26 2_101919 | `anatomy/CVS '26 2_101919.md` |
| 77% | 22 | 2 | Plueral and Lungs New 200L | `anatomy/Plueral and Lungs New 200L.md` |
| 77% | 3 | 0 | 16 PERINEUM PPT | `anatomy/16 PERINEUM PPT.md` |
| 77% | 55 | 5 | CRANIAL NERVES '22 | `anatomy/CRANIAL NERVES '22.md` |
| 78% | 3 | 0 | Spinal Cord for 3rd year | `anatomy/Spinal Cord for 3rd year.md` |
| 78% | 9 | 0 | CVS '26 1_101721 | `anatomy/CVS '26 1_101721.md` |
| 79% | 5 | 0 | The Overview of Mediastinum - middle mediastinum heart and pericardium  | `anatomy/The Overview of Mediastinum - middle mediastinum heart and pericardium .md` |
| 79% | 20 | 0 | Hip Joint '26 | `anatomy/Hip Joint '26.md` |
| 79% | 11 | 0 | NASAL CAVITY 26 | `anatomy/NASAL CAVITY 26.md` |
| 79% | 2 | 0 | LIMBIC SYSTEM AND OLFACTORY | `anatomy/LIMBIC SYSTEM AND OLFACTORY.md` |
| 79% | 7 | 0 | INTRO. TO NERVOUS SYSTEM Real | `anatomy/INTRO. TO NERVOUS SYSTEM Real.md` |

## Worst pages (vision queue)

Open the source page, compare with the Markdown, patch the text, then rerun the manifest.

| Conf | File | Page | Words |
|---|---|---:|---:|
| 9% | `anatomy/PHALLUS ANATOMY_080956.md` | 21 | 66 |
| 9% | `anatomy/FOOT AND ITS MUSCLES.md` | 3 | 6 |
| 19% | `anatomy/TEMPORAL INFRA TEM.md` | 28 | 18 |
| 25% | `anatomy/Overview of the Histology of the CNS.md` | 29 | 31 |
| 28% | `anatomy/Female Reproductive System '24.md` | 23 | 13 |
| 28% | `anatomy/CEREBRUM1 ED.md` | 19 | 21 |
| 28% | `anatomy/VERTEBRAL COLUMN-CURRENT ;UPDATED - part1of2.md` | 22 | 64 |
| 29% | `anatomy/PROSTATE GLAND AND SEMINAL VESSICLES_081028.md` | 2 | 6 |
| 29% | `anatomy/DIGESTIVE SYSTEM II S and L intestine NEW IJEOMA.md` | 94 | 22 |
| 31% | `anatomy/1 osteology of the skull.md` | 110 | 27 |
| 31% | `anatomy/CRANIAL NERVES '22.md` | 16 | 6 |
| 31% | `anatomy/CRANIAL NERVES '22.md` | 29 | 6 |
| 31% | `anatomy/CVS '26 2_101919.md` | 13 | 20 |
| 31% | `anatomy/Muscle 1 skeletal.md` | 20 | 37 |
| 33% | `anatomy/Cervical vertebrae.md` | 4 | 71 |
| 34% | `anatomy/Male Reproductive System '24.md` | 32 | 7 |
| 34% | `anatomy/FOOT AND ITS MUSCLES.md` | 85 | 7 |
| 35% | `anatomy/Cervical vertebrae.md` | 5 | 101 |
| 38% | `anatomy/Bone 1 '25 .md` | 20 | 76 |
| 39% | `anatomy/INTEGUMENTARY SYSTEM.md` | 16 | 13 |
| 39% | `anatomy/Cervical vertebrae.md` | 3 | 57 |
| 39% | `anatomy/ASC_DESC PATHWAYS.md` | 139 | 40 |
| 40% | `anatomy/CRANIAL NERVES '22.md` | 80 | 13 |
| 40% | `anatomy/CRANIAL NERVES '22.md` | 93 | 13 |
| 40% | `anatomy/Plueral and Lungs New 200L.md` | 92 | 21 |
| 40% | `anatomy/The hand and the wrist joint .md` | 55 | 17 |
| 41% | `anatomy/VERTEBRAL COLUMN-CURRENT ;UPDATED - part1of2.md` | 13 | 30 |
| 42% | `anatomy/ASC_DESC PATHWAYS.md` | 13 | 44 |
| 42% | `anatomy/CEREBRUM1 ED.md` | 13 | 44 |
| 42% | `anatomy/DIGESTIVE SYSTEM II S and L intestine NEW IJEOMA.md` | 65 | 15 |
| 42% | `anatomy/DIGESTIVE SYSTEM II S and L intestine NEW IJEOMA.md` | 93 | 29 |
| 43% | `anatomy/INFRATEMPORAL FOSSA 2.md` | 17 | 8 |
| 43% | `anatomy/CEREBRUM1 ED.md` | 15 | 26 |
| 43% | `anatomy/Muscle 1 skeletal.md` | 44 | 41 |
| 43% | `anatomy/ANA 310 CYTOGENETICS AND CHROMOSOMAL ABBERATION.md` | 31 | 42 |
| 44% | `anatomy/1 osteology of the skull.md` | 66 | 45 |
| 44% | `anatomy/The hand and the wrist joint .md` | 36 | 12 |
| 44% | `anatomy/ANA 310 CYTOGENETICS AND CHROMOSOMAL ABBERATION.md` | 85 | 11 |
| 44% | `anatomy/CRANIAL NERVES '22.md` | 68 | 6 |
| 45% | `anatomy/The hand and the wrist joint .md` | 59 | 12 |
| 46% | `anatomy/Cartilage '23.md` | 12 | 19 |
| 46% | `anatomy/ASC_DESC PATHWAYS.md` | 14 | 35 |
| 46% | `anatomy/CEREBRUM1 ED.md` | 14 | 35 |
| 47% | `anatomy/FOOT AND ITS MUSCLES.md` | 6 | 19 |
| 47% | `anatomy/FERTILIZATION AND CLEAVAGE.md` | 24 | 9 |
| 47% | `anatomy/PHALLUS ANATOMY_080956.md` | 7 | 8 |
| 48% | `anatomy/VERTEBRAL COLUMN-CURRENT ;UPDATED - part1of2.md` | 14 | 28 |
| 48% | `anatomy/PHALLUS ANATOMY_080956.md` | 13 | 7 |
| 49% | `anatomy/Plueral and Lungs New 200L.md` | 13 | 8 |
| 49% | `anatomy/VERTEBRAL COLUMN-CURRENT ;UPDATED - part1of2.md` | 23 | 15 |
| 50% | `anatomy/ANA 221 stomach & intestine.md` | 39 | 125 |

## How to patch

Write one JSON object per line to a `.jsonl` file:
```json
{"file": "anatomy/Some lecture.md", "page": 12, "text": "corrected page text"}
```
Then run `python3 tools/patch_md.py edits.jsonl` and rebuild with `tools/build_manifest.py`, `tools/build_all_notes.py`.
