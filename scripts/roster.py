"""Read the Outstanding section at the front of COMAP results reports.

Input file stems are contests (YYYYA, ...). Early combined files end in AB.
Rows for two prizes to one control number are one observation.
"""
import argparse
import csv
import re
from pathlib import Path

import pymupdf


def winners(path: Path):
    year = int(path.stem[:4])
    seen = set()
    with pymupdf.open(path) as doc:
        for n in range(1, min(len(doc), 6)):
            text = " ".join(doc[n].get_text().split())
            if year <= 2006:
                pattern = r"\b(\d{1,4})\s+[^\d]{1,105}?\bOutstanding Winner ([A-C])\b"
            else:
                pattern = r"\b(\d{4,7})\s+[^\d]{0,140}?\b([A-FYZ]) Outstanding\b"
            rows = re.findall(pattern, text, flags=re.I)
            if len(rows) != len(re.findall(r"\bOutstanding\b", text, flags=re.I)):
                raise ValueError(f"Unparsed winner in {path.name} p{n + 1}")
            for team, letter in rows:
                key = (team, letter.upper())
                if key in seen:
                    continue
                seen.add(key)
                yield (f"{year}{key[1]}", team, path.stem, n + 1)
            if re.search(r"\b(Finalist|Meritorious)\b", text):
                break
    if not seen:
        raise ValueError(f"No winners found in {path.name}")


def roster(folder):
    rows = [row for path in sorted(folder.glob("*.pdf")) for row in winners(path)]
    return sorted(rows, key=lambda x: (x[0], int(x[1])))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("--out", type=Path, default=Path("data/roster.csv"))
    args = parser.parse_args()
    data = roster(args.results)
    with args.out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["problem", "team", "result_id", "pdf_page"])
        writer.writerows(data)
