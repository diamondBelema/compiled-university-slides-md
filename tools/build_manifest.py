#!/usr/bin/env python3
"""Rebuild manifest.json, MANIFEST.md and llms.txt from the Markdown corpus.

Walks the course folders (anatomy/, biochemistry/, physiology/, community-medicine/,
exam-questions/, misc/), recovers source metadata from the original file trees, attaches
OCR confidence, and detects near-duplicates with an inverted index (fast enough for 350+
documents).
"""
import os, re, json, glob, subprocess, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANAT_SRC = os.path.expanduser('~/Documents/anatomy-needom-pdfs')
PHS_SRC = os.path.expanduser('~/Documents/PHS-and-BCH')
SLIDES_SRC = os.path.expanduser('~/Documents/Slidraa/100 Level')
DL_SRC = os.path.expanduser('~/Documents/Downloads')
SCORES = os.path.join(ROOT, '.ocr-scores.jsonl')

SKIP = {'all-notes.md', 'readme.md', 'manifest.md', 'notice.md', 'handwritten.md'}
COURSES = {
    'anatomy': 'Anatomy', 'biochemistry': 'Biochemistry', 'physiology': 'Physiology',
    'community-medicine': 'Community Medicine', 'exam-questions': 'Exam Questions',
    '100-level': '100 Level', 'course-outlines': 'Course Outlines', 'misc': 'Misc',
}


def strip_ext(p): return os.path.splitext(os.path.basename(p))[0]
def clean_title(t):
    t = re.sub(r'^\.trashed-\d+-', '', t)
    t = re.sub(r'^\.\s*', '', t)
    return re.sub(r'\s+', ' ', t).strip()
def norm_key(p):
    t = clean_title(strip_ext(p)).lower()
    t = re.sub(r'\s*-?\s*part\d+of\d+$', '', t)
    return re.sub(r'[^a-z0-9]+', '', t)

def index_tree(root):
    idx = {}
    if not os.path.isdir(root):
        return idx
    for dirpath, _, files in os.walk(root):
        for f in files:
            if f.startswith('~$'):
                continue
            if os.path.splitext(f)[1].lower() in ('.pdf', '.pptx', '.pptm', '.ppt', '.docx', '.doc', '.csv', '.jpg', '.jpeg', '.png', '.html'):
                idx.setdefault(norm_key(f), os.path.join(dirpath, f))
    return idx

anat_idx = index_tree(ANAT_SRC)
phs_idx = index_tree(PHS_SRC)
slides_idx = index_tree(SLIDES_SRC)


def classify_anatomy(src):
    """area, region, level, semester from the original anatomy folder tree."""
    rel = os.path.relpath(src, ANAT_SRC)
    parts = rel.split(os.sep)[:-1]
    area = region = level = semester = None
    if parts and parts[0].startswith('1st and 2nd semester'):
        level = 200
        if len(parts) >= 2:
            sec = parts[1].lower()
            if sec.startswith('embryology'):
                area = 'Embryology'
            elif 'gross anatomy' in sec:
                area = 'Gross Anatomy'
            elif 'histology' in sec:
                area = 'Histology'
            else:
                area = parts[1]
            if 'first' in sec:
                semester = 1
            if 'second' in sec:
                semester = 2
        if len(parts) >= 3 and 'gross anatomy' in parts[1].lower():
            region = parts[2]
    elif parts and parts[0] == 'ANATOMY':
        level = 300
        if len(parts) >= 2:
            area = {'embryology': 'Embryology', 'gross': 'Gross Anatomy', 'histology': 'Histology',
                    'genetics': 'Genetics', 'neuroanatomy': 'Neuroanatomy'}.get(parts[1].lower(), parts[1])
    return area, region, level, semester

RULES = [
    ('renal/urinary', r'\b(kidney|kidneys|ureter|ureters|urinary|bladder|renal|nephron|glomerul\w*)\b'),
    ('cardiovascular', r'\b(heart|cardiac|cvs|cardiovascular|circulation|artery|arteries|vein|veins|pericardium|blood supply|vascular|ecg|electrocardiogram|blood pressure|cardiac output)\b'),
    ('respiratory', r'\b(lung|lungs|pulmonary|respiratory|respiration|trachea|larynx|mediastinum|pleura|pleural|spirometr\w*|gas exchange)\b'),
    ('digestive', r'\b(digestive|stomach|gastric|intestine|intestines|intestinal|liver|gallbladder|gall bladder|biliary|pancreas|pancreatic|spleen|peritoneum|peritoneal|oral cavity|oesophagus|esophagus|saliva\w*)\b'),
    ('reproductive', r'\b(reproductive|reproduction|uterus|uterine|ovary|ovarian|oogenesis|testis|testes|testicular|prostate|scrotum|phallus|penis|placenta|fertilization|fertilisation|spermatogenesis|menstrual)\b'),
    ('endocrine', r'\b(endocrine|thyroid|pituitary|adrenal|hypothalamus|insulin|glucagon|hormone|hormonal|hormones)\b'),
    ('neuroanatomy', r'\b(neuro|neuroscience|brain|cerebrum|cerebral|cerebellum|cerebellar|spinal cord|meninges|cranial nerve|cranial nerves|thalamus|limbic|pathway|pathways|autonomic|nervous system|cns|synapse|neuron\w*|reflex\w*)\b'),
    ('musculoskeletal', r'\b(muscle|muscles|musculoskeletal|bone|bones|osteology|joint|joints|thigh|leg|foot|feet|arm|forearm|hand|wrist|axilla|pectoral|vertebra|vertebrae|vertebral|hyoid|scalp|face|skeletal)\b'),
    ('integumentary', r'\b(integumentary|skin)\b'),
    ('special senses', r'\b(ear|eye|orbit|auditory|visual|retina|cochlea|hearing|vision)\b'),
    ('genetics', r'\b(genetics|genetic|chromosome|chromosomes|chromosomal|cytogenetics|dna|rna|mutation|mutations|inheritance|punnett)\b'),
    ('head & neck', r'\b(neck|nasal|pharynx|pharyngeal|temporal|infratemporal|oral|orbit|scalp|face|hyoid|larynx|trachea|skull|mandible|triangle of the neck)\b'),
    ('pelvis & perineum', r'\b(pelvis|pelvic|perineum|perineal|rectum|rectal|anal)\b'),
    ('thorax', r'\b(thorax|thoracic|mediastinum|lung|lungs|pleura|pleural|heart|pericardium)\b'),
    ('abdomen', r'\b(abdomen|abdominal|liver|stomach|intestine|intestines|peritoneum|peritoneal|kidney|pancreas|spleen|gallbladder)\b'),
    # biochemistry
    ('amino acids & proteins', r'\b(amino acid|amino acids|protein|proteins|protein structure|peptide|peptides|transamination|urea cycle|hemoglobin|haemoglobin|collagen|enzyme|enzymes|enzyme kinetics)\b'),
    ('carbohydrate metabolism', r'\b(carbohydrate|carbohydrates|glucose|glycolysis|gluconeogenesis|glycogenesis|glycogenolysis|glycogen|tca|krebs|hexose|sugar|sugars|pentose)\b'),
    ('lipid metabolism', r'\b(lipid|lipids|fatty acid|fatty acids|cholesterol|lipoprotein|lipoproteins|ketone|ketogenesis|triglyceride|triglycerides|fat oxidation|beta oxidation)\b'),
    ('nucleic acids', r'\ genetically|\b(nucleic acid|nucleic acids|nucleotide|nucleotides|purine|pyrimidine|replication|transcription|translation|gene expression|codon|codons)\b'),
    ('nutrition & vitamins', r'\b(nutrition|vitamin|vitamins|mineral|minerals|diet|dietary|energy balance|obesity|malnutrition)\b'),
    ('molecular biology', r'\b(molecular biology|recombinant|pcr|blotting|cloning|biochemical genetics|inborn error|inborn errors)\b'),
    # physiology
    ('blood physiology', r'\b(blood|plasma|erythrocyte|erythrocytes|hematopoiesis|haematopoiesis|hemoglobin|haemoglobin|platelet|platelets|coagulation|anemia|anaemia|leucocyte|leukocyte)\b'),
    ('cardiovascular physiology', r'\b(cardiac cycle|cardiac output|blood pressure|baroreceptor|electrocardiogram|ecg|vascular|capillary|venous return|heart rate)\b'),
    ('respiratory physiology', r'\b(respiratory|respiration|spirometry|lung volumes|gas exchange|oxygen transport|carbon dioxide|hypoxia|acid-base)\b'),
    ('renal physiology', r'\b(renal physiology|glomerular filtration|gfr|tubular|nephron|osmoregulation|acid-base balance|micturition)\b'),
    ('gastrointestinal physiology', r'\b(gastrointestinal|git|motility|secretion|absorption|digestion|bile|pancreatic juice)\b'),
    ('neurophysiology', r'\b(neurophysiology|action potential|synaptic|synapse|reflex|reflexes|sensory|motor unit|autonomic nervous|neurotransmitter)\b'),
    ('muscle physiology', r'\b(muscle physiology|skeletal muscle|smooth muscle|muscle contraction|sliding filament|neuromuscular junction)\b'),
    ('homeostasis', r'\b(homeostasis|feedback|feedback mechanisms|body fluid|body fluids|temperature regulation|physiological control)\b'),
    # community medicine
    ('epidemiology', r'\b(epidemiology|epidemiological|incidence|prevalence|outbreak|surveillance|screening|risk factor)\b'),
    ('demography', r'\b(demography|demographic|population|census|birth rate|mortality|life expectancy|fertility rate)\b'),
    ('environmental health', r'\b(environmental health|water supply|sanitation|pollution|waste|vector|occupational health)\b'),
    ('research methods', r'\b(research|biostatistics|statistics|study design|sampling|questionnaire|data collection|diagnostic)\b'),
    # exam bank
    ('past questions', r'\b(mcq|mcqs|past question|past questions|exam|examination|osce|saq)\b'),
]

RULES = [(n, p.replace('\\ genetically|', '')) for n, p in RULES]

def topics(title, area, region, course):
    rgn = region or ''
    if 'thorax and abdomen' in rgn.lower():
        rgn = ''
    hay = f'{title} {rgn}'.lower()
    tags = {n for n, p in RULES if re.search(p, hay)}
    if area == 'Embryology': tags.add('embryology')
    if area == 'Genetics': tags.add('genetics')
    if area == 'Histology' and re.search(r'\b(cell|cells|epithelial|epithelium|connective|cartilage|tissue|tissues|blood|lymphoid)\b', title.lower()):
        tags.add('histology basics')
    r = (region or '').lower()
    if 'lower limb' in r: tags |= {'lower limb', 'musculoskeletal'}
    if 'upper limb' in r: tags |= {'upper limb', 'musculoskeletal'}
    if 'pelvis' in r: tags.add('pelvis & perineum')
    if course == 'Exam Questions': tags.add('past questions')
    if course == 'Anatomy' and area:
        tags.add(area.lower())
    return sorted(tags or {'general'})


def infer_region(title):
    tl = title.lower()
    if re.search(r'\bskull\b', tl): return 'Head & Neck'
    if re.search(r'\b(vertebral|cervical|spinal column)\b', tl): return 'Vertebral Column'
    if re.search(r'\b(neck|orbit|face|scalp|larynx|nasal|temporal|oral|hyoid|pharynx|mandible)\b', tl): return 'Head & Neck'
    return None


def file_title(md):
    """Human-readable title derived from the filename."""
    stem = strip_ext(md).lstrip('.')
    stem = re.sub(r'\s*\(\d+\)\s*$', '', stem)
    stem = re.sub(r'[\s_]\d{5,}$', '', stem)
    stem = re.sub(r'[\s_]+$', '', stem).replace('_', ' ')
    return re.sub(r'\s+', ' ', stem).strip(' -')


def junk_title(t):
    """True if an H1 looks like a first-slide text dump rather than a title."""
    if not t:
        return True
    if len(t) > 75 or len(t.split()) > 9:
        return True
    if '——' in t or '——' in t:
        return True
    if any(0xE000 <= ord(c) <= 0xF8FF for c in t):
        return True
    if t[0] in '■●•▪·':
        return True
    if re.search(r'\b(Dr|Prof)\.\s+[A-Z]', t) and len(t) > 45:
        return True
    return False


def read_md(md):
    t = open(md, encoding='utf-8', errors='replace').read()
    first = t.splitlines()[0] if t else ''
    h1 = clean_title(first[2:].strip()) if first.startswith('# ') else ''
    h1 = re.sub(r'^[\uE000-\uF8FF■●•▪·\s]+', '', h1)
    ft = file_title(md)
    numeric_file = bool(re.fullmatch(r'[\d\s\-]+', ft))
    title = ft if (junk_title(h1) and ft and not numeric_file) else (h1 or ft)
    verified = 'human-verified' in t[:800]
    m = re.search(r'·\s*(\d+)\s+(?:pages?|sections?)\s+·\s*text (\d+)\s+·\s*OCR (\d+)', t)
    pages, textp, ocrp = (int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else (0, 0, 0)
    body = re.sub(r'^#.*$|^>.*$|^## (?:Page|Section) \d+.*$|^<!--.*-->$', '', t, flags=re.M)
    return title, pages, textp, ocrp, len(body.strip()), body, verified


TOPIC_NAMES = {'300-level': '300 Level', 'mb-300': 'MB past papers (300L)', 'unfiled': None}

def norm_topic_dir(topic):
    if not topic: return None
    if topic in TOPIC_NAMES:
        return TOPIC_NAMES[topic]
    t = topic.replace('-', ' ').replace('/', ' / ')
    return ' '.join(w.capitalize() if w.islower() else w for w in t.split())


scores = collections.defaultdict(list)
if os.path.exists(SCORES):
    for line in open(SCORES):
        try:
            r = json.loads(line)
            scores[os.path.splitext(r['file'])[0]].append(r)
        except Exception:
            pass

CCMAS_META = {}
CCMAS_LIST = []
try:
    _ol = json.load(open(os.path.join(ROOT, 'mcp-server/outlines.json')))
    for _code, _v in _ol.get('ccmas', {}).items():
        _k = re.sub(r'[^A-Z0-9]', '', _code.upper())
        if _v.get('level'):
            CCMAS_META[_k] = (_v.get('level'), _v.get('semester'))
            CCMAS_META[_k.rstrip('ABCDEFGHIJKLMNOPQRSTUVWXYZ')] = (_v.get('level'), _v.get('semester'))
    CCMAS_LIST = list(_ol.get('ccmas', {}).items())
except Exception:
    pass

try:
    OVERRIDES = json.load(open(os.path.join(ROOT, 'tools/course_code_overrides.json')))
except Exception:
    OVERRIDES = {}

_TAG_STOP = {"general", "human", "introduction", "practical", "work", "basic",
             "system", "systems", "clinical", "medical", "science", "sciences",
             "course", "lecture", "lectures", "slides", "notes", "anatomy",
             "physiology", "biochemistry", "medicine"}
_TAG_PREFIXES = {'Anatomy': ('ANA',), 'Biochemistry': ('BCH',),
                 'Physiology': ('PHS', 'PIO'), 'Community Medicine': ('COM',)}

def _tag_words(s):
    return {w for w in re.findall(r"[a-z]{5,}", (s or "").lower()) if w not in _TAG_STOP}

entries = []
for path in sorted(glob.glob(os.path.join(ROOT, '**', '*.md'), recursive=True)):
    rel = os.path.relpath(path, ROOT)
    if os.sep not in rel or rel.lower() in SKIP:
        continue
    course_dir = rel.split(os.sep)[0]
    course = COURSES.get(course_dir)
    if not course:
        continue
    name = os.path.basename(path)
    title, pages, textp, ocrp, chars, body, verified = read_md(path)

    src = None
    source_root = None
    if course == 'Anatomy':
        src = anat_idx.get(norm_key(name))
        if not src:
            src = phs_idx.get(norm_key(name))
        source_root = ('anatomy-needom-pdfs' if src and src.startswith(ANAT_SRC) else 'PHS-and-BCH') if src else None
    elif course == '100 Level':
        src = slides_idx.get(norm_key(name))
        source_root = 'Slidraa/100 Level' if src else None
    else:
        src = phs_idx.get(norm_key(name))
        source_root = 'PHS-and-BCH' if src else None
        if not src and 'essentials of medical physiology' in name.lower():
            src = os.path.join(DL_SRC, 'Essentials-of-Medical-Physiology.pdf')
            source_root = 'Downloads'
        if not src and 'ccmas' in name.lower():
            src = os.path.join(DL_SRC, 'course-outlines/Medicine and Dentistry-CCMAS 2023-FINAL.pdf')
            source_root = 'Downloads'
        if not src and 'course allocation' in name.lower():
            src = os.path.join(DL_SRC, 'course-outlines/course allocation 2026-2027 1st semester_261215_130458.pdf')
            source_root = 'Downloads'

    if not src and 'vishram singh textbook of anatomy' in name.lower():
        src = os.path.join(DL_SRC, 'Vishram Singh Textbook of Anatomy  Head, Neck, and Brain.pdf')
        source_root = 'Downloads'
    if not src and 'essentials of pathophysiology' in name.lower():
        src = os.path.join(DL_SRC, 'Essentials-of-Pathophysiology-8th-ed.-Carol-Porth-Dr.Murtadh.pdf')
        source_root = 'Downloads'

    if course == 'Anatomy':
        area, region, level, semester = classify_anatomy(src) if src and src.startswith(ANAT_SRC) else (None, None, None, None)
    else:
        area, region, level, semester = None, None, None, None

    if not area:
        area = course
    topic_dir = rel.split(os.sep)[1] if rel.count(os.sep) >= 2 else None
    if course != 'Anatomy' and topic_dir:
        region = norm_topic_dir(topic_dir) or region
    if course == '100 Level':
        lvl_parts = rel.split(os.sep)
        region = 'First Semester' if lvl_parts[1].startswith('1-') else 'Second Semester'
        level, semester = 100, (1 if lvl_parts[1].startswith('1-') else 2)
    if course == 'Anatomy' and not region:
        region = infer_region(title)
    if '/300-level' in rel or rel.split(os.sep)[:2] == ['anatomy'] and False:
        pass
    if ('300-level' in rel or '300 Level' in (region or '') or 'mb-300' in rel
            or '300 LVL' in (src or '')):
        level = 300
    elif '1st and 2nd semester' in (src or ''):
        level = 200
    elif src and src.startswith(PHS_SRC) and src[len(PHS_SRC) + 1:].split(os.sep)[0] in ('BIOCHEMISTRY', 'physiology'):
        level = 200
    if course != 'Anatomy' and not region and src and '300 LVL' in src:
        region = '300 Level'

    sc = scores.get(os.path.splitext(name)[0], [])
    split = re.search(r' - part(\d+)of(\d+)$', title)
    m = re.search(r'\b(?:ANA|BCH|PHS|PIO|COM|ENV|MLS)\s?-?\s?(\d{3})(?![0-9])', title + ' ' + name, re.I)
    course_code = m.group(0).replace('-', ' ').replace('  ', ' ').strip().upper() if m else None
    if course == '100 Level':
        course_code = rel.split(os.sep)[2].split(' - ')[0].replace('-', ' ').upper()
    _rel_fwd = rel.replace(os.sep, '/')
    _force_none = False
    if _rel_fwd in OVERRIDES:  # human-reviewed assignments; null = leave unassigned
        course_code = OVERRIDES[_rel_fwd]
        _force_none = course_code is None
    if course_code:
        _k = re.sub(r'[^A-Z0-9]', '', course_code.upper()).rstrip('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
        if _k in CCMAS_META:
            _lv, _sm = CCMAS_META[_k]
            if _lv:
                level = _lv
            if _sm:
                semester = _sm

    _bits = [course]
    for _b in (area, region):
        if _b and _b not in _bits:
            _bits.append(_b)
    if course == '100 Level' and course_code and course_code not in _bits:
        _bits.append(course_code)
    topic_path = ' > '.join(_bits)

    inferred = _rel_fwd in OVERRIDES and OVERRIDES[_rel_fwd] is not None
    if not course_code and not _force_none and course in _TAG_PREFIXES and CCMAS_LIST:
        _doc_words = _tag_words(' '.join(x for x in (title, topic_path, region or '', area or '') if x))
        _scored = []
        for _code, _v in CCMAS_LIST:
            if not _code.startswith(_TAG_PREFIXES[course]):
                continue
            _s = 3 * len(_doc_words & _tag_words(_v.get('title', ''))) \
                + len(_doc_words & _tag_words(' '.join(_v.get('content', [])[:15])))
            if _s:
                _scored.append((_s, _code, _v))
        _scored.sort(key=lambda x: -x[0])
        if _scored and _scored[0][0] >= 6 and (len(_scored) == 1 or _scored[0][0] - _scored[1][0] >= 2):
            course_code = _scored[0][1]
            level = _scored[0][2].get('level') or level
            if _scored[0][2].get('semester'):
                semester = _scored[0][2]['semester']
            inferred = True

    entries.append({
        'path': rel.replace(os.sep, '/'),
        'file': name,
        'title': title,
        'course': course,
        'area': area,
        'region': region,
        'level': level,
        'semester': semester,
        'course_code': course_code,
        'course_code_inferred': inferred,
        'pages': pages,
        'text_pages': textp,
        'ocr_pages': ocrp,
        'chars': chars,
        'tokens_est': round(chars / 4),
        'topics': topics(title, area if course == 'Anatomy' else None, region, course),
        'topic_path': topic_path,
        'source_file': (os.path.relpath(src, {'anatomy-needom-pdfs': ANAT_SRC, 'Slidraa/100 Level': SLIDES_SRC, 'Downloads': DL_SRC}.get(source_root, PHS_SRC)) if src
                        else ('Anatomy lecturer note.pdf' if 'surface anatomy of the neck' in name.lower()
                              else 'Biochemistry_Notes_Batch3.docx' if 'nitrogen metabolism' in name.lower()
                              else 'Kidney and ureter note.pdf' if 'kidney' in name.lower()
                              else 'DNA_RNA_by_DVC.docx' if 'dna' in name.lower()
                              else 'IMG-20261226-WA0012–WA0027 + IMG-20261228-WA0092–WA0105'
                              if 'handwritten notes' in name.lower() and 'heart development' in name.lower()
                              else 'IMG-20261226-WA0004–WA0010'
                              if 'handwritten notes' in name.lower() and 'mandible' in name.lower()
                              else 'Biochemistry_Notes_Batch3.docx + Biochemistry_Notes_Final.docx'
                              if 'handwritten notes' in name.lower() else None)),
        'source_root': source_root or (
            'vision-queue/ana-handwritten-embryology-fetal-circulation'
            if 'handwritten notes' in name.lower() and 'heart development' in name.lower()
            else 'vision-queue/ana-handwritten-mandible-mastication'
            if 'handwritten notes' in name.lower() and 'mandible' in name.lower()
            else 'anatomy-handwritten' if 'handwritten notes' in name.lower() else None),
        'split_part': f'{split.group(1)}/{split.group(2)}' if split else None,
        'ocr_confidence': None if verified else (round(sum(x['conf'] for x in sc) / len(sc), 2) if sc else None),
        'low_confidence_pages': 0 if verified else sum(1 for x in sc if x['conf'] < 0.5),
        'verified_transcription': verified,
    })

# ---------- near-duplicate detection (inverted index over content words) ----------
texts = []
for e in entries:
    t = open(os.path.join(ROOT, e['path']), encoding='utf-8', errors='replace').read().lower()
    t = re.sub(r'^#.*$|^>.*$|^## (?:page|section) \d+.*$', '', t, flags=re.M)
    texts.append(set(re.findall(r'[a-z]{4,}', t)))

postings = collections.defaultdict(list)
for i, s in enumerate(texts):
    for w in s:
        postings[w].append(i)

pair_counts = collections.Counter()
for w, docs in postings.items():
    if len(docs) > 60:
        continue
    for x in range(len(docs)):
        for y in range(x + 1, len(docs)):
            pair_counts[(docs[x], docs[y])] += 1

def title_words(e):
    t = e['title'].lower()
    t = re.sub(r'\b(copy|autosaved|updated|new|final|ppt|pptx|docx|pdf)\b', ' ', t)
    t = re.sub(r"['’]?\d{2}\b", ' ', t)
    t = re.sub(r'[^a-z ]+', ' ', t)
    return {w for w in t.split() if len(w) > 2}

tsets = [title_words(e) for e in entries]
pairs = []
for (i, j), shared in pair_counts.items():
    a, b = texts[i], texts[j]
    small = min(len(a), len(b))
    if not small or shared < 0.35 * small:
        continue
    sim = shared / len(a | b)
    if sim < 0.45:
        continue
    ta, tb = tsets[i], tsets[j]
    tsim = len(ta & tb) / len(ta | tb) if ta and tb else 0
    if sim >= 0.55 or (sim >= 0.45 and tsim >= 0.55):
        pairs.append((sim, i, j))

groups = []
for sim, i, j in sorted(pairs, reverse=True):
    hit = next((g for g in groups if i in g or j in g), None)
    if hit is None:
        groups.append({i, j})
    else:
        hit.update((i, j))
dups = []
for g in groups:
    members = sorted(g)
    canon = max(members, key=lambda k: (entries[k]['pages'], entries[k]['chars']))
    best = max(s for s, a, b in pairs if a in g and b in g)
    for k in members:
        if k != canon:
            entries[k]['near_duplicate_of'] = entries[canon]['path']
            entries[k]['similarity'] = round(best, 2)
    dups.append((entries[canon]['path'], [entries[k]['path'] for k in members if k != canon]))
dups.sort()

for e in entries:
    e.pop('chars', None)

json.dump(entries, open(os.path.join(ROOT, 'manifest.json'), 'w'), indent=1)

by_course = collections.defaultdict(list)
for e in entries:
    by_course[e['course']].append(e)

def conf_str(e):
    if e.get('verified_transcription'):
        return 'human'
    return f"{round(e['ocr_confidence'] * 100)}%" if e['ocr_confidence'] is not None else '—'

lines = ['# Manifest', '',
         f'{len(entries)} lecture documents across {len(by_course)} courses: text-only, page-aligned to the sources.', '',
         '## How an agent should use this', '',
         '1. Read this file or `manifest.json` first — do not load `ALL-NOTES.md` unless you need everything.',
         '2. Pick the smallest set of files by `course` / `area` / `topics` / `region` that answers the question.',
         '3. Fetch raw Markdown from `https://raw.githubusercontent.com/diamondBelema/compiled-university-slides-md/main/<path>`.',
         '4. Cite findings as `<title>, page N` using the `## Page N` markers (Word sources use `## Section N`).', '',
         '## Fields (manifest.json)', '',
         '| Field | Meaning |', '|---|---|',
         '| `path` | Markdown file path in the repo, e.g. `anatomy/...md` |',
         '| `file` | Filename only |',
         '| `title` | Document title (from the H1) |',
         '| `course` | Anatomy, Biochemistry, Physiology, Community Medicine, Exam Questions, Misc |',
         '| `area` | Anatomy sub-discipline (Gross, Histology, Embryology, Neuroanatomy, Genetics) |',
         '| `region` | Body region or course topic folder |',
         '| `level` | 200 or 300 level (null if unknown) |',
         '| `semester` | 1 or 2 (null if unknown) |',
         '| `course_code` | ANA/BCH/PHS/COM code when stated in the filename |',
         '| `pages` | Slide/page count (markers match this) |',
         '| `text_pages` / `ocr_pages` | Pages with native text vs OCR of images |',
         '| `tokens_est` | Rough token estimate (characters ÷ 4) |',
         '| `topics` | Systems/topics for retrieval filtering |',
         '| `ocr_confidence` | Mean Tesseract confidence of OCR pages (0–1) |',
         '| `low_confidence_pages` | OCR pages under 50% confidence |',
         '| `verified_transcription` | True when a human corrected the OCR text |',
         '| `near_duplicate_of` | Canonical path when this is a less complete copy |',
         '| `source_file` | Original file in `anatomy-needom-pdfs` or `PHS-and-BCH` |',
         '',
         '## Summary', '', '| Course | Files | Pages | ~Tokens |', '|---|---:|---:|---:|']
for c in sorted(by_course):
    es = by_course[c]
    lines.append(f'| {c} | {len(es)} | {sum(e["pages"] for e in es):,} | {sum(e["tokens_est"] for e in es):,} |')
lines.append(f'| **All** | **{len(entries)}** | **{sum(e["pages"] for e in entries):,}** | '
             f'**{sum(e["tokens_est"] for e in entries):,}** |')

for c in sorted(by_course):
    es = sorted(by_course[c], key=lambda e: (e['area'] or '', e['region'] or '', e['title'].lower()))
    lines += ['', f'## {c} ({len(es)} files)', '',
              '| Path | Area | Region / Topic | Level | Sem | Pages | ~Tokens | OCR conf | Topics |',
              '|---|---|---|---:|---:|---:|---:|---:|---|']
    for e in es:
        region = e['region'] or e['course_code'] or ''
        if e.get('split_part'):
            region = (region + ' ' if region else '') + f'(part {e["split_part"]})'
        topics_s = ', '.join(e['topics'][:5])
        dup = f" ⧉ `{e['near_duplicate_of']}`" if e.get('near_duplicate_of') else ''
        lines.append(f"| `{e['path']}` | {e['area'] if e['area'] != c else ''} | {region} | "
                     f"{e['level'] or ''} | {e['semester'] or ''} | {e['pages']} | "
                     f"{e['tokens_est']:,} | {conf_str(e)} | {topics_s}{dup} |")

if dups:
    lines += ['', '## Duplicate groups', '', 'Canonical file first (most complete by page count).', '']
    for canon, others in dups:
        lines.append(f'- **`{canon}`**')
        for o in others:
            sim = next((e.get('similarity') for e in entries if e['path'] == o), 0)
            lines.append(f'  - `{o}` ({sim:.0%} vocabulary overlap)')

low = [e for e in entries if e['ocr_confidence'] is not None and e['low_confidence_pages']]
if low:
    lines += ['', '## OCR quality', '',
              'Documents with pages under 50% OCR confidence are worth checking before quoting them. '
              'Full ranking: `ocr-report.md` (generated by `tools/ocr_report.py`).', '',
              '| Path | Mean OCR conf | Low-confidence pages |', '|---|---:|---:|']
    for e in sorted(low, key=lambda e: e['ocr_confidence'])[:25]:
        lines.append(f"| `{e['path']}` | {conf_str(e)} | {e['low_confidence_pages']} |")

open(os.path.join(ROOT, 'MANIFEST.md'), 'w').write('\n'.join(lines) + '\n')

tot = len(entries)
pages = sum(e['pages'] for e in entries)
tokens = sum(e['tokens_est'] for e in entries)
open(os.path.join(ROOT, 'llms.txt'), 'w').write(f"""# University Slides — Markdown Notes

> Text-only Markdown notes from {tot} lecture documents ({pages:,} slides/pages, about {tokens:,} tokens) covering anatomy, biochemistry, physiology and community medicine at 100-300 level, plus past exam papers.

## Start here
- MANIFEST.md: every document with course, area, region, level, pages, OCR confidence and topics.
- manifest.json: the same index as JSON (use this programmatically).

## Layout
- anatomy/            gross anatomy, histology, embryology, genetics, neuroanatomy
- biochemistry/       amino acids, carbohydrates, lipids, nucleic acids, nutrition, 300-level
- physiology/         blood, cardiovascular, respiratory, renal, GIT, neuro, endocrine
- community-medicine/ epidemiology, demography, environmental health, research methods
- exam-questions/     past papers and MCQ collections
- 100-level/          100-level courses (BIO, CHM, PHY, MTH, COS, GST, MED)

## Files
- One Markdown file per lecture; `## Page N` matches the source slides (`## Section N` for Word files).
- ALL-NOTES.md: everything in one file (large; whole-corpus use only).

## Notes
- Images are intentionally omitted; this corpus is for AI context and retrieval.
- OCR text may contain errors, especially on low-confidence pages; check `ocr_confidence`.
- Handwritten notes have been transcribed by hand and marked `human-verified` in the
  manifest; only the source scans are staged outside this repo.
- Slides are the lecturers' work. See NOTICE.md.
""")

print('entries:', len(entries))
print('by course:', {c: len(v) for c, v in sorted(by_course.items())})
print('pages:', pages, 'tokens:', tokens)
print('missing source:', sum(1 for e in entries if not e['source_file']))
print('dup groups:', [(c, len(o)) for c, o in dups])
