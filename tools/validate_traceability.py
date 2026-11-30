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
