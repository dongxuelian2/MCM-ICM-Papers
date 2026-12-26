"""Spring 2023 Y. Which listings can carry a regional comparison?"""
from hashlib import sha256
from math import log, expm1, erfc, sqrt
from pathlib import Path
from statistics import mean
import csv

from zipfile import ZipFile
from xml.etree import ElementTree
from collections import defaultdict

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def workbook(path):
    with ZipFile(path) as book:
        ss = ["".join(c.itertext()) for c in ElementTree.fromstring(book.read("xl/sharedStrings.xml"))]
        for i in (1,2):
            sheet = ElementTree.fromstring(book.read(f"xl/worksheets/sheet{i}.xml")).find("{*}sheetData")
            rows = []
            for row in sheet:
                vals = {}
                for c in row:
                    v = c.findtext("{*}v")
                    if v is not None:
                        vals[c.get("r")[0]] = ss[int(v)] if c.get("t")=="s" else v
                if vals:
                    rows.append(vals)
            yield rows


def listings():
    path = ROOT / ".cache/sources/attachment/2023Y.xlsx"
    with (ROOT / "data/sources.csv").open(encoding="utf-8") as f:
        digest = next(r["sha256"] for r in csv.DictReader(f)
                      if r["source"]=="attachment/2023Y")
    assert sha256(path.read_bytes()).hexdigest() == digest
    for name, sheet in zip(["monohull","catamaran"],workbook(path)):
        assert sheet[0]["F"] == "Listing Price (USD)"
        rows = [tuple(r.get(k,"").strip() for k in "ABCDEFG") for r in sheet[1:]]
        assert all(r[3] in {"Europe","USA","Caribbean"} and int(r[5])>0 for r in rows)
        yield name, rows


def pct(a):
    return round(100*expm1(a),3)


def compare(rows, first, second, mode):
    groups = defaultdict(lambda: defaultdict(list))
    n = 0
    for make, variant, length, region, location, price, year in rows:
        if region in (first,second):
            n += 1
            key = {"all":(), "model":(make,variant), "year":(make,variant,year),
                   "length":(make,variant,year,length)}[mode]
            groups[key][region].append(log(int(price)))
    included = 0
    effects = defaultdict(list)
    for key,d in groups.items():
        if len(d)==2:
            included += len(d[first])+len(d[second])
            effects[key[:2]].append(mean(d[first])-mean(d[second]))
    deltas = [mean(g) for g in effects.values()]
    leave = [(sum(deltas)-v)/(len(deltas)-1) for v in deltas] if len(deltas)>1 else []
    return dict(n=n, in_common=included, cells=sum(map(len,effects.values())),
                variants=len(deltas) if mode!="all" else "",
                pct=pct(mean(deltas)),
                above=sum(v>0 for v in deltas) if mode!="all" else "",
                above10=sum(pct(v)>=10 for v in deltas) if mode!="all" else "",
                below10=sum(pct(v)<=-10 for v in deltas) if mode!="all" else "",
                drop_low=pct(min(leave)) if leave else "",
                drop_high=pct(max(leave)) if leave else "")


def contrasts():
    for hull,rows in listings():
        for rule,sample in [("as_is",rows),("distinct",list(dict.fromkeys(rows)))]:
            for first,second in [("USA","Europe"),("Caribbean","Europe"),("USA","Caribbean")]:
                for key in ["all","model","year","length"]:
                    yield dict(hull=hull,rule=rule,region=first,reference=second,match=key,
                               **compare(sample,first,second,key))


def readings():
    for hull, rows in listings():
        print(hull, len(rows),len(set(rows)))
        if hull=="monohull":
            case = [r for r in rows if r[0]=="Jeanneau" and r[1]=="Sun Odyssey 45 DS"
                    and r[6]=="2010"]
            assert len(case)==6
            for place in sorted({r[4] for r in case}):
                prices = [int(r[5]) for r in case if r[4]==place]
                print(place,len(prices),round(mean(prices),2))
    for loss,n in [(145057,9),(166592,11)]:
        print("If root sum of squares",loss,"then RMSE",round(loss/sqrt(n),1))
    print("Smallest one-sided normal tail after rounding t",erfc(3.1035/sqrt(2))/2)


if __name__=="__main__":
    readings()
    results = list(contrasts())
    with (HERE/"boats.csv").open("w",encoding="utf-8",newline="") as f:
        out = csv.DictWriter(f,fieldnames=list(results[0]),lineterminator="\n")
        out.writeheader()
        out.writerows(results)
