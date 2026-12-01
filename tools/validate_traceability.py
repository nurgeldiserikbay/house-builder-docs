"""Check documented requirement IDs and their scenario references; not semantic coverage."""
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
docs=ROOT/"docs"
req=(docs/"REQUIREMENTS.md").read_text(encoding="utf-8")
matrix=(docs/"TRACEABILITY.md").read_text(encoding="utf-8")
req_ids=set(re.findall(r"^(?:\|\s*)?((?:FR|NFR)-\d+)\b",req,re.M))
rows=re.findall(r"^\|\s*((?:FR|NFR)-\d+)\s*\|\s*([ML])\s*\|\s*([^|]+)\|",matrix,re.M)
assert len(rows)==len(req_ids)==47
assert {r[0] for r in rows}==req_ids
# Definitions occur at start of a line or after semicolon in compact scenario sections.
defined=set()
for path in docs.glob("*.md"):
    if path.name in {"REQUIREMENTS.md","ARCHITECTURE_AUDIT.md","ARCHITECTURE_DECISIONS.md"}: continue
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("|"): continue
        defined.update(re.findall(r"(?:^\s*(?:-\s*)?|;\s*)([A-Z]+-T\d{2})\s*[:. ]",line))
missing=[]
for rid,scope,cell in rows:
    refs=re.findall(r"\b[A-Z]+-T\d{2}\b",cell)
    assert refs, (rid,"no formal references")
    for test in refs:
        if test not in defined: missing.append((rid,test))
assert not missing, missing
print(f"{len(rows)} requirements: all referenced scenario IDs found; semantic coverage and runtime tests not established")

# Ownership and implementation gate columns are required for every requirement.
owner_rows=re.findall(r"^\|\s*((?:FR|NFR)-\d+)\s*\|\s*[ML]\s*\|[^|]+\|\s*planned\s*\|\s*([^|]+)\|\s*([^|]+)\|",matrix,re.M)
assert len(owner_rows)==47 and len({r[0] for r in owner_rows})==47
assert all(r[1].strip() and r[2].strip() for r in owner_rows)
print("47 workstream and implementation gate assignments checked")

# Keep requirement and matrix scenario sets identical, including scope.
canonical={rid:(scope,set(re.findall(r"\b[A-Z]+-T\d{2}\b",cell))) for rid,scope,cell in rows}
for rid,scope,cell in re.findall(r"^\|\s*(FR-\d+)\s*\|\s*([ML])\s*\|[^|]+\|\s*([^|]+)\|",req,re.M):
    assert canonical[rid]==(scope,set(re.findall(r"\b[A-Z]+-T\d{2}\b",cell))),rid
for rid,cell in re.findall(r"^(NFR-\d+):[^\n]*?Проверка: ([^\n]+)",req,re.M):
    assert canonical[rid]==("M",set(re.findall(r"\b[A-Z]+-T\d{2}\b",cell))),rid
assert len(re.findall(r"^NFR-\d+:[^\n]*?Проверка:",req,re.M))==7
print("Requirement and traceability scenario sets synchronized")

# Every scenario ID defined in docs must be linked to at least one requirement (no orphan tests).
all_defined=set()
for path in docs.glob("*.md"):
    all_defined.update(re.findall(r"\b([A-Z]{2,5}-T\d{2})\b",path.read_text(encoding="utf-8")))
referenced={t for _,_,cell in rows for t in re.findall(r"\b[A-Z]+-T\d{2}\b",cell)}
orphans=sorted(all_defined-referenced)
assert not orphans, ("scenario IDs not linked to any FR/NFR", orphans)
print(f"{len(all_defined)} scenario IDs: each linked to at least one requirement")
