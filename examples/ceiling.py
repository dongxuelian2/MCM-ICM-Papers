"""Offline ceiling check for a historical contest question, with brute-force toy tests."""
import csv
import hashlib
import itertools
import math
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
FEES = (0.0, 0.01, 0.02)  # cash, gold, bitcoin


def load_quotes():
    with (HERE.parent / "data/sources.csv").open(encoding="utf-8") as f:
        checksums = {row["source"]: row["sha256"] for row in csv.DictReader(f)}

    def series(name):
        key = "attachment/2022C/" + name
        path = HERE.parent / ".cache/sources" / (key + ".csv")
        if hashlib.sha256(path.read_bytes()).hexdigest() != checksums[key]:
            raise ValueError(f"Unexpected file: {path}")
        with path.open(encoding="utf-8", newline="") as source:
            rows = csv.reader(source)
            next(rows)
            prices = {}
            for day, price in rows:
                d = datetime.strptime(day, "%m/%d/%y").date()
                assert d not in prices
                prices[d] = float(price) if price else None
        return prices

    g, b = series("LBMA-GOLD"), series("BCHAIN-MKPRU")
    assert set(g) <= set(b) and len(g) == 1265 and sum(v is None for v in g.values()) == 10
    assert len(b) == 1826 and all(v and v > 0 for v in b.values())
    assert max(b) - min(b) == timedelta(days=len(b)-1)
    assert min(b).isoformat() == "2016-09-11" and max(b).isoformat() == "2021-09-10"
    return [(1., g.get(d), b[d]) for d in sorted(b)]


def ceiling(quotes, allow_switch, fee_on_gross=False, gold=True):
    # Three mutually exclusive best paths. Their holdings may never be added.
    cash, g, b = 1000., 0., 0.
    fg, fb = FEES[1:]
    bg = 1-fg if fee_on_gross else 1/(1+fg)
    bb = 1-fb if fee_on_gross else 1/(1+fb)
    for _, pg, pb in quotes:
        before = cash
        cash = max(cash, b * pb * (1-fb))
        if gold and pg is not None:
            cash = max(cash, g * pg * (1-fg))
        budget = cash if allow_switch else before
        b = max(b, budget * bb / pb)
        if gold and pg is not None:
            g = max(g, budget * bg / pg)
    assert pg is not None
    return cash, max(cash, g * pg, b * pb)


def exhaustive(quotes, allow_switch, gross):
    """Independent enumeration over all end-of-day states on a tiny calendar."""
    best = [0., 0.]
    for path in itertools.product(range(3), repeat=len(quotes)):
        old, size = 0, 1000.
        for new, prices in zip(path, quotes):
            if old == new:
                continue
            if not (prices[old] and prices[new]) or (old and new and not allow_switch):
                break
            net = size * prices[old] * (1-FEES[old])
            if gross:
                size = (net - net * FEES[new]) / prices[new]
            else:
                size = net / (prices[new] + prices[new] * FEES[new])
            old = new
        else:
            if old == 0:
                best[0] = max(best[0], size)
            best[1] = max(best[1], size * quotes[-1][old])
    return best


def tests():
    dates = [(1., 6., 9.), (1., 7., 9.), (1., None, 11.), (1., 8., 9.), (1., 6., 13.)]
    for switch, gross in itertools.product([False, True], repeat=2):
        for a, b in zip(ceiling(dates, switch, gross), exhaustive(dates, switch, gross)):
            assert math.isclose(a, b)
    assert ceiling([(1., 6., 6.)]*5, True) == (1000., 1000.)
    # Four individually unappealing moves compound to more than a round trip.
    toy = [(1., 1., 1.015**k) for k in range(5)]
    assert all(math.isclose(ceiling(toy[k:k+2], True)[1], 1000) for k in range(4))
    assert math.isclose(ceiling(toy, True)[0], 1000*1.015**4*.98/1.02)


def rows(quotes):
    for buy_rule in ("on notional", "on gross"):
        gross = buy_rule == "on gross"
        for gold in (False, True):
            for switch in ((False, True) if gold else (False,)):
                cash, marked = ceiling(quotes, switch, gross, gold)
                assert marked >= cash
                yield buy_rule, gold, switch, round(cash, 2), round(marked, 2)


if __name__ == "__main__":
    tests()
    quotes = load_quotes()
    # Three long-hold comparators from 2218931 pp.16–17 under a gross budget fee.
    g = 990 * quotes[-1][1] / next(x[1] for x in quotes if x[1])
    b = 980 * quotes[-1][2] / quotes[0][2]
    print("Gross fee, marked", [round(x, 2) for x in (g, b, (g+b)/2)])
    data = list(rows(quotes))
    with Path(__file__).with_suffix(".csv").open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["purchase_fee", "include_gold", "same_day_switch", "cash_usd", "marked_usd"])
        writer.writerows(data)
    print("Toy example, after liquidation", round(1000*1.015**4*.98/1.02, 2))
