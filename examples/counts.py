"""Reconcile competing definitions of a 2019 C total using the pinned workbook."""
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from pathlib import Path
import sys
from xml.etree import ElementTree
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / ".cache/sources/attachment/2019C.xlsx"


def rows(path):
    with (ROOT / "data/sources.csv").open(encoding="utf-8") as file:
        digest = next(r["sha256"] for r in csv.DictReader(file)
                      if r["source"] == "attachment/2019C")
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("Workbook does not match the catalog")
    with ZipFile(path) as archive:
        strings = ["".join(e.itertext()) for e in
                   ElementTree.fromstring(archive.read("xl/sharedStrings.xml"))]
        sheet = ElementTree.fromstring(archive.read("xl/worksheets/sheet2.xml"))
        for n, row in enumerate(sheet.find("{*}sheetData")):
            values = {}
            for c in row:
                value = c.findtext("{*}v")
                values[c.get("r")[0]] = strings[int(value)] if c.get("t") == "s" else value
            if n == 0:
                assert [values[i] for i in "ABFGHIJ"] == [
                    "YYYY", "State", "FIPS_Combined", "SubstanceName",
                    "DrugReports", "TotalDrugReportsCounty", "TotalDrugReportsState"]
            else:
                yield values


def reconcile(path=DEFAULT):
    states = Counter()
    years = defaultdict(list)
    for row in rows(path):
        states[row["B"]] += 1
        years[row["A"]].append(row)
    output = []
    for year, subset in sorted(years.items()):
        county, state = {}, {}
        for r in subset:
            assert county.setdefault(r["F"], int(r["I"])) == int(r["I"])
            assert state.setdefault(r["B"], int(r["J"])) == int(r["J"])
        output.append(dict(
            year=year, rows=len(subset), counties=len(county),
            sum_H=sum(int(r["H"]) for r in subset),
            repeated_I=sum(int(r["I"]) for r in subset),
            once_per_county_I=sum(county.values()), once_per_state_J=sum(state.values())))
    return states, output


if __name__ == "__main__":
    states, output = reconcile(Path(sys.argv[1]) if sys.argv[1:] else DEFAULT)
    print(dict(sorted(states.items())))
    with Path(__file__).with_suffix(".csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(output[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(output)
    print(output[-1])
    for base in (47408, 45539):
        print(f"Reduction from {base:,} to 41,631 = {1 - 41631/base:.2%}")
    print(f"Balanced accuracy = {(0.0357 + 0.9951)/2:.2%}")
