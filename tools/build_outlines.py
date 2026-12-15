#!/usr/bin/env python3
"""Parse NUC CCMAS + PAMO course-allocation PDFs into mcp-server/outlines.json.

CCMAS (CC-BY-SA): per-level course tables -> {code: title, level, units, status}
Allocation (Physiology dept): per-course content bullets -> {code: lecturers, content[]}
Re-run after replacing the source PDFs in ~/Downloads/course-outlines/.
"""
import json, re, subprocess
from pathlib import Path

DL = Path.home() / "Downloads/course-outlines"
CCMAS = DL / "Medicine and Dentistry-CCMAS 2023-FINAL.pdf"
ALLOC = DL / "course allocation 2026-2027 1st semester_261215_130458.pdf"
OUT = Path(__file__).resolve().parent.parent / "mcp-server/outlines.json"

def pdf_text(path):
    return subprocess.run(["pdftotext", "-layout", str(path), "-"],
                          capture_output=True, text=True).stdout

# ---- CCMAS course tables ----
ROW = re.compile(r"^([A-Z]{2,4})\s*(\d{3}[a-z]?)\s+(.+?)\s{2,}(\d+)\s+([A-Z])\s+(\S+)\s+(\S+)")
LEVEL = re.compile(r"^([1-6])00 Level\b")

courses = {}
cur_level = None
buf = None  # (code, first_line_match, extra_title_parts)
def flush(buf):
    if not buf:
        return
    code, m, extra = buf
    title = (m.group(3).strip() + (" " + " ".join(extra) if extra else "")).strip()
    title = re.sub(r"\s+", " ", title)
    courses[code] = {"title": title, "level": cur_level,
                     "units": int(m.group(4)), "status": m.group(5)}

for line in pdf_text(CCMAS).splitlines():
    lm = LEVEL.match(line.strip())
    if lm:
        flush(buf); buf = None
        cur_level = int(lm.group(1)) * 100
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
print(f"allocation courses parsed: {len(alloc)}")

OUT.write_text(json.dumps({"ccmas": courses, "allocation": alloc},
                          indent=1, ensure_ascii=False), encoding="utf-8")
print("wrote", OUT)
for k in ("ANA 201", "MTH 101", "BIO 101", "PHS 201", "PIO 201"):
    if k in courses: print(" ", k, courses[k])
    if k in alloc: print("  alloc", k, alloc[k]["title"], len(alloc[k]["content"]), "bullets")
