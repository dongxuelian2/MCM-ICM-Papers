"""Check the sequence interpretation in reviews.py, with NumPy."""
from collections import defaultdict
from math import log1p
from statistics import mean
import csv
from pathlib import Path
import sys

import numpy as np

from reviews import DEFAULT, FILES, source

DRAWS = 999


def indexes(values):
    keys = {}
    return np.array([keys.setdefault(value, len(keys)) for value in values])


def prepare(groups):
    pairs = [(p, d) for p in sorted(groups) for d in sorted(groups[p])]
    end = max(d for p, d in pairs)
    product = indexes(p for p, d in pairs)
    strata = indexes((p, d.year) for p, d in pairs)
    days = np.array([d.toordinal() for p, d in pairs])
    eligible = (product == np.roll(product, 1)) & (end.toordinal()-days >= 30)
    active = (product == np.roll(product, -1)) & (np.roll(days, -1)-days <= 30)
    eligible[0] = active[-1] = False
    exchange = defaultdict(list)
    daily = []
    for i, (p, d) in enumerate(pairs):
        rows = groups[p][d]
        exchange[p, d.year, len(rows)].append(i)
        daily.append([all(s >= 4 for s, w in rows), all(s <= 2 for s, w in rows),
                      mean(s >= 4 for s, w in rows), mean(log1p(w) for s, w in rows)])
    blocks = [ix for ix in exchange.values() if len(ix) > 1]
    order = np.array([i for block in blocks for i in block])
    rank = np.repeat(np.arange(len(blocks)), [len(block) for block in blocks])
    return product, strata, eligible, active, np.array(daily), order, rank


def contrast(s, x, y, p):
    """Return pooled contrast, then per-product numerators and weights for matching."""
    def total(a):
        return np.bincount(s, weights=a, minlength=s.max()+1)

    n1, n0 = total(x), total(~x)
    y1, y0 = total(y*x), total(y*~x)
    pooled = y1.sum()/n1.sum() - y0.sum()/n0.sum()
    n = n1+n0
    valid = (n1*n0) > 0
    # n1*n0/(n1+n0) times the difference of means, grouped by product.
    prod_idx = np.empty(n.size, dtype=int)
    prod_idx[s] = p
    def by_product(v):
        return np.bincount(prod_idx[valid], weights=v[valid]/n[valid], minlength=p.max()+1)
    return pooled, by_product(y1*n0-y0*n1), by_product(n1*n0)


def intervals(data):
    return [round(float(v), 6) for v in np.quantile(data, [0.025, 0.5, 0.975])]


def test(name, directory, rng):
    product, strata, eligible, active, original, order, rank = prepare(source(directory/(name+".tsv")))
    draws, sampling = defaultdict(list), {}
    print(f"{len(order)}/{len(product)} daily records can exchange places")
    for iteration in range(DRAWS+1):
        daily = original.copy()
        if iteration:
            # Sort independent random keys inside disjoint blocks of equal-size days.
            daily[order] = original[order[np.argsort(rank + rng.random(rank.size))]]
        for j, kind in enumerate(("high", "low")):
            x = daily[:, j].astype(bool)
            x &= np.roll(x, 1)
            for metric, mask, y in [
                ("another_30d", eligible, active),
                ("next_high_share", eligible & active, np.roll(daily[:, 2], -1)),
                ("next_log_words", eligible & active, np.roll(daily[:, 3], -1)),
            ]:
                key = (kind, metric)
                pooled, numer, weight = contrast(strata[mask], x[mask], y[mask], product[mask])
                draws[key].append((pooled, numer.sum()/weight.sum()))
                if not iteration:
                    keep = weight > 0
                    sampling[key] = numer[keep], weight[keep]
    for (kind, metric), rows in draws.items():
        observed, reference = rows[0], rows[1:]
        pl, pm, pu = intervals(np.array(reference)[:, 0])
        ml, mm, mu = intervals(np.array(reference)[:, 1])
        numerator, weights = sampling[kind, metric]
        # Resample whole contributing products with all their within-year cells.
        ids = rng.integers(len(weights), size=(DRAWS, len(weights)))
        lo, mid, hi = intervals(numerator[ids].sum(axis=1)/weights[ids].sum(axis=1))
        yield dict(category=name, run_kind=kind, k=2, outcome=metric, draws=DRAWS,
                   products=len(weights), pooled=round(float(observed[0]), 6),
                   pool_shuffle_lo=pl, pool_shuffle_mid=pm, pool_shuffle_hi=pu,
                   matched=round(float(observed[1]), 6), shuffle_lo=ml, shuffle_mid=mm,
                   shuffle_hi=mu, boot_lo=lo, boot_mid=mid, boot_hi=hi)


def analyze(directory=DEFAULT):
    for i, name in enumerate(FILES):
        yield from test(name, directory, np.random.default_rng(20200309+i))


if __name__ == "__main__":
    output = list(analyze(Path(sys.argv[1]) if sys.argv[1:] else DEFAULT))
    with Path(__file__).with_name("reviews.csv").open(encoding="utf-8", newline="") as file:
        expected = {(r["category"], r["run_kind"], r["outcome"], r["design"]): r
                    for r in csv.DictReader(file) if r["k"] == "2"}
    for r in output:
        for design, key in (("product_year", "matched"), ("pooled", "pooled")):
            ref = expected[r["category"], r["run_kind"], r["outcome"], design]
            assert r[key] == float(ref["difference"]), (r, ref)
    with Path(__file__).with_suffix(".csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(output[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(output)
