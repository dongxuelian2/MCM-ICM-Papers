"""Fetch selected manifest entries into a private cache, verifying SHA-256."""
import argparse
import hashlib
from io import BytesIO
from pathlib import Path
import time
from urllib.request import Request, urlopen
from zipfile import ZipFile

from corpus import CACHE, DATA, table


def inputs(kind):
    for row in table(DATA / (kind + ".csv")):
        name = row.get("id") or row["source"]
        path = CACHE / kind / (name + "." + row.get("format", "pdf"))
        if not path.resolve().is_relative_to((CACHE / kind).resolve()):
            raise ValueError(name)
        yield name, path, row


def fetch(path: Path, row, check=False):
    if path.is_file():
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError("Existing file differs from manifest. Inspect it before replacing.")
        return "verified"
    if check:
        raise FileNotFoundError(path)
    if not row["url"].startswith(("https://", "http://")):
        raise ValueError("Expected a web URL")
    req = Request(row["url"], headers={"User-Agent":"MCM-ICM-Papers/1.0 (research reproduction)"})
    with urlopen(req, timeout=90) as response:
        content = response.read()
    if row.get("member"):
        with ZipFile(BytesIO(content)) as zf:
            content = zf.read(row["member"])
    if hashlib.sha256(content).hexdigest() != row["sha256"]:
        raise ValueError("Changed upstream bytes. No file written.")
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open("xb") as f:
        f.write(content)
    return "downloaded"


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("kind", choices=["papers", "sources"])
    a.add_argument("prefix", nargs="+", help="ID prefixes, or 'all' for the entire manifest")
    a.add_argument("--check", action="store_true", help="Offline verification only")
    args = a.parse_args()
    failures = seen = 0
    for key, path, row in inputs(args.kind):
        if "all" not in args.prefix and not key.startswith(tuple(args.prefix)):
            continue
        seen += 1
        if not args.check and not path.exists():
            time.sleep(1)
        try:
            print(key, fetch(path, row, args.check), flush=True)
        except (OSError, ValueError, KeyError) as exc:
            print(key, exc, flush=True)
            failures += 1
    if failures or not seen:
        raise SystemExit(f"{failures} failures among {seen} matches")
