"""Audit 2002 B team 273, journal pp. 352–354. Exact finite sums."""
from fractions import Fraction
from math import comb
from pathlib import Path
import csv


def evaluate(capacity, bookings, p):
    mass = [comb(bookings, k) * p**k * (1-p)**(bookings-k) for k in range(bookings+1)]
    assert sum(mass) == 1
    excess = sum(prob * max(k-capacity, 0) for k, prob in enumerate(mass))
    revenue = 300 * (bookings * p - 2 * excess)
    return revenue, sum(mass[capacity+1:]), excess


def audit():
    for c, b in [(10, 11), (30, 33), (100, 111)]:
        for pct in ([90] if c < 100 else [85, 90, 95]):
            p = Fraction(pct, 100)
            values = {i: evaluate(c, i, p) for i in range(c, c*2+1)}
            best = max(values, key=lambda i: values[i][0])
            # The expected increment is 300p times (1 - 2 P[X >= c]).
            # This decreases with b, so a decline certifies the maximum.
            assert best < 2*c and values[best+1][0] < values[best][0]
            for n in sorted({b-1, b, b+1, best, max(c, best-1)}):
                revenue, prob, excess = values[n]
                yield dict(seats=c, arrival_pct=pct, bookings=n, optimum=best,
                           dollars=round(float(revenue), 3),
                           forgone=round(float(values[best][0]-revenue), 3),
                           any_bump_pct=round(float(100*prob), 3),
                           mean_bumped=round(float(excess), 4),
                           bumped_per_arrival_pct=round(float(100*excess/(n*p)), 3))


if __name__ == "__main__":
    rows = list(audit())
    with Path(__file__).with_suffix(".csv").open("w", encoding="utf-8", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
