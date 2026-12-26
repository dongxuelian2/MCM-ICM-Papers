"""Stream related evidence as UTF-8 JSON Lines. No private cache needed."""
import argparse
import json
import sys
from corpus import DATA, group, table, unique


def records(args):
    sources = unique(table(DATA / "sources.csv"), "source")
    papers = table(DATA / "papers.csv")
    readings = unique(group("readings"))
    views = unique(group("views"))
    comments = group("commentary")
    editions = group("editions")
    for b in group("briefs"):
        problem = b["problem"]
        if not problem.startswith(args.prefix.split("-")[0]) or (args.family and b["family"] != args.family):
            continue
        cases = []
        for p in papers:
            key = p["id"]
            if p["problem"] != problem or not key.startswith(args.prefix):
                continue
            if args.award and p["award"] != args.award:
                continue
            if args.story and readings[key]["story"] != args.story:
                continue
            cases.append(dict(copy=p, reading=readings[key], view=views[key]))
        extras = [e for e in editions if e["id"].startswith(args.prefix) and e["id"][:5] == problem
                  and (not args.story or e["story"] == args.story)
                  and (not args.award or e["award"] == args.award)]
        if not cases and not extras and (args.award or args.story or "-" in args.prefix):
            continue
        notes = [x for x in comments if x["scope"] == problem and
                 (not args.negative or x["polarity"] in ("negative","mixed"))]
        if args.negative and not notes:
            continue
        links = {x["source"] for x in notes+extras}
        for p in [x["copy"] for x in cases] + extras:
            links.update([p["problem_source"], p["result_source"]])
        if not (cases or extras):
            links.update(s for s in sources if s.startswith("problems/"+problem[:4])
                         and problem[4] in s.split("/")[1][4:])
        yield dict(brief=b, manuscripts=cases, separate_versions=extras, commentary=notes,
                   sources=[sources[s] for s in sorted(links)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prefix", nargs="?", default="", help="year, problem or exact case prefix")
    parser.add_argument("--family")
    parser.add_argument("--award")
    parser.add_argument("--story")
    parser.add_argument("--negative", action="store_true", help="Only scopes with criticism or mixed comments")
    sys.stdout.reconfigure(encoding="utf-8")
    for item in records(parser.parse_args()):
        print(json.dumps(item, ensure_ascii=False, separators=(",", ":")))
