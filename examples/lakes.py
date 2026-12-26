"""2024 D. Historical data, a team's target and a deliberately simple comparator."""
import csv
from hashlib import sha256
from math import exp
from pathlib import Path
from statistics import mean
from xml.etree import ElementTree
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
# Team 2417004, physical page 18, Table 5, last column. Centimetres.
TARGET = [7467,7473,7477,7495,7512,7516,7511,7497,7478,7464,7457,7457]


def ontario():
    path = ROOT/".cache/sources/attachment/2024D.xlsx"
    with (ROOT/"data/sources.csv").open(encoding="utf-8") as f:
        digest = next(r["sha256"] for r in csv.DictReader(f) if r["source"]=="attachment/2024D")
    assert sha256(path.read_bytes()).hexdigest()==digest
    with ZipFile(path) as b:
        ss = ["".join(c.itertext()) for c in ElementTree.fromstring(b.read("xl/sharedStrings.xml"))]
        sheet = ElementTree.fromstring(b.read("xl/worksheets/sheet9.xml")).find("{*}sheetData")
    years = {}
    assert "Lake Ontario" in ss[int(sheet[0][0].findtext("{*}v"))]
    for row in sheet:
        v = [c.findtext("{*}v") for c in row]
        if v and v[0] and v[0].isdigit() and 2000<=int(v[0])<=2022:
            assert len(v)==13
            years[int(v[0])] = [round(100*float(a)) for a in v[1:]]
    assert list(years)==list(range(2000,2023))
    return years


def historical(years):
    sets = ["winter"]*2+["spring"]*3+["summer"]*3+["fall"]*3+["winter"]
    for i,t in enumerate(TARGET):
        observed = years[2017][i]
        season = [a for a,s in zip(TARGET,sets) if s==sets[i]]
        earlier = [v[i] for k,v in years.items() if k<2017]
        yield dict(month=i+1,season=sets[i],target_cm=t,history_2017_cm=observed,
                   gap_cm=observed-t,prior_max_cm=max(earlier),
                   above_prior=int(observed>max(earlier)),
                   average_prior_cm=round(mean(earlier),2),
                   average_full_cm=round(mean(v[i] for v in years.values()),2),
                   seasonal_low_cm=min(season),seasonal_high_cm=max(season),
                   inside=int(min(season)<=observed<=max(season)))


def compare(label,x):
    # Apply January's printed shape to every month as an illustration only.
    print(label, "range cm",round(max(x)-min(x),3),
          "mean gap to target cm",round(mean(abs(a-b) for a,b in zip(x,TARGET)),3),
          "mean Jan score",round(mean(exp(-.76*abs(a/100-74.83)) for a in x),4))


if __name__=="__main__":
    years = ontario()
    rows = list(historical(years))
    with (HERE/"lakes.csv").open("w",encoding="utf-8",newline="") as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print("Inside",sum(r["inside"] for r in rows),"above prior",sum(r["above_prior"] for r in rows))
    for label,x in [("2017",years[2017]), ("Table 5",TARGET), ("flat",[7483]*12),
                    ("prior",[mean(v[i] for y,v in years.items() if y<2017) for i in range(12)]),
                    ("all",[mean(v[i] for v in years.values()) for i in range(12)])]:
        compare(label,x)
