"""Validate schema documents and fixtures locally; no network reference resolution."""
import base64
import hashlib
import json
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
def no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result

def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=no_duplicates, parse_constant=lambda s: (_ for _ in ()).throw(ValueError(s)))

schemas = {}
for path in sorted((ROOT / "schemas").glob("*.schema.json")):
    schema = load(path)
    Draft202012Validator.check_schema(schema)
    assert schema["$id"] not in schemas, schema["$id"]
    schemas[schema["$id"]] = schema
assert len(schemas) >= 20
registry = Registry().with_resources((key, Resource.from_contents(value)) for key, value in schemas.items())
mapping = {"world": "world-state", "command": "command-envelope", "pack": "pack-manifest", "save": "save-envelope", "construction": "construction-command", "gameplay": "gameplay-command", "quote": "economy-quote", "ledger": "ledger-entry", "quest": "quest-state", "changeset": "change-set", "history": "history-entry", "batch": "batch-command", "inventory": "inventory-entry", "wallet": "wallet", "taxonomy": "taxonomy", "marker": "commit-marker"}
count = 0
for path in sorted((ROOT / "fixtures/schema").glob("*.json")):
    name = mapping[path.name.split("-")[0].split(".")[0]]
    validator = Draft202012Validator(schemas[f"urn:house-builder:{name}:1"], registry=registry, format_checker=FormatChecker())
    data = load(path)
    errors = list(validator.iter_errors(data))
    expected_invalid = path.name.endswith(".invalid.json")
    assert bool(errors) == expected_invalid, (path.name, [e.message for e in errors])
    if name == "save" and not expected_invalid:
        raw = base64.b64decode(data["payload"], validate=True)
        assert len(raw) == int(data["payloadLength"])
        assert hashlib.sha256(raw).hexdigest() == data["checksum"]
        world = json.loads(raw.decode("utf-8"), object_pairs_hook=no_duplicates)
        Draft202012Validator(schemas["urn:house-builder:world-state:1"], registry=registry).validate(world)
        assert all(data[k] == world[k] for k in ("worldId", "revision", "modeId"))
    if path.name.endswith(".domain-invalid.json"):
        # This fixture passes the schema, but must fail the future domain validator.
        print(f"{path.name}: schema passes; domain validation NOT implemented")
    else:
        print(f"{path.name}: expected schema result")
    count += 1
assert count >= 46
print(f"{len(schemas)} schemas, {count} fixtures checked")

# Verify topology fixture structure and independently recompute simple polygon areas.
geometry = load(ROOT / "fixtures/geometry/topology.v1.json")
assert geometry["fixtureVersion"] == 1 and geometry["coordinateUnit"] == "mm"
assert len(geometry["cases"]) == 8
ids = set()
for case in geometry["cases"]:
    assert case["id"] not in ids
    ids.add(case["id"])
    vertices = case["vertices"]
    assert all(len(p) == 2 and all(type(v) is int for v in p) for p in vertices)
    assert all(0 <= a < len(vertices) and 0 <= b < len(vertices) and a != b for a,b in case["segments"])
    if "centerlineAreaMm2" in case["expected"]:
        twice = abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(vertices,vertices[1:]+vertices[:1])))
        assert twice == 2*int(case["expected"]["centerlineAreaMm2"])
print("8 geometry fixture structures checked; topology algorithm NOT executed")

# Generated save integrity vectors, independently checked against the envelope and payload.
from save_integrity_fixtures import vectors
from jsonschema.exceptions import ValidationError
save_validator = Draft202012Validator(schemas["urn:house-builder:save-envelope:1"], registry=registry, format_checker=FormatChecker())
world_validator = Draft202012Validator(schemas["urn:house-builder:world-state:1"], registry=registry)
for label, envelope, schema_ok, integrity_ok in vectors(load(ROOT / "fixtures/schema/world-empty.valid.json")):
    assert save_validator.is_valid(envelope) == schema_ok, label
    ok = False
    if schema_ok:
        try:
            raw = base64.b64decode(envelope["payload"], validate=True)
            decoded = json.loads(raw.decode("utf-8"), object_pairs_hook=no_duplicates)
            world_validator.validate(decoded)
            ok = (len(raw) == int(envelope["payloadLength"])
                  and hashlib.sha256(raw).hexdigest() == envelope["checksum"]
                  and all(envelope[k] == decoded[k] for k in ("worldId", "revision", "modeId")))
        except (ValueError, ValidationError):
            ok = False
    assert ok == integrity_ok, label
    print(f"save integrity vector: {label}: expected result")

# Known independent SHA-256 standard vector, not derived from the fixture generator.
assert hashlib.sha256(b"abc").hexdigest()=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
