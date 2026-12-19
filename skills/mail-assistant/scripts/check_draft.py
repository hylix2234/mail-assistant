"""Offline preflight for one freshly verified Gmail thread. Never calls Gmail."""
import json
import sys
from pathlib import Path
from report import normalize


def check(snapshot, live):
    data = normalize(snapshot)
    if data["demo"] or not data["account"] or data["account"] != live.get("account"):
        return "blocked: demo or account mismatch"
    row = next((r for r in data["threads"] if r.get("number") == live.get("number")), None)
    if not row or not row.get("draft") or row["kind"] != "reply":
        return "blocked: no eligible draft"
    if live.get("complete") is not True or live.get("drafts") != []:
        return "blocked: existing draft or incomplete checks"
    if any(not row[k] or row[k] != live.get(k) for k in ("id", "last", "address")):
        return "blocked: thread or recipient changed"
    return "ready for approved draft only"


if __name__ == "__main__":
    result = check(*(json.loads(Path(path).read_text(encoding="utf-8-sig")) for path in sys.argv[1:]))
    print(result)
    sys.exit(0 if result.startswith("ready") else 1)
