"""Read the eight rendered-page observations and audit selected public claims."""
import csv
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent


def audit():
    for denominator in [.1678,.1778]:
        yield "2314817","1,13,24", f"Relative projected change from {denominator}", 100*(.0885/denominator-1)
    for tag,initial,after in [("crime",22997.1,[23501.7,23476.5,23286.9]),
                              ("accidents",5555.4,[5433.5,5440.1,5484.8])]:
        for k in [2,3]:
            yield "2312411","22,23",f"Mean {tag} change using first {k}",100*(mean(after[:k])/initial-1)
    for name,pair in [("green",(.670809,.69819)),("energy",(.63586,.68516)),("planning",(.660322,.701863))]:
        for side,x in zip(["low","high"],pair):
            yield "2314354","19,20",f"{name} reduction at {side} remaining score",100*(1-x/.719712)


if __name__ == "__main__":
    with (HERE/"flyers.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows)==len(set(r["id"] for r in rows))==8
    print("Place, operating figure, reduction",
          sum(bool(r["place_text"]) for r in rows),
          sum(int(r["lever_number"]) for r in rows),
          sum(int(r["reduction_number"]) for r in rows))
    with (HERE/"flyer_checks.csv").open("w",encoding="utf-8",newline="") as f:
        w = csv.writer(f,lineterminator="\n")
        w.writerow(("id","pages","check","percent"))
        for team,pages,test,x in audit():
            w.writerow(("2023E-"+team,pages,test,round(x,5)))
