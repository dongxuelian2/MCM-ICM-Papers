"""A controlled illustration for 2014 A. No measured or calibrated road data.

Run from the project root with python examples/traffic.py.
All quantities refer to a dimensionless toy ring. No collision model is present.
"""

from __future__ import annotations

import csv
import math
import random
from collections import Counter
from pathlib import Path
from statistics import mean, stdev

HERE = Path(__file__).resolve().parent
LENGTH = 100
BURN = 60
TICKS = 180
REPLICATES = 24
MEASURES = ("flow", "speed", "changes", "brakes")


def run(n: int, lanes: int, seed: int, rule: str, noise: float, mirror=False):
    """Advance a synchronous grid. Vehicle identity fixes the random stream."""
    rng = random.Random(seed)
    cells = rng.sample(range(lanes * LENGTH), n)
    rows = [i // LENGTH for i in cells]
    if mirror:
        rows = [lanes - r - 1 for r in rows]
    right = -1 if mirror else 1
    cols = [i % LENGTH for i in cells]
    limits = [3 if i % 3 == 0 else 5 for i in range(n)]
    speed = [0] * n
    travel = changes = brakes = 0

    for step in range(BURN + TICKS):
        occupied = set(zip(rows, cols))
        if len(occupied) != n:
            raise AssertionError("Two vehicles share a cell")
        target = rows.copy()
        requests = Counter()
        for i, (r, x) in enumerate(zip(rows, cols)):
            prefer = right if rng.random() < 0.5 else -right
            want = min(speed[i] + 1, limits[i])
            blocked = any((r, (x + k) % LENGTH) in occupied for k in range(1, want + 1))
            if rule == "return":
                # Try to pass a blocker. Otherwise try moving a lane toward the curb.
                choices = (-right,) if blocked else (right,)
            elif rule == "free":
                choices = (prefer, -prefer) if blocked else ()
            else:
                raise ValueError(rule)
            for delta in choices:
                dest = r + delta
                if 0 <= dest < lanes and all(
                    (dest, (x + k) % LENGTH) not in occupied for k in range(-2, want + 1)
                ):
                    target[i] = dest
                    requests[dest, x] += 1
                    break

        # Destinations had to be empty before the move. Cancel contested moves.
        for i, (r, x) in enumerate(zip(target, cols)):
            if r != rows[i] and requests[r, x] == 1:
                rows[i] = r
                changes += step >= BURN
        occupied = set(zip(rows, cols))
        for i, (r, x) in enumerate(zip(rows, cols)):
            v = min(speed[i] + 1, limits[i])
            for k in range(1, v + 1):
                if (r, (x + k) % LENGTH) in occupied:
                    v = k - 1
                    break
            if rng.random() < noise:
                v = max(0, v - 1)
            if step >= BURN:
                travel += v
                brakes += speed[i] - v >= 2
            cols[i] = (x + v) % LENGTH
            speed[i] = v

    if len(set(zip(rows, cols))) != n:
        raise AssertionError("Invalid final occupancy")
    return {
        "flow": travel / (LENGTH * TICKS),
        "speed": travel / (n * TICKS),
        "changes": 100 * changes / (n * TICKS),
        "brakes": 100 * brakes / (n * TICKS),
    }


def write(name, records):
    with (HERE / name).open("w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=records[0], lineterminator="\n")
        writer.writeheader()
        for record in records:
            writer.writerow({k: round(v, 6) if isinstance(v, float) else v for k, v in record.items()})


def main():
    # A mirror is a negative control. The rules cannot favor a compass direction.
    for rule in ("return", "free"):
        for p in (0, 0.16):
            assert run(60, 3, 2014, rule, p) == run(60, 3, 2014, rule, p, True)
    assert run(1, 2, 2014, "return", 0)["speed"] == 3
    assert run(200, 2, 2014, "free", 0)["speed"] == 0
    scenarios = [(3, n, noise) for n in (24, 60, 96) for noise in (0.16, 0)]
    scenarios += [(k, n, 0.16) for k in (2, 4) for n in (60, 20 * k)]
    trials, results = [], []
    for lanes, n, p in scenarios:
        case = {"lanes": lanes, "cars": n, "density": n / (lanes * LENGTH), "slow_probability": p}
        pairs = []
        for seed in range(2014, 2014 + REPLICATES):
            a, b = (run(n, lanes, seed, rule, p) for rule in ("return", "free"))
            pairs.append((a, b))
            for rule, scores in zip(("return", "free"), (a, b)):
                trials.append({**case, "seed": seed, "rule": rule, **scores})
        for m in MEASURES:
            diff = [a[m] - b[m] for a, b in pairs]
            results.append({
                **case, "measure": m, "pairs": len(pairs),
                "return": mean(a[m] for a, _ in pairs), "free": mean(b[m] for _, b in pairs),
                "return_minus_free": mean(diff), "paired_mcse": stdev(diff) / math.sqrt(len(diff)),
                "positive": sum(d > 0 for d in diff), "ties": diff.count(0),
            })
        print(case, flush=True)
    write("traffic_trials.csv", trials)
    write("traffic_contrasts.csv", results)


if __name__ == "__main__":
    main()
