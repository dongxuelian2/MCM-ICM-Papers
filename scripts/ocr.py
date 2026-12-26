"""Recover text from image pages without changing embedded-text records."""

import argparse
import hashlib
import json
import re
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pymupdf as pdf

from extract import normalize


def garbled(text: str) -> bool:
    return len(re.findall(r"[\x00-\x08\x0e-\x1f]", text)) > max(20, len(text) * 0.03)


def recognize(item: tuple[Path, Path, Path, bool]) -> str:
    source, cache, trained, refresh = item
    pdf.TOOLS.mupdf_display_errors(False)
    pdf.TOOLS.mupdf_display_warnings(False)
    with source.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    record = json.loads((cache / "pages" / f"{digest}.json").read_bytes())
    dest = cache / "ocr" / f"{digest}.json"
    if dest.exists() and not refresh:
        return f"{source}\tcached"
    results = {}
    with pdf.open(source) as doc:
        for row in record["pages"]:
            if len(re.findall("[a-zA-Z]", row["text"])) >= 85 and not garbled(row["text"]):
                continue
            n = row["page"]
            pg = doc[n - 1]
            tp = pg.get_textpage_ocr(dpi=195, language="eng", full=True, tessdata=str(trained))
            results[n] = normalize(pg.get_text(textpage=tp))
    dest.write_text(json.dumps(results, ensure_ascii=False), encoding="utf-8")
    return f"{source}\t{len(results)}"


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folders", nargs="+", type=Path)
    p.add_argument("--cache", type=Path, default=Path(".cache"))
    p.add_argument("--tessdata", type=Path, required=True)
    p.add_argument("--jobs", type=int, default=2)
    p.add_argument("--refresh", action="store_true")
    a = p.parse_args()
    (a.cache / "ocr").mkdir(exist_ok=True, parents=True)
    inputs = sorted({doc for f in a.folders for doc in ([f] if f.is_file() else f.rglob("*.pdf"))})
    with ProcessPoolExecutor(max_workers=a.jobs) as pool:
        for result in pool.map(recognize, ((src, a.cache, a.tessdata, a.refresh) for src in inputs)):
            print(result, flush=True)
