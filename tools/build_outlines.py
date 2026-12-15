#!/usr/bin/env python3
"""Parse NUC CCMAS + PAMO course-allocation PDFs into mcp-server/outlines.json.

CCMAS (CC-BY-SA): per-level course tables -> {code: title, level, semester,
units, status} (first occurrence wins, so MBBS tables beat later allied
programmes), plus detailed per-course content outlines.
Allocation (Physiology dept): per-course content bullets -> {code: title, content[]}
Re-run after replacing the source PDFs in ~/Downloads/course-outlines/.
"""
import json, re, subprocess
from pathlib import Path

DL = Path.home() / "Downloads/course-outlines"
CCMAS = DL / "Medicine and Dentistry-CCMAS 2023-FINAL.pdf"
ALLOC = DL / "course allocation 2026-2027 1st semester_261215_130458.pdf"
ALLOC_EXTRA = sorted(p for p in DL.glob("*.pdf") if p != CCMAS and p != ALLOC)
OUT = Path(__file__).resolve().parent.parent / "mcp-server/outlines.json"

def pdf_text(path):
    return subprocess.run(["pdftotext", "-layout", str(path), "-"],
                          capture_output=True, text=True).stdout

# ---- CCMAS course tables ----
ROW = re.compile(r"^([A-Z]{2,4})\s*(\d{3}[a-z]?)\s+(.+?)\s{2,}(\d+)\s+([A-Z])\s+(\S+)\s+(\S+)")
LEVEL = re.compile(r"^([1-6])00 Level(?:\s+(First|Second)\s+Semester)?")

courses = {}
cur_level = cur_sem = None
buf = None

def flush(buf):
    if not buf:
        return
    code, m, extra = buf
    if code in courses:  # first occurrence (MBBS tables) wins
        return
    title = (m.group(3).strip() + (" " + " ".join(extra) if extra else "")).strip()
    courses[code] = {"title": re.sub(r"\s+", " ", title), "level": cur_level,
                     "semester": cur_sem, "units": int(m.group(4)),
                     "status": m.group(5)}

for line in pdf_text(CCMAS).splitlines():
    lm = LEVEL.match(line.strip())
    if lm:
        flush(buf); buf = None
        cur_level = int(lm.group(1)) * 100
        cur_sem = {"First": 1, "Second": 2}.get(lm.group(2))
        continue
    m = ROW.match(line.lstrip())
    if m:
        flush(buf)
        buf = (f"{m.group(1)} {m.group(2)}", m, [])
        continue
    if buf and line.strip() and not re.match(r"^\d+$", line.strip()) \
            and not line.strip().startswith(("Total", "Grand total")):
        buf[2].append(line.strip())
flush(buf)
print(f"CCMAS courses parsed: {len(courses)}")

# ---- CCMAS detailed content outlines: "ANA 201a: Title (4 Units ..." ----
DETAIL = re.compile(r"^([A-Z]{2,4})\s*(\d{3}[a-z]?):\s*(.+)$")
cur = None
for line in pdf_text(CCMAS).splitlines():
    dm = DETAIL.match(line.strip())
    if dm:
        cur = f"{dm.group(1)} {dm.group(2)}"
        if cur in courses and "content" not in courses[cur]:
            courses[cur]["content"] = []
        else:
            cur = cur if cur in courses else None
        continue
    if cur and line.strip() and len(courses[cur].get("content", [])) < 40:
        if not re.match(r"^\d+$", line.strip()):
            courses[cur]["content"].append(line.strip())
n_content = sum(1 for v in courses.values() if v.get("content"))
print(f"CCMAS detailed content outlines: {n_content}")

# ---- Allocation (Physiology) content bullets ----
alloc = {}
cur = None
for line in pdf_text(ALLOC).splitlines():
    cm = re.match(r"^\s*\d+\s+([A-Z]{3})\s*(\d{3})\s+(.+)$", line)
    if cm:
        cur = f"{cm.group(1)} {cm.group(2)}"
        alloc[cur] = {"title": re.split(r"\s{2,}\d+\s", cm.group(3))[0].strip(), "content": []}
        continue
    if cur and "•" in line:
        txt = line.split("•", 1)[1].strip()
        if txt:
            alloc[cur]["content"].append(txt)
for extra in ALLOC_EXTRA:
    cur = None
    for line in pdf_text(extra).splitlines():
        cm = re.match(r"^\s*\d+\s+([A-Z]{3})\s*(\d{3})\s+(.+)$", line)
        if cm:
            cur = f"{cm.group(1)} {cm.group(2)}"
            if cur not in alloc:
                alloc[cur] = {"title": re.split(r"\s{2,}\d+\s", cm.group(3))[0].strip(), "content": []}
            continue
        if cur and "•" in line:
            txt = line.split("•", 1)[1].strip()
            if txt:
                alloc[cur]["content"].append(txt)
    print(f"allocation extra {extra.name}: total now {len(alloc)}")
print(f"allocation courses parsed: {len(alloc)}")

OUT.write_text(json.dumps({"ccmas": courses, "allocation": alloc},
                          indent=1, ensure_ascii=False), encoding="utf-8")
print("wrote", OUT)
for k in ("ANA 201a", "ANA 202a", "ANA 203", "MTH 101", "PIO 201"):
    if k in courses: print(" ", k, courses[k]["level"], "sem", courses[k].get("semester"), courses[k]["title"][:50], "| content lines:", len(courses[k].get("content", [])))
    if k in alloc: print("  alloc", k, alloc[k]["title"], len(alloc[k]["content"]), "bullets")
