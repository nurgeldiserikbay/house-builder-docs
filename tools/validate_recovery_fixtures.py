"""Reference selection model; does not test filesystem durability."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def select(case):
    markers=[m for m in case["markers"] if m["valid"]]
    if not markers:
        return "recovery:none"
    generations=[m["generation"] for m in markers]
    if len(generations)!=len(set(generations)):
        return "recovery:none"
    latest=max(generations)
    for m in sorted(markers,key=lambda m:m["generation"],reverse=True):
        s=case["slots"].get(m["slot"])
        if s and s["valid"] and all(s[k]==m[k] for k in ("generation","revision")):
            return ("recovery:" if m["generation"]!=latest else "")+str(m["generation"])
    return "recovery:none"
data=json.loads((ROOT/"fixtures/persistence/recovery.v1.json").read_text())
assert len(data["cases"])==9
for case in data["cases"]:
    actual=select(case)
    assert actual==case["expected"],(case["id"],actual,case["expected"])
    print(case["id"],"reference result matches")
print("9 recovery selection scenarios passed; actual crash durability NOT tested")
