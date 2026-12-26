"""2025 F. Check claim direction, table arithmetic and selective observation."""
import csv
import itertools
from pathlib import Path


def sign_checks():
    # 2513705, pp. 16–17, Tables 3–5, assuming a conventional group flag.
    # Each triple gives group, period, interaction. Lower counts are better.
    for table, (group, period, interaction) in enumerate([
        (-.206, -.814, .708), (-.402, -.448, .310), (-.211, -.448, .310)
    ], start=3):
        print(table, "control change, treated change, final gap",
              *(round(x, 3) for x in [period, period + interaction, group + interaction]))
    print("Table 5 implied t for group", -.211/.126)
    # 2521039 p.15, Table 4 in printed order. No new ranking.
    rows = [
        (-.22, .57, .73, .48, 1.07), (-.42, .77, .73, -.19, 1.07),
        (-.58, -1.25, -1.36, .77, 1.34), (2.22, .17, .16, .29, .27),
        (-.45, -1.45, -1.36, .77, -1.34), (-.55, 1.18, 1.11, -2.11, .27),
    ]
    weights = (.2, .3, .2, .2, .1)
    published = (.48, .36, -.74, .61, -.78, .07)
    for orientation in ((1, 1), (-1, -1)):
        polarity = (*orientation, 1, 1, 1)
        scores = [sum(w*x*s for w, x, s in zip(weights, row, polarity)) for row in rows]
        errors = [round(x-y, 5) for x, y in zip(scores, published)]
        print(orientation, "residuals", errors, "within rounding",
              sum(abs(x) <= .01 for x in errors))


def observation_grid():
    # Expected records in a fictional jurisdiction. One observation equation.
    records = []
    for initial, final in itertools.product((.2, .4, .5, .6, .8), (.2, .4, .6, .8, 1.0)):
        ratio = (120/final)/(100/initial)
        outcome = "flat" if abs(ratio-1) < 1e-9 else "higher" if ratio > 1 else "lower"
        records.append((100, 120, initial, final, round(100/initial, 3),
                        round(120/final, 3), round(ratio, 5), outcome))
    dest = Path(__file__).with_suffix(".csv")
    with dest.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(("recorded_0", "recorded_1", "share_0", "share_1",
                         "implied_0", "implied_1", "ratio", "direction"))
        writer.writerows(records)
    # At 50% -> 60% reporting the underlying series stays flat.
    assert 100/.5 == 120/.6


if __name__ == "__main__":
    sign_checks()
    observation_grid()
