"""Competing interpretations of the 2018C-72969 summary and Table 7.

Physical pp.1,20,24. Billion Btu throughout except the transcribed column.
Only test round-to-nearest at the precision displayed. Keep summary numbers
fixed. This is an interval compatibility calculation, not a model replication.
"""

import csv
from pathlib import Path


def rows():
    # year, state, summary and memo level, Table 7 in 10^14 Btu, uplift in percent
    data = [
        (2025, "AZ", 148028, 1.63, 24), (2025, "CA", 988787, 10.90, 10),
        (2025, "NM", 30120, .54, 81), (2025, "TX", 283871, 3.12, 10),
        (2050, "AZ", 175154, 2.10, 58), (2050, "CA", 1227217, 14.73, 20),
        (2050, "NM", 36359, .77, 113), (2050, "TX", 371206, 4.45, 20),
    ]
    for year, state, level, raw, percent in data:
        target = round(raw * 100000)
        lower = (target - 500) / (1 + (percent + .5) / 100)
        upper = (target + 500) / (1 + (percent - .5) / 100)
        yield {
            "year": year, "state": state, "summary": level, "table_target": target,
            "table_uplift_pct": percent,
            "implied_uplift_if_summary_baseline_pct": round(100 * (target / level - 1), 3),
            "baseline_low": round(lower, 2), "baseline_high": round(upper, 2),
            "summary_fits_target": int(abs(level - target) <= 500),
            "summary_fits_baseline": int(lower <= level <= upper),
        }


if __name__ == "__main__":
    output = list(rows())
    with Path(__file__).with_name("compact.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=output[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(output)
