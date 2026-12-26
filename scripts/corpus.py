"""Shared paths, table I/O and text selection. Standard library only."""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CACHE = ROOT / ".cache"
OUTPUT = ROOT / "results"


def table(path: Path):
    with path.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file, delimiter="\t" if path.suffix == ".tsv" else ","))


def group(name: str):
    return [row for path in sorted((DATA / name).glob("*.tsv")) for row in table(path)]


def unique(rows, field="id"):
    out = {}
    for row in rows:
        key = row[field]
        if key in out:
            raise ValueError(f"Duplicate {field} {key}")
        out[key] = row
    return out


def save(path: Path, rows, fields=None):
    rows = list(rows)
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields or list(rows[0]),
                                delimiter="\t" if path.suffix == ".tsv" else ",",
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def garbled(text: str) -> bool:
    return len(re.findall(r"[\x00-\x08\x0e-\x1f]", text)) > max(20, len(text) * .03)


def pages(paper, cache=CACHE, require_ocr=True):
    """Select a whole text layer per page. Preserve both originals in local caches."""
    digest = paper["sha256"]
    path = cache / "pages" / (digest + ".json")
    record = json.loads(path.read_bytes())
    alt = cache / "ocr" / path.name
    if record["sha256"] != digest or len(record["pages"]) != int(paper["pages"]):
        raise ValueError("Mismatched page cache for " + paper["id"])
    if require_ocr and not alt.is_file():
        raise FileNotFoundError(f"Missing OCR cache for {paper['id']}. Run ocr.py first.")
    ocr = json.loads(alt.read_bytes()) if alt.exists() else {}
    for row in record["pages"]:
        other = ocr.get(str(row["page"]))
        row["ocr"] = int(other is not None and
                         (len(other) > len(row["text"]) or garbled(row["text"])))
        if row["ocr"]:
            row["text"] = other
    return record["pages"]
