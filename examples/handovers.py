"""Check that the result given to a second reader still describes the first result."""
import csv
from datetime import date
from pathlib import Path


def rows():
    key = "2022A-2209466"
    finish, last_min = 3499, 3665   # seconds, 43.3 km and 40 km respectively
    yield key, "19,22,23", "Minimum at 40 km minus predicted finish", last_min - finish, "s"
    yield key, "19,22,23", "Minimum at 40 km minus finish plus tolerance", last_min - (finish + 60), "s"
    for label, display, printed in (("Male", 3600+41*60+29.4, 3641.49),
                                    ("Female", 33*60+4.51, 1984.51)):
        yield "2022A-2209812", "1", label+" clock minus seconds", display-printed, "s"
    baseline = 1260.80
    for case, actual in [("Persistent -30%", 1358.67), ("Mixed +/-30%", 1300.04)]:
        yield "2022A-2212245", "1,18,19", case, actual-baseline, "s"
        yield "2022A-2212245", "1,18,19", case, 100*(actual/baseline-1), "percent"
    key = "2021C-2109298"
    yield key, "17", "All-negative raw accuracy", 100*500/(500+27), "percent"
    yield key, "1,17", "Rows matching both summary statistics", sum(
        pair == (90.2, 94.4) for pair in
        [(77.1, 84.3), (84.1, 92.1), (90.3, 94.4), (90.2, 95.4)]
    ), "rows"
    a, b = date(2019, 9, 19), date(2020, 5, 15)
    for page, c in [(1, date(2020, 5, 15)), (17, date(2019, 5, 16))]:
        # Calendar overlap if endpoints are inclusive, not a count of reused images.
        yield key, str(page), "Train/test calendar overlap as printed", (b-max(a,c)).days+1, "days"


if __name__ == "__main__":
    with Path(__file__).with_suffix(".csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["id", "pages", "check", "value", "unit"])
        for key, pages, label, x, unit in rows():
            writer.writerow([key, pages, label, round(x, 4), unit])
