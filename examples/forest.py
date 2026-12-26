"""Localized arithmetic diagnostics and an illustrative decision exercise."""
import csv
from pathlib import Path


def diagnostics():
    shares = [58.95, 11.20, 11.41, 18.37]
    yield "2202838", "19", "Unallocated if exclusive", 100-sum(shares), "percentage points"
    yield "2202838", "19", "Largest total rounding error to nearest .01", len(shares)*.005, "points"
    yield "2202838", "19", "Entries satisfying printed strict upper bound", sum(x < 10 for x in shares), "of four"
    yield "2202666", "16", "Six-term score", sum([1.939,.7752,.084,.2121,.1304,.927]), "score"
    for tag, x in [("opening",4.1384e13),("body",4.1384e9)]:
        yield "2218144", "1,20,21", "Final divided by "+tag+" baseline", 1.7419e11/x, "ratio"
    yield "2218144", "21", "Ratio of printed Z entries", 17400/4130, "ratio"
    areas = [1874.52,2417.18,2320.72,105.08,2625.82]
    amounts = [488081.46,688584.66,690005.92,31639.62,682030.20]
    yield "2223269", "20", "Sum of area entries", sum(areas), "printed area units"
    yield "2223269", "20", "Sum of volume entries", sum(amounts), "cubic meters"
    yield "2223269", "20", "Volume / area if labels literal", sum(amounts)/sum(areas), "meters"
    yield "2223269", "20", "Volume / area if area in hectares", sum(amounts)/sum(areas)/10000, "meters"
    yield "2220714", "14", "Change relative to no cutting in carbon example", 100*(3.57/3.09-1), "percent"


def choice(w, protect):
    # Synthetic scored plans. They have no empirical relation to the original sites.
    plans = [("leave", 0, 0), ("selective", 4, 1), ("broad", 7, 5)]
    if protect:
        plans = plans[:1]
    values = {p: b-w*d for p,b,d in plans}
    return [p for p,v in values.items() if v == max(values.values())]


if __name__ == "__main__":
    with Path(__file__).with_suffix(".csv").open("w", newline="", encoding="utf-8") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(("id","pages","test","value","unit"))
        for team, pages, metric, x, unit in diagnostics():
            w.writerow(("2022E-"+team,pages,metric,round(x,6),unit))
    for weight in [0, .75, 1, 4, 5]:
        print(weight, choice(weight, False), choice(weight, True))
