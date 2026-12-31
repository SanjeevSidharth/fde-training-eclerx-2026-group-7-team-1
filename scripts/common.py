"""Small helpers shared by the Sprint 1 scripts. Standard library only."""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"
KEY = DATA / "_answer_key"

BREAK_TYPES = {
    "ssi_mismatch": "SSI mismatch",
    "missing_allocation": "Missing or wrong allocation",
    "price_quantity_mismatch": "Price or quantity mismatch",
    "unmatched_confirmation": "Unmatched confirmation",
    "insufficient_securities": "Insufficient securities",
    "corporate_action": "Corporate-action impact",
}


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_text(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def write_json(path, data):
    write_text(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")
