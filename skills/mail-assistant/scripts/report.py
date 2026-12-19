"""Offline renderer for the model-reviewed Gmail snapshot."""
import argparse
from datetime import datetime
import json
from pathlib import Path

from _boot import boot

boot()

KINDS = ("reply", "read", "low", "suspicious")


def epoch(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("Include a UTC offset")
    return dt.timestamp()


def normalize(data):
    if not data.get("account") or data.get("error"):
        raise ValueError("Gmail unavailable")
    end = epoch(data["end"])
    unique, messages = {}, set()
    for source in data["threads"]:
        row = source.copy()
        if row["id"] in unique:
            if source != unique[row["id"]][0]:
                raise ValueError("Merge conflicting thread snapshots first")
            continue
        ids = sorted(set(row["received"]))
        if not ids or messages.intersection(ids):
            raise ValueError("Invalid inbound message IDs")
        messages.update(ids)
        row["received"] = ids
        if not end - 86400 <= epoch(row["at"]) < end:
            raise ValueError("Message outside reporting window")
        for key in ("id", "last", "sender", "address", "subject", "summary"):
            if not isinstance(row[key], str):
                raise ValueError(key)
        if row.get("suspicious") or row["kind"] == "suspicious":
            row["kind"] = "suspicious"
            for key in ("task", "due", "actions"):
                row.pop(key, None)
        elif row.get("answered") and row["kind"] == "reply":
            row["kind"] = "read"
            row.pop("task", None)
            row.pop("actions", None)
        if row["kind"] != "reply" or row.get("no_draft"):
            row.pop("draft", None)
        row.pop("number", None)
        unique[row["id"]] = source, row

    rows = sorted((pair[1] for pair in unique.values()), key=lambda r: (
        KINDS.index(r["kind"]), r.get("rank", 1000), -epoch(r["at"]), r["id"]))
    for i, row in enumerate(rows, 1):
        if row["kind"] == "reply":
            row["number"] = i
    waiting = []
    seen = set(unique)
    for item in data.get("waiting", []):
        age = (end - epoch(item["at"])) / 86400
        if (not 3 <= age <= 14 or item["id"] in seen or item.get("suspicious")
                or item.get("answered") or not item.get("last")
                or item["last"] != item.get("sent_id")):
            continue
        seen.add(item["id"])
        entry = {k: item[k] for k in ("id", "last", "sent_id", "at", "sender", "address", "subject", "summary")}
        waiting.append(dict(entry, kind="waiting", days=int(age)))
    waiting.sort(key=lambda item: epoch(item["at"]))
    return dict(account=data["account"], end=data["end"], partial=data.get("partial", ""),
                waiting=waiting, waiting_note=data.get("waiting_note", ""),
                demo=bool(data.get("demo")), threads=rows, total=len(messages))


def render(data):
    template = Path(__file__).resolve().parents[1] / "assets" / "report.html"
    payload = json.dumps(normalize(data), sort_keys=True, ensure_ascii=False)
    return template.read_text(encoding="utf8").replace("__DATA__", payload.replace("<", r"\u003c"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(render(json.loads(args.source.read_text(encoding="utf-8-sig"))),
                           encoding="utf8", newline="\n")
