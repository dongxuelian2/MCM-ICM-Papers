"""Validate the study and rebuild descriptive tables. Uses only Python 3.11+."""
from collections import Counter, defaultdict
from statistics import mean
import re

from corpus import DATA, OUTPUT, group, save, table, unique


def require(test, context):
    if not test:
        raise ValueError(str(context))


def by(rows, field):
    groups = defaultdict(list)
    for r in rows:
        groups[r[field]].append(r)
    return dict(sorted(groups.items()))


def load():
    papers = unique(table(DATA / "papers.csv"))
    sources = unique(table(DATA / "sources.csv"), "source")
    briefs = unique(group("briefs"), "problem")
    readings, views = unique(group("readings")), unique(group("views"))
    sample = unique(table(DATA / "sample.csv"))
    editions, comments = group("editions"), group("commentary")
    require(papers.keys() == readings.keys() == views.keys() == sample.keys(), "Incomplete joins")
    require(len({x["sha256"] for x in papers.values()}) == len(papers), "Repeated PDF")
    roster = {r["problem"]+"-"+r["team"] for r in table(DATA / "roster.csv")}
    require(len(roster) == len(table(DATA / "roster.csv")), "Duplicate roster key")
    for path in DATA.rglob("*.tsv"):
        for i, r in enumerate(table(path), 2):
            require(None not in r and all(v and v.strip() == v for v in r.values()), (path, i))
    for x in [*sources.values(), *papers.values()]:
        require(re.fullmatch("[a-f0-9]{64}", x["sha256"]) and x["url"].startswith("http"), x)
    for x in comments + group("provisional"):
        require(x["scope"] in briefs and x["source"] in sources, x)
        key = x.get("linked_paper", "-")
        require(key == "-" or (key.startswith(x["scope"]+"-") and
                (key in papers or key in unique(editions))), x)
    for x in editions:
        require(x["source"] in sources and x["id"][:5] in briefs, x)
        require(all(int(x["first"]) <= int(i) <= int(x["last"]) for i in x["pages"].split(",")), x)
    for x in [*papers.values(), *editions]:
        require(x["problem_source"] in sources and x["result_source"] in sources, x)
        if x["id"][:4] >= "2004":
            require((x["id"] in roster) == (x["award"] == "Outstanding"), x["id"])
    cases = []
    for key, p in sorted(papers.items()):
        r, v, s = readings[key], views[key], sample[key]
        require(p["problem"]+"-"+p["team"] == key, key)
        require(all(1 <= int(i) <= int(p["pages"]) for i in r["pages"].split(",")), key)
        require(int(v["page"]) <= int(p["pages"]) and v["page"] == s["page"], key)
        require(re.fullmatch(r"[-012][012]{2}", r["scores"]), key)
        require((v["layout"] == "missing") == (v["payoff"] == "-") == (r["scores"][0] == "-"), key)
        require((v["kind"] == "none") == (v["link"] == "-"), key)
        y = key[:4]
        period = "1998-2009" if y < "2010" else "2010-2015" if y < "2016" else (
            "2016-2020" if y < "2021" else "2021-2025")
        row = dict(id=key, year=y, period=period, problem=p["problem"],
                   family=briefs[p["problem"]]["family"], award=p["award"],
                   collection=p["collection"], pages=p["pages"], front_ocr=s["front_ocr"])
        row.update({k:r[k] for k in ("lead", "story", "check", "risk")})
        row.update(zip(("O", "W", "B"), r["scores"]))
        row.update({k:v[k] for k in ("title","layout","payoff","caution","reuse","kind",
                                    "comparison","caption","decode","link")})
        cases.append(row)
    return cases


def distribution(rows):
    for group_by in ["all", "year", "period", "family", "award", "problem"]:
        groups = {"Outstanding": rows} if group_by == "all" else by(rows, group_by)
        for name, subset in groups.items():
            if group_by != "award":
                subset = [x for x in subset if x["award"] == "Outstanding"]
            if not subset:
                continue
            for field in list(rows[0])[9:]:
                counts = Counter(x[field] for x in subset)
                n = len(subset) - counts.pop("-", 0)
                for label, count in sorted(counts.items()):
                    yield dict(group=group_by, value=name, field=field, level=label, count=count,
                               observed=n, missing=len(subset)-n, percent=round(100*count/n, 2))


def contrasts(rows):
    # A pair of indicator variables and the population in which they are defined.
    measures = {
        "Outstanding": ("award", {"Outstanding"}),
        "hook": ("title", {"hook"}),
        "emphasis": ("layout", {"emphasis", "blocks", "display"}),
        "numerical": ("payoff", {"level", "contrast"}),
        "contrast": ("payoff", {"contrast"}),
        "caution": ("caution", {"1"}),
        "boundary": ("story", {"boundary"}),
        "visible_limit": ("B", {"2"}),
        "multi": ("comparison", {"joint", "panels"}),
        "key": ("caption", {"2", "3"}),
        "clear": ("decode", {"2"}),
        "interpret": ("link", {"2", "3"}),
        "specific": ("link", {"3"}),
    }
    def code(row, m):
        field, positive = measures[m]
        return None if row[field] == "-" else int(row[field] in positive)

    for x, y in [("hook","numerical"), ("emphasis","numerical"), ("contrast","caution"),
                 ("boundary","caution"), ("caution","visible_limit"), ("multi","interpret"),
                 ("key","clear"), ("clear","specific"), ("key","interpret")] + [
                     ("Outstanding", k) for k in ["hook","numerical","contrast","caution",
                                                  "visible_limit","clear","specific"]]:
        for test in ("all", "2010-25", "no_2018", "text_front", "Finalist_only"):
            if test == "Finalist_only" and x != "Outstanding":
                continue
            sample = [r for r in rows if (x == "Outstanding" or r["award"] == "Outstanding")
                      and (test != "2010-25" or r["year"] >= "2010")
                      and (test != "no_2018" or r["year"] != "2018")
                      and (test != "text_front" or r["front_ocr"] == "0")
                      and (test != "Finalist_only" or r["award"] in {"Finalist","Outstanding"})
                      and None not in (code(r,x), code(r,y))]

            def cells(block):
                values = [[code(r,y) for r in block if code(r,x) == a] for a in (1,0)]
                if not all(values):
                    return None
                a, b = values
                return (sum(a), len(a), sum(b), len(b), (mean(a)-mean(b))*100)

            crude = cells(sample)
            if not crude:
                continue
            diffs = []
            for problem, block in by(sample, "problem").items():
                counts = cells(block)
                if counts:
                    diffs.append(counts[-1])
                    yield "blocks", dict(x=x, y=y, subset=test, problem=problem,
                        a_yes=counts[0], a_n=counts[1], b_yes=counts[2], b_n=counts[3],
                        gap_pp=round(counts[4], 3))
            leave = [mean(diffs[:j]+diffs[j+1:]) for j in range(len(diffs))] if len(diffs)>1 else []
            yield "contrasts", dict(x=x, y=y, subset=test, a_yes=crude[0], a_n=crude[1],
                b_yes=crude[2], b_n=crude[3], pooled_pp=round(crude[4], 2), problems=len(diffs),
                equal_problem_pp=round(mean(diffs),2) if diffs else "",
                positive=sum(d>0 for d in diffs), tied=diffs.count(0),
                omit_one_min=round(min(leave),2) if leave else "",
                omit_one_max=round(max(leave),2) if leave else "")


def main():
    rows = load()
    save(OUTPUT / "cases.csv", rows)
    save(OUTPUT / "distribution.csv", distribution(rows))
    tables = defaultdict(list)
    for name, r in contrasts(rows):
        tables[name].append(r)
    for name, data in tables.items():
        save(OUTPUT / (name+".csv"), data)
    winners = [r for r in rows if r["award"] == "Outstanding"]
    main_ids = unique(winners)
    other = unique(group("editions"))
    gaps, coverage = [], []
    for problem, block in by(table(DATA/"roster.csv"), "problem").items():
        missing = [r for r in block if problem+"-"+r["team"] not in main_ids]
        for r in missing:
            key = problem+"-"+r["team"]
            gaps.append(dict(id=key, evidence=other.get(key, {}).get("version","roster"),
                             result="results/"+r["result_id"], page=r["pdf_page"]))
        coverage.append(dict(year=problem[:4], problem=problem, roster=len(block),
                             manuscripts=len(block)-len(missing), missing=len(missing)))
    save(OUTPUT/"gaps.csv", gaps)
    save(OUTPUT/"coverage.csv", coverage)
    comments = group("commentary")
    stats = []
    for theme, items in by(comments, "theme").items():
        for polarity, subset in by(items, "polarity").items():
            stats.append(dict(theme=theme, polarity=polarity, entries=len(subset),
                              problems=len(by(subset,"scope")), sources=len(by(subset,"source"))))
    save(OUTPUT/"commentary.csv", stats)
    flags = [r for r in rows if (r["O"] != "2" and r["payoff"] in {"level","contrast"})
             or (r["O"] == "0" and r["payoff"] == "verbal")
             or (r["O"] in {"1","2"} and r["payoff"] == "plan")]
    save(OUTPUT/"review.csv", flags, fields=list(rows[0]))
    print(f"{len(rows)} manuscripts, {len(winners)} Outstanding, {len(gaps)} roster gaps, "
          f"{len(comments)} commentary units, {len(flags)} opening review flags")


if __name__ == "__main__":
    main()
