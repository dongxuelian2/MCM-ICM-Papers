"""2025 E. A diagnostic for unequal units, and two independent curvature checks."""
import csv
import math
from pathlib import Path

# A represents Table 3. B is a hypothetical alternative, not another reported run.
A = (243.58, 13484.36)
B = (233.58, 13584.36)
WEIGHT = 0.57


def rows():
    for unit in (1, 10, 100, 1000):
        for adjusted in (False, True):
            # Hold the exchange rate between objective units fixed when adjusting.
            w = WEIGHT / (WEIGHT + unit * (1 - WEIGHT)) if adjusted else WEIGHT

            def parts(pair):
                return w * pair[0], (1-w) * pair[1] / unit

            eco, cash = parts(A)
            delta = sum(parts(A)) - sum(parts(B))
            yield (unit, int(adjusted), round(w, 9), round(eco, 6), round(cash, 6),
                   round(delta, 6), "A" if delta > 0 else "B")


def main():
    data = list(rows())
    assert [row[-1] for row in data[::2]] == ["B", "A", "A", "A"]
    assert {row[-1] for row in data[1::2]} == {"B"}
    with Path(__file__).with_suffix(".csv").open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(("USD_per_unit", "converted_weights", "weight", "A_eco_term",
                      "A_money_term", "score_A_minus_B", "preferred"))
        out.writerows(data)
    print("Break-even USD per reporting unit", (1-WEIGHT)*100/(WEIGHT*10))
    # For a concave function the midpoint must lie at least as high as the chord.
    for name, fn, lo, hi in [
        ("negative log", lambda x: -math.log(x), 1, 4),
        ("composite", lambda x: -math.log1p(x*x), 2, 4),
    ]:
        gap = fn((lo+hi)/2) - (fn(lo)+fn(hi))/2
        print(name, "midpoint minus mean of endpoints", round(gap, 6))
        assert gap < 0


if __name__ == "__main__":
    main()
