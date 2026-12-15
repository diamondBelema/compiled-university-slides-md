#!/usr/bin/env python3
"""Token-light MCP server over the compiled-university-slides-md corpus.

Instead of an agent cloning/downloading the whole corpus (1.37M tokens and
GitHub rate limits), this server holds one indexed copy and returns only:

* search_notes  -- ranked snippets with document + page citations
* get_page      -- the text of a single page/section
* list_documents -- manifest-style listing with filters
* corpus_stats  -- counts by course

Corpus resolution order:
1. $CORPUS_DIR (local dev inside a clone of the corpus repo)
2. parent dir of this file, if it contains manifest.json
3. download the public repo tarball from GitHub (deployed server)
"""
import io
import json
import os
import re
import sqlite3
import tarfile
import tempfile
import urllib.request
from pathlib import Path

from mcp.server.fastmcp import FastMCP
from starlette.responses import JSONResponse

try:
    import spaces
except Exception:  # `spaces` only exists on HF Spaces; identity fallback locally
    class _FakeSpaces:
        @staticmethod
        def GPU(fn):
            return fn

    spaces = _FakeSpaces()


@spaces.GPU
def _gpu_warmup():
    """HF free-tier (ZeroGPU) Spaces must declare a @spaces.GPU function
    at startup or the runtime kills the app. Called once on HF only."""
    return None


if os.environ.get("HF_SPACE_HOST") or os.environ.get("SPACE_HOST"):
    try:
        _gpu_warmup()
    except Exception as e:
        print(f"GPU warmup skipped: {e}", flush=True)

REPO_TARBALL = os.environ.get(
    "CORPUS_TARBALL_URL",
    "https://codeload.github.com/diamondBelema/"
    "compiled-university-slides-md/tar.gz/refs/heads/main",
)
HOST = os.environ.get("HOST", "0.0.0.0")
PORT = int(os.environ.get("PORT", "7860"))


def download_corpus() -> Path:
    dest = Path(tempfile.gettempdir()) / "slides-mcp-corpus"
    if (dest / "manifest.json").exists():
        return dest
    print("Downloading corpus tarball...", flush=True)
    with urllib.request.urlopen(REPO_TARBALL, timeout=120) as r:
        data = r.read()
    dest.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        for member in tf.getmembers():
            parts = member.name.split("/", 1)
            if len(parts) < 2 or not parts[1]:
                continue
            member.name = parts[1]
            tf.extract(member, dest, filter="data")
    return dest


def find_corpus() -> Path:
    env = os.environ.get("CORPUS_DIR")
    if env and (Path(env) / "manifest.json").exists():
        return Path(env)
    parent = Path(__file__).resolve().parent.parent
    if (parent / "manifest.json").exists():
        return parent
    return download_corpus()


CORPUS = find_corpus()
DOCS = json.loads((CORPUS / "manifest.json").read_text(encoding="utf-8"))

PAGE_RE = re.compile(r"^## (Page|Section) (\d+)\s*$", re.M)

db = sqlite3.connect(":memory:")
db.execute(
    "CREATE VIRTUAL TABLE pages USING fts5("
    "title, course, path, text, kind UNINDEXED, number UNINDEXED, "
    "tokenize='porter unicode61')"
)

PAGE_TEXT = {}  # (path, kind, number) -> (title, text)
INDEXED = 0
for entry in DOCS:
    md_path = CORPUS / entry["path"]
    if not md_path.exists():
        print(f"missing file, skipping: {entry['path']}", flush=True)
        continue
    raw = md_path.read_text(encoding="utf-8", errors="replace")
    matches = list(PAGE_RE.finditer(raw))
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(raw)
        text = raw[m.end():end].strip()
        kind, number = m.group(1), int(m.group(2))
        db.execute(
            "INSERT INTO pages VALUES (?, ?, ?, ?, ?, ?)",
            (entry["title"], entry["course"], entry["path"], text, kind, number),
        )
        PAGE_TEXT[(entry["path"], kind, number)] = (entry["title"], text)
        INDEXED += 1
db.commit()
print(f"Indexed {INDEXED} pages from {len(DOCS)} documents", flush=True)

ENTRY = {e["path"]: e for e in DOCS}

OUTLINES = {}
try:
    OUTLINES = json.loads(Path(__file__).with_name("outlines.json").read_text(encoding="utf-8"))
except Exception:
    pass


def _ncode(s):
    return re.sub(r"[^A-Z0-9]", "", (s or "").upper()).rstrip("ABCDEFGHIJKLMNOPQRSTUVWXYZ")


CC_BY = {}
for _k, _v in OUTLINES.get("ccmas", {}).items():  # pass 1: exact base codes (ANA 201 over ANA 201a)
    if re.sub(r"[^A-Z0-9]", "", _k.upper()) == _ncode(_k):
        CC_BY.setdefault(_ncode(_k), (_k, _v))
for _k, _v in OUTLINES.get("ccmas", {}).items():  # pass 2: suffixed variants
    CC_BY.setdefault(_ncode(_k), (_k, _v))
AL_BY = {}
for _k, _v in OUTLINES.get("allocation", {}).items():
    AL_BY.setdefault(_ncode(_k), (_k, _v))

mcp = FastMCP(
    "compiled-university-slides-md",
    instructions=(
        "Search lecture notes (anatomy, biochemistry, physiology, community "
        "medicine, 100-level basic sciences, past exam papers). Use search_notes to find relevant "
        "passages, then get_page for the full text of a specific page. "
        "Cite findings as '<title>, page N'."
    ),
    host=HOST,
    port=PORT,
    stateless_http=True,
    json_response=True,
)


@mcp.custom_route("/", methods=["GET"])
async def health(request):
    return JSONResponse(
        {"status": "ok", "documents": len(DOCS), "pages_indexed": INDEXED}
    )


@mcp.tool()
def search_notes(query: str, course: str | None = None, limit: int = 8) -> list[dict]:
    """Search the notes by keywords. Returns ranked snippets (not full pages)."""
    tokens = re.findall(r"[a-z0-9]+", query.lower())
    if not tokens:
        return []
    match = " OR ".join(f'"{t}"' for t in tokens)
    limit = max(1, min(limit, 20))
    course_l = course.lower() if course else None
    rows = db.execute(
        "SELECT title, course, path, kind, number, "
        "snippet(pages, 3, '**', '**', '...', 24) AS snip, "
        "bm25(pages, 5.0, 2.0, 2.0, 1.0, 0.0, 0.0) AS rank "
        "FROM pages WHERE pages MATCH ? ORDER BY rank LIMIT ?",
        (match, 60 if course_l else limit),
    ).fetchall()
    out = []
    for title, crs, path, kind, number, snip, _rank in rows:
        if course_l and crs.lower() != course_l:
            continue
        e = ENTRY.get(path, {})
        out.append(
            {
                "title": title,
                "path": path,
                "course": crs,
                "topic_path": e.get("topic_path", crs),
                "region": e.get("region"),
                "area": e.get("area"),
                "course_code": e.get("course_code"),
                "level": e.get("level"),
                "topics": e.get("topics", []),
                "page": f"{kind} {number}",
                "snippet": snip,
            }
        )
        if len(out) >= limit:
            break
    return out


@mcp.tool()
def get_page(path: str, page: int, kind: str = "Page") -> str:
    """Return the full text of one page (kind='Page') or section (kind='Section')."""
    hit = PAGE_TEXT.get((path, kind, int(page)))
    if hit is None:
        return f"No {kind} {page} found in {path}. Check the path/page via search_notes or list_documents."
    title, text = hit
    if not text:
        return f"# {title}\n\n{kind} {page}: (no extractable text on this page — figure/diagram slide)"
    e = ENTRY.get(path, {})
    crumb = e.get("topic_path") or e.get("course", "")
    return f"# {title}\n\n{crumb} > {kind} {page} · {path}\n\n" + text[:8000]


@mcp.tool()
def list_documents(
    course: str | None = None, topic: str | None = None, limit: int = 30
) -> list[dict]:
    """List documents, optionally filtered by course or topic."""
    limit = max(1, min(limit, 100))
    out = []
    for e in DOCS:
        if course and e["course"].lower() != course.lower():
            continue
        if topic and not any(topic.lower() in t.lower() for t in e.get("topics", [])):
            continue
        out.append(
            {
                "title": e["title"],
                "path": e["path"],
                "course": e["course"],
                "topic_path": e.get("topic_path", e["course"]),
                "level": e.get("level"),
                "course_code": e.get("course_code"),
                "pages": e["pages"],
                "topics": e.get("topics", []),
            }
        )
        if len(out) >= limit:
            break
    return out


@mcp.tool()
def browse_topics(
    course: str | None = None, contains: str | None = None, limit: int = 100
) -> list[dict]:
    """Browse the course > topic hierarchy (e.g. 'Physiology > Renal Physiology')
    with document/page counts per topic. Filter with course= or contains=."""
    limit = max(1, min(limit, 300))
    agg = {}
    for e in DOCS:
        if course and e["course"].lower() != course.lower():
            continue
        tp = e.get("topic_path") or e["course"]
        if contains and contains.lower() not in tp.lower():
            continue
        a = agg.setdefault(
            tp, {"topic_path": tp, "course": e["course"], "documents": 0, "pages": 0}
        )
        a["documents"] += 1
        a["pages"] += e.get("pages", 0)
    return [agg[k] for k in sorted(agg)][:limit]


@mcp.tool()
def search_courses(query: str, limit: int = 10) -> list[dict]:
    """Discover official courses by words, code, level or semester, e.g.
    'anatomy 200 level first semester'. Returns CCMAS/allocation matches
    with corpus coverage counts."""
    q = query.lower()
    words = [w for w in re.findall(r"[a-z]{3,}", q)
             if w not in ("level", "first", "second", "semester", "course", "courses", "the", "and")]
    lm = re.search(r"\b([1-6])00\b", q)
    level_hint = int(lm.group(1)) * 100 if lm else None
    sem_hint = 1 if "first" in q else 2 if "second" in q else None
    prefix = next((p for p in ("ANA", "BCH", "PHS", "PIO", "COM", "MTH", "BIO",
                               "CHM", "PHY", "GST", "MED", "MLS", "ENV", "ENT")
                   if p.lower() in q or p in _ncode(query)), "")
    merged = {}
    for code, v in OUTLINES.get("ccmas", {}).items():
        b = _ncode(code)
        exact = re.sub(r"[^A-Z0-9]", "", code.upper()) == b
        if b not in merged:
            merged[b] = {**v, "code": code, "source": "CCMAS", "variants": [code]}
        else:
            merged[b]["variants"].append(code)
            if exact and re.sub(r"[^A-Z0-9]", "", merged[b]["code"].upper()) != b:
                keep = merged[b]["variants"]
                merged[b] = {**v, "code": code, "source": "CCMAS", "variants": keep}
    for code, v in OUTLINES.get("allocation", {}).items():
        b = _ncode(code)
        if b in merged:
            merged[b]["content"] = v.get("content", [])
        else:
            merged[b] = {"title": v["title"], "level": None, "semester": None,
                         "units": None, "code": code, "source": "allocation",
                         "content": v.get("content", [])}
    # corpus-derived PAMO codes (e.g. ANA 221) not in CCMAS/allocation
    for e in DOCS:
        b = _ncode(e.get("course_code") or "")
        if b and b not in merged:
            merged[b] = {"title": e["title"], "level": e.get("level"),
                         "semester": e.get("semester"), "units": None,
                         "code": e.get("course_code"), "source": "corpus (PAMO)",
                         "content": []}
    scored = []
    for b, v in merged.items():
        score = 0
        title_l = v["title"].lower()
        content_l = " ".join(v.get("content", [])[:8]).lower()
        for w in words:
            if w in title_l:
                score += 3
            elif w in content_l:
                score += 1
        if prefix and b.startswith(prefix):
            score += 4
        if level_hint and v.get("level") == level_hint:
            score += 3
        if sem_hint:
            score += 4 if v.get("semester") == sem_hint else (-3 if v.get("semester") is not None else 0)
        docs = [e for e in DOCS if _ncode(e.get("course_code") or "") == b]
        if docs:
            score += 3
        if _ncode(query) == b:
            score += 6
        if score <= 0:
            continue
        scored.append((score, {
            "course_code": v["code"], "title": v["title"],
            "level": v.get("level"), "semester": v.get("semester"),
            "units": v.get("units"), "source": v["source"],
            "variants": v.get("variants", [v["code"]]),
            "corpus_documents": len(docs),
            "corpus_pages": sum(e["pages"] for e in docs)}))
    scored.sort(key=lambda x: -x[0])
    return [r for _, r in scored[:max(1, min(limit, 30))]]


@mcp.tool()
def get_course_outline(course_code: str) -> dict:
    """Official CCMAS/allocation outline for a course code, plus corpus
    coverage (documents/pages found, textbook sections for physiology)
    and syllabus bullets with no corpus hits (gaps)."""
    base = _ncode(course_code)
    cc = CC_BY.get(base)
    if cc is None and base.startswith("PIO"):  # allocation PIO = CCMAS PHS
        cc = CC_BY.get("PHS" + base[3:])
    al = AL_BY.get(base)
    docs = [e for e in DOCS if _ncode(e.get("course_code") or "") == base]
    is_phys = base.startswith(("PIO", "PHS", "PHY")) or bool(
        cc and "PHYSIOLOGY" in cc[1]["title"].upper())
    textbook = ([e for e in DOCS if "Essentials of Medical Physiology" in e["file"]]
                if is_phys else [])
    gaps = []
    content_lines = (al[1].get("content", []) if al else
                     (cc[1].get("content", [])[:12] if cc else []))
    if content_lines:
        for bullet in content_lines:
            words = [w for w in re.findall(r"[a-z]{5,}", bullet.lower())][:5]
            if not words:
                continue
            q = " OR ".join(f'"{w}"' for w in words)
            try:
                hits = db.execute(
                    "SELECT COUNT(*) FROM pages WHERE pages MATCH ?", (q,)).fetchone()[0]
            except Exception:
                hits = -1
            if hits == 0:
                gaps.append(bullet)
    related = []
    keyword_coverage = []
    if cc:
        _stop = {"general", "human", "introduction", "practical", "work",
                 "basic", "system", "systems", "clinical", "medical",
                 "science", "sciences", "course", "studies", "study"}
        _seed = []
        for w in re.findall(r"[a-z]{5,}", cc[1]["title"].lower()):
            if w not in _stop and w not in _seed:
                _seed.append(w)
        if not _seed:
            for w in re.findall(r"[a-z]{5,}", " ".join(cc[1].get("content", [])[:5]).lower()):
                if w not in _stop and w not in _seed:
                    _seed.append(w)
        words = _seed[:6]
        if words:
            q = " OR ".join(f'"{w}"' for w in words)
            try:
                rows = db.execute(
                    "SELECT path FROM pages WHERE pages MATCH ? "
                    "ORDER BY rank LIMIT 40", (q,)).fetchall()
                seen_paths = []
                doc_paths = {e["path"] for e in docs}
                for (pth,) in rows:
                    if pth in ENTRY and pth not in seen_paths and pth not in doc_paths \
                            and not pth.startswith("course-outlines/") \
                            and not (ENTRY[pth].get("course_code")
                                     and _ncode(ENTRY[pth]["course_code"]) != base):
                        seen_paths.append(pth)
                    if len(seen_paths) >= 8:
                        break
                related = [{"title": ENTRY[p]["title"], "path": p,
                            "pages": ENTRY[p]["pages"],
                            "topic_path": ENTRY[p].get("topic_path")}
                           for p in seen_paths]
                keyword_coverage = related
            except Exception:
                related = []
    closest = []
    if cc is None:
        _pm = re.match(r"[A-Z]+", base)
        prefix = _pm.group(0) if _pm else ""
        seed = set(re.findall(r"[a-z]{4,}", (course_code + " " +
                     " ".join(e["title"] for e in docs)).lower()))
        scored = []
        for code2, v2 in OUTLINES.get("ccmas", {}).items():
            if prefix and not _ncode(code2).startswith(prefix):
                continue
            text = (v2["title"] + " " + " ".join(v2.get("content", []))).lower()
            score = sum(1 for w in seed if w in text)
            if score:
                scored.append((score, code2, v2))
        scored.sort(key=lambda x: -x[0])
        closest = [{"course_code": c, "title": v["title"], "level": v["level"],
                    "semester": v.get("semester"), "overlap": s}
                   for s, c, v in scored[:3]]
    return {
        "course_code": cc[0] if cc else course_code.upper(),
        "related_documents": related,
        "ccmas": ({"title": cc[1]["title"], "level": cc[1]["level"],
                   "semester": cc[1].get("semester"),
                   "units": cc[1]["units"], "status": cc[1]["status"]} if cc else None),
        "closest_ccmas": closest,
        "allocation": ({"title": al[1]["title"], "content": al[1]["content"]} if al else None),
        "corpus_documents": [
            {"title": e["title"], "path": e["path"], "pages": e["pages"],
             "topic_path": e.get("topic_path")} for e in docs],
        "coverage_documents": (
            [{"title": e["title"], "path": e["path"], "pages": e["pages"],
              "topic_path": e.get("topic_path"), "match_type": "course_code"}
             for e in docs]
            + [{**d, "match_type": "keyword"} for d in keyword_coverage]),
        "corpus_pages": sum(e["pages"] for e in docs),
        "textbook_sections": [
            {"title": e["title"], "path": e["path"], "pages": e["pages"]} for e in textbook],
        "gaps": gaps,
        "has_coverage": bool(docs or textbook or keyword_coverage),
    }


@mcp.tool()
def corpus_stats() -> dict:
    """Corpus size and document counts per course."""
    by_course = {}
    for e in DOCS:
        by_course[e["course"]] = by_course.get(e["course"], 0) + 1
    return {
        "documents": len(DOCS),
        "pages_indexed": INDEXED,
        "by_course": by_course,
        "human_verified_documents": sum(
            1 for e in DOCS if e.get("verified_transcription")
        ),
    }


if __name__ == "__main__" or os.environ.get("HF_SPACE_HOST") or os.environ.get("SPACE_HOST"):
    # HF Gradio Spaces may import the app file instead of executing it as
    # __main__; the HF_SPACE_HOST/SPACE_HOST env vars are always set there.
    mcp.run(transport="streamable-http")
