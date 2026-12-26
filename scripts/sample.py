"""Freeze two views per copy. Render locally with Poppler if requested."""
from __future__ import annotations

import argparse
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from corpus import CACHE, DATA, pages, save, table

CAPTION = re.compile(r"^(?:fig(?:ure)?|table|chart|graph|exhibit|plot|diagram|map)"
                     r"\s*\.?\s*(?:\d+|[IVX]+\b)", re.I | re.M)
MENTION = re.compile(r"\b(?:fig(?:ure)?|table|chart|graph|exhibit|plot|diagram|map)"
                     r"\s*\.?\s*(?:\d+|[IVX]+\b)", re.I)


def selection(row, ps):
    n = min(len(ps), 25) if row["problem"][:4] >= "2021" else len(ps)
    # Use integer arithmetic for exact ties, with earlier page first.
    candidates = sorted((p for p in ps if 4 <= p["page"] < n),
                        key=lambda p: (abs(5*p["page"] - 3*n), p["page"]))
    for key, pattern in (("line", CAPTION), ("mention", MENTION), ("position", None)):
        for p in candidates:
            if pattern is None or pattern.search(p["text"]):
                return dict(id=row["id"], span=n, page=p["page"], rule=key,
                            front_ocr=ps[0]["ocr"], sample_ocr=p["ocr"])
    raise ValueError(row["id"] + " needs at least five pages")


def render(path: Path, key: str, number: int, size: int, dest: Path):
    dest.mkdir(exist_ok=True, parents=True)
    prefix = dest / f"{key}_{number}_{size}"
    if not prefix.with_suffix(".png").exists():
        subprocess.run(["pdftoppm", "-f", str(number), "-l", str(number),
                        "-scale-to", str(size), "-singlefile", "-png",
                        str(path), str(prefix)], check=True)


def render_pair(row, path: Path, dest=CACHE / "views"):
    render(path, row["id"], 1, 940, dest)
    render(path, row["id"], int(row["page"]), 940, dest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Recompute page selection")
    parser.add_argument("--render", action="store_true", help="Write two PNGs per paper locally")
    parser.add_argument("--prefix", default="")
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    out = DATA / "sample.csv"
    if args.refresh:
        save(out, (selection(p, pages(p)) for p in table(DATA / "papers.csv")))
    if args.render:
        with ThreadPoolExecutor(args.jobs) as pool:
            pending = [pool.submit(render_pair, row, CACHE / "papers" / (row["id"] + ".pdf"))
                       for row in table(out) if row["id"].startswith(args.prefix)]
            for future in pending:
                future.result()


if __name__ == "__main__":
    main()
