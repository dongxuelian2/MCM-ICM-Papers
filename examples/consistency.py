"""Six local consistency checks and two positive controls from rendered pages.

All inputs below are transcriptions or visual estimates. No OCR dependency.
Adapt the small checks to your own model outputs before exporting a report.
"""

from math import isclose, pi
from pathlib import Path
import csv


def checks():
    # (control number, physical PDF page, quantity, reconstructed, printed, rel_tol)
    yield "2006A-783", 7, "peak in cm/h", 0.01 * 100, 10, 0.001
    yield "2006A-783", 10, "allowed minutes, correct units", 60 * 0.75 / 1, 45, 0
    yield "2011A-11199", 11, "semicircle length given stated radius, m", pi * 18, 28.274, 0.001
    yield "2011C-8882", 19, "2055 gap from two curves, L (approx.)", 4.6e12 - 2.1e12, 2.5e9, 0.1
    seed, grid = 1.0327e12, 2.47626e11
    yield "2011C-11422", 18, "total at seed .10 and alpha 200000", seed + grid, 1.28032e11, 0.0001
    yield "2011C-11422", 19, "total at seed .10 and alpha 500000", seed + grid, 1.28032e12, 0.0001
    yield "2013B-22362", 26, "desalination subtotal, 100 million yuan", 54.3 + 27.2, 54.3, 0.001
    yield "2013B-22362", 26, "four zones total, 100 million yuan", sum([293.6, 727.8, 498.7, 161.6]), 1520.1, 0.001


def main():
    path = Path(__file__).with_name("consistency.csv")
    with path.open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["id", "page", "quantity", "reconstructed", "printed", "rel_tol", "consistent"])
        for paper, page, item, value, printed, tol in checks():
            writer.writerow([paper, page, item, round(value, 6), printed, tol, int(isclose(value, printed, rel_tol=tol))])


if __name__ == "__main__":
    main()
