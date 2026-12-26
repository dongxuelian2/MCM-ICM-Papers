"""What can be reconstructed from 2020D-2015044, PDF p.17?"""
from fractions import Fraction
from itertools import product
from math import comb, exp, prod
from pathlib import Path
import csv

TOTAL = (13, 10, 15)  # wins, draws, losses
N = sum(TOTAL)
HIGH = dict(SI=(12, 4, 10), CI=(11, 4, 7), STI=(11, 6, 14), PI=(12, 3, 8))


def statistic(row):
    n = sum(row)
    # Pearson X^2, both rows, exact expressions to preserve ties.
    return sum(Fraction((N*x-n*y)**2, n*(N-n)*y) for x, y in zip(row, TOTAL))


def exact_tail(row):
    n = sum(row)
    threshold = statistic(row)
    numerator = total = 0
    for a in range(TOTAL[0]+1):
        for b in range(TOTAL[1]+1):
            c = n-a-b
            if 0 <= c <= TOTAL[2]:
                candidate = a, b, c
                count = prod(comb(y, x) for x, y in zip(candidate, TOTAL))
                total += count
                if statistic(candidate) >= threshold:
                    numerator += count
    assert total == comb(N, n)
    return numerator/total


def changes(row):
    for j, delta in product(range(3), (-1, 1)):
        if 0 <= row[j]+delta <= TOTAL[j]:
            changed = list(row)
            changed[j] += delta
            yield tuple(changed)


def analyze():
    for code, row in HIGH.items():
        tails = list(map(exact_tail, changes(row)))
        yield dict(indicator=code, high_wins=row[0], high_draws=row[1], high_losses=row[2],
                   high_total=sum(row), high_win_rate=round(row[0]/sum(row), 5),
                   low_win_rate=round((TOTAL[0]-row[0])/(N-sum(row)), 5),
                   pearson=round(float(statistic(row)), 5),
                   asymptotic_tail=round(exp(-float(statistic(row))/2), 5),
                   fixed_margin_tail=round(exact_tail(row), 5),
                   one_flip_min=round(min(tails), 5), one_flip_max=round(max(tails), 5))


if __name__ == "__main__":
    results = list(analyze())
    with Path(__file__).with_suffix(".csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(results[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)
