"""An independent event study for 2020 C. Write aggregate counts only."""
from collections import defaultdict
import csv
from datetime import datetime
from hashlib import sha256
import html
from math import log1p
from pathlib import Path
import re
from statistics import mean
import sys

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / ".cache/sources/attachment/2020C"
FILES = ("hair_dryer", "microwave", "pacifier")


def source(path):
    with (ROOT / "data/sources.csv").open(encoding="utf-8") as file:
        digest = next(r["sha256"] for r in csv.DictReader(file)
                      if r["source"] == "attachment/2020C/" + path.stem)
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"File does not match the manifest: {path}")
    groups = defaultdict(lambda: defaultdict(list))
    seen = set()
    with path.open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file, delimiter="\t", quoting=csv.QUOTE_NONE):
            assert row["review_id"] not in seen
            seen.add(row["review_id"])
            day = datetime.strptime(row["review_date"], "%m/%d/%Y").date()
            words = re.sub(r"<[^>]*>", " ", html.unescape(row["review_body"])).split()
            groups[row["product_parent"]][day].append((int(row["star_rating"]), len(words)))
    days = sum(len(g) for g in groups.values())
    ties = sum(len(v) > 1 for g in groups.values() for v in g.values())
    print(f"{path.stem}  {len(seen)} reviews  {len(groups)} products  {days} active days  {ties} tied")
    return groups


def spells(groups):
    """On each observable date record all-high and all-low run lengths, then outcomes."""
    end = max(max(g) for g in groups.values())
    for product, records in groups.items():
        days = sorted(records)
        lengths = [0, 0, 0, 0]
        for i, day in enumerate(days):
            scores = [score for score, words in records[day]]
            flags = (min(scores) >= 4, max(scores) <= 2, min(scores) == 5, max(scores) == 1)
            lengths = [old+1 if match else 0 for old, match in zip(lengths, flags)]
            if (end-day).days < 30:
                continue
            again = i+1 < len(days) and (days[i+1]-day).days <= 30
            outcomes = {"another_30d": int(again)}
            if again:
                nxt = records[days[i+1]]
                outcomes["next_high_share"] = mean(s >= 4 for s, w in nxt)
                outcomes["next_log_words"] = mean(log1p(w) for s, w in nxt)
            prior = (day-days[i-1]).days if i else 0
            yield product, day.year, i+1, lengths, prior, outcomes


def contrasts(events, flag, k, outcome):
    """Compare a qualifying end date with all other eligible end dates."""
    totals = [0, 0]
    for design in ("pooled", "product_year", "product_year_pace"):
        table = defaultdict(lambda: [[], []])
        for product, year, count, runs, gap, outcomes in events:
            if count < k or outcome not in outcomes:
                continue
            key = (product, year)
            if design == "pooled":
                key = ("all",)
            if design == "product_year_pace":
                key += (gap <= 7, gap <= 30)
            table[key][int(runs[flag] >= k)].append(outcomes[outcome])
        if design == "pooled":
            totals = [sum(len(a[i]) for a in table.values()) for i in [0, 1]]
        pairs = {key: ab for key, ab in table.items() if all(ab)}
        sums = [0.0, 0.0]
        used = [0, 0]
        weight = 0.0
        diffs = defaultdict(lambda: [0.0, 0.0])
        for key, (control, treated) in pairs.items():
            a, b = len(control), len(treated)
            w = a*b/(a+b)
            weight += w
            for i, group in enumerate((control, treated)):
                used[i] += len(group)
                sums[i] += w*mean(group)
            diffs[key[0]][0] += w*(mean(treated)-mean(control))
            diffs[key[0]][1] += w
        row = dict(design=design, eligible_run=totals[1], eligible_other=totals[0],
                   used_run=used[1], used_other=used[0], strata=len(pairs),
                   products=len(diffs) if design != "pooled" else "",
                   run="", other="", difference="", equal_product="")
        if weight:
            left, right = sums[1]/weight, sums[0]/weight
            row.update(run=round(left, 6), other=round(right, 6), difference=round(left-right, 6))
            if design != "pooled":
                row["equal_product"] = round(mean(d/w for d, w in diffs.values()), 6)
        yield row


def analyze(directory=DEFAULT):
    for name in FILES:
        events = list(spells(source(directory/(name+".tsv"))))
        for flag, kind in enumerate(("high", "low", "five", "one")):
            for k in (2, 3, 5):
                for metric in ("another_30d", "next_high_share", "next_log_words"):
                    for stats in contrasts(events, flag, k, metric):
                        yield dict(category=name, run_kind=kind, k=k, outcome=metric, **stats)


if __name__ == "__main__":
    output = list(analyze(Path(sys.argv[1]) if sys.argv[1:] else DEFAULT))
    with Path(__file__).with_suffix(".csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(output[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(output)
