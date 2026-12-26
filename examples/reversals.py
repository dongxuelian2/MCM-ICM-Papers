"""Two small decision reversals. Inputs and interpretation in reversals.md."""

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def write(name, rows):
    with (HERE / (name + ".csv")).open("w", newline="", encoding="utf-8") as stream:
        out = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def wheels():
    # 2001A-23413, Tables 5 and 6, judge/2001volume physical p.40.
    # Signs positive when the disc is faster. Use printed leg TIMES in seconds.
    length = (40.8, 17.5, 16.7, 16.2)
    standard = (4487.6, 5015.9, 1010.1, 2957.4)
    disc = (4389.7, 5052.1, 1002.5, 2978.6)
    gain = [(a - b) / km for a, b, km in zip(standard, disc, length)]
    assert [g > 0 for g in gain] == [True, False, True, False]
    gap = sum(standard) - sum(disc)
    switch_s = gap / (gain[0] - gain[1])
    switch_km = (length[0] + length[2] - length[1] - length[3]) / 2
    assert 0 < switch_s < 11.5 < switch_km
    rows = []
    for x in [0, 8, switch_s, 11, 11.5, switch_km, 15]:
        modified = (length[0] - x, length[1] + x, *length[2:])
        distance = sum(math.copysign(km, g) for km, g in zip(modified, gain))
        diff = sum(km * g for km, g in zip(modified, gain))
        # If each time rounded to 0.1 s and printed distances are held exact.
        radius = sum(.1 * new / old for new, old in zip(modified, length))
        if x == 11.5:
            assert distance > 0 and diff + radius < 0
        rows.append(dict(move_km=round(x, 6), disc_net_km=round(distance, 5),
                         disc_seconds_saved=round(diff, 5), time_rounding_bound=round(radius, 5)))
    write("wheels", rows)


def pans():
    # Our fictitious normalized scores (packing, uniformity). Both are benefits.
    scores = {"round": (.30, 1), "strip": (1, .30), "middle": (.60, .60)}
    # All three are Pareto efficient. A constant score need never win.
    rows = []
    for i in range(101):
        p = i / 100
        values = {k: round(p * n + (1 - p) * h, 4) for k, (n, h) in scores.items()}
        best = max(values.values())
        assert values["middle"] == .6 and best >= .65
        rows.append(dict(p=p, **values, middle_regret=round(best - .6, 4),
                         preferred="+".join(k for k in values if values[k] == best)))
    write("pan_weights", rows)
    # 2013A-22550 preview. Illustrative geometry, dimensions in cm.
    capsule = 20 * (40 - 20) + math.pi * 10**2
    rectangle = 23 * 33
    length = (rectangle - math.pi * 10**2) / 20 + 20
    print(f"Capsule {capsule:.2f}, rectangle {rectangle}, consistent length {length:.3f} cm")


if __name__ == "__main__":
    wheels()
    pans()
