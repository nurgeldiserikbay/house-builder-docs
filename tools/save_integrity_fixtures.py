"""Deterministic save envelope vectors; generated in memory, no fixture files overwritten."""
import base64
import hashlib
import json

def vectors(world):
    raw = json.dumps(world, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    good = {
        "magic": "HB-SAVE", "formatVersion": 1, "worldId": world["worldId"],
        "revision": world["revision"], "modeId": world["modeId"],
        "createdAt": "2026-11-30T00:00:00Z", "updatedAt": "2026-11-30T00:00:00Z",
        "appVersion": "0.1.0", "payloadLength": str(len(raw)),
        "checksum": hashlib.sha256(raw).hexdigest(), "payloadEncoding": "base64-utf8-json",
        "payload": base64.b64encode(raw).decode("ascii"),
    }
    return [
        ("valid", good, True, True),
        ("missing checksum", {k:v for k,v in good.items() if k != "checksum"}, False, False),
        ("wrong checksum", dict(good, checksum="0"*64), True, False),
        ("wrong revision", dict(good, revision=str(int(good["revision"])+1)), True, False),
        ("wrong length", dict(good, payloadLength=str(len(raw)+1)), True, False),
        ("invalid base64", dict(good, payload="!!!!"), True, False),
    ]
