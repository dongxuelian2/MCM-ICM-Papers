"""Build private page records. Never commit the page cache or the PDFs."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import unicodedata
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pymupdf as pdf


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).replace("\u00ad", "")
    text = re.sub(r"(?<=[a-z])-\s*\n\s*(?=[a-z])", "", text)
    return "\n".join(" ".join(line.split()) for line in text.splitlines() if line.strip())


def appearance(page: pdf.Page) -> dict:
    """Relative areas in the rendered *file*, including headers and watermarks."""
    pix = page.get_pixmap(dpi=36, colorspace=pdf.csRGB, alpha=False, annots=False)
    rgb = np.frombuffer(pix.samples_mv, dtype=np.uint8).reshape(pix.height, pix.width, 3)
    r, g, b = rgb.transpose(2, 0, 1)
    lightest = np.maximum(np.maximum(r, g), b)
    darkest = np.minimum(np.minimum(r, g), b)
    return {
        "ink": round(float(np.mean(darkest < 210)), 5),
        "color": round(float(np.mean((lightest - darkest) > 40)), 5),
        "aspect": round(float(page.rect.width / page.rect.height), 4),
    }


def extract(item: tuple[Path, Path]) -> str:
    source, cache = item
    pdf.TOOLS.mupdf_display_errors(False)
    pdf.TOOLS.mupdf_display_warnings(False)
    with source.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    dest = cache / f"{digest}.json"
    if dest.exists():
        return f"{source}\t{digest}\tcached"
    pages = []
    with pdf.open(source) as doc:
        for n, pg in enumerate(doc, 1):
            text = normalize(pg.get_text("text"))
            pages.append({"page": n, "text": text, **appearance(pg)})
    record = {"sha256": digest, "engine": pdf.VersionBind, "pages": pages}
    temp = dest.with_suffix(".tmp")
    temp.write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
    temp.replace(dest)
    return f"{source}\t{digest}\t{len(pages)}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folders", type=Path, nargs="+")
    parser.add_argument("--cache", default=Path(".cache/pages"), type=Path)
    parser.add_argument("--jobs", default=2, type=int)
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    inputs = sorted({p for folder in args.folders for p in folder.rglob("*.pdf")})
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        for result in pool.map(extract, ((src, args.cache) for src in inputs)):
            print(result, flush=True)


if __name__ == "__main__":
    main()
