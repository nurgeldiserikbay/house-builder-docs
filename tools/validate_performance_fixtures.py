"""Metric arithmetic reference checks; no device benchmark is performed."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def p95(samples):
    assert samples and all(type(x) in (int,float) and x>=0 for x in samples)
    return sorted(samples)[(95*len(samples)+99)//100-1]
data=json.loads((ROOT/"fixtures/performance/metrics.v1.json").read_text(encoding="utf-8"))
assert data["fixtureVersion"]==1
for c in data["cases"]:
    actual=p95(c["samples"])
    assert actual==c["p95"] and (actual<=c["budget"])==c["expected"],c["id"]
for c in data["runs"]:
    assert len(c["p95"])==3
    assert all(x<=c["budget"] for x in c["p95"])==c["expected"],c["id"]
print("7 synthetic metric scenarios passed; real Android performance NOT measured")
