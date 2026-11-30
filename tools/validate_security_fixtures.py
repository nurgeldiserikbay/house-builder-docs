"""Reference parser and logical-key checks; not production streaming validation."""
import json
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def pairs(items):
    result={}
    for key,value in items:
        if key in result:
            raise ValueError("duplicate key")
        result[key]=value
    return result
def reject_constant(value):
    raise ValueError(value)
def valid_json(raw):
    try:
        json.loads(raw,object_pairs_hook=pairs,parse_constant=reject_constant)
        return True
    except ValueError:
        return False
def valid_key(key):
    return len(key)<=256 and all(re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9_.-]*",p) for p in key.split("/"))
data=json.loads((ROOT/"fixtures/security/input.v1.json").read_text(encoding="utf-8"))
assert data["fixtureVersion"]==1
for c in data["json"]:
    assert valid_json(c["raw"])==c["expected"],c["id"]
for c in data["keys"]:
    assert valid_key(c["key"])==c["expected"],c["key"]
try:
    b"\xff".decode("utf-8",errors="strict")
except UnicodeDecodeError:
    pass
else:
    raise AssertionError("invalid UTF-8 accepted")
print("19 synthetic security scenarios passed; runtime quotas and APK security NOT tested")
