"""How dependent are the file-level findings in reviews.py on the product universe?"""
from collections import Counter, defaultdict
import csv
from pathlib import Path
import re
from statistics import mean
import sys

from reviews import DEFAULT, FILES, contrasts, source, spells

HERE = Path(__file__).resolve().parent
MARKER = {"hair_dryer": r"dryer", "microwave": r"microwave", "pacifier": r"\bpacifiers?\b"}
TABLE5 = {
    "485572042": "car_seat", "409107492": "mattress", "61825188": "monitor",
    "108369347": "pillow", "32051425": "rocker", "234474039": "wrap",
    "985518895": "pump", "242140507": "jogger", "460235866": "crib_set",
}


def audit(directory=DEFAULT):
    excluded = defaultdict(dict)
    with (HERE / "title_exclusions.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            assert r["product_parent"] not in excluded[r["category"]]
            excluded[r["category"]][r["product_parent"]] = r["reason"]
    assert set(excluded) == set(FILES)
    for category in FILES:
        path = directory / (category + ".tsv")
        groups = source(path)  # Includes complete file hash check.
        mark = {}
        n = Counter()
        with path.open(encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
                product = row["product_parent"]
                hit = bool(re.search(MARKER[category], row["product_title"], re.I))
                # A parent can have multiple titles. Verify marker invariance.
                assert mark.setdefault(product, hit) == hit
                n[product] += 1
        matched = {p for p, hit in mark.items() if hit}
        assert set(excluded[category]) <= matched
        kept = matched.difference(excluded[category])
        if category == "pacifier":
            for p, label in TABLE5.items():
                assert p in groups and not mark[p]
                print(f"2009116 Table 5  {p}  {label}  {n[p]} review(s)")
        end = max(max(g) for g in groups.values())
        for rule, keys in [
            ("file", set(groups)),
            ("marker", matched),
            ("screened", kept),
            ("min10", {p for p, size in n.items() if size >= 10}),
            ("screened_min10", {p for p in kept if n[p] >= 10}),
        ]:
            cohort = {p: g for p, g in groups.items() if p in keys}
            assert max(max(g) for g in cohort.values()) == end
            stars = [[s for day in g.values() for s, _ in day] for g in cohort.values()]
            flat = [s for scores in stars for s in scores]
            row = dict(category=category, rule=rule, parents=len(keys),
                       singletons=sum(n[p] == 1 for p in keys), reviews=len(flat),
                       five_pct=round(100*mean(s == 5 for s in flat), 3),
                       review_mean=round(mean(flat), 4),
                       parent_mean=round(mean(mean(s) for s in stars), 4))
            events = list(spells(cohort))
            for j, kind in enumerate(("high", "low")):
                pooled, within, _ = contrasts(events, j, 2, "another_30d")
                row[kind + "_run"] = pooled["eligible_run"]
                row[kind + "_other"] = pooled["eligible_other"]
                row[kind + "_pooled"] = pooled["difference"]
                row[kind + "_within"] = within["difference"]
                row[kind + "_parents"] = within["products"]
            yield row


if __name__ == "__main__":
    rows = list(audit(Path(sys.argv[1]) if sys.argv[1:] else DEFAULT))
    with Path(__file__).with_suffix(".csv").open("w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
