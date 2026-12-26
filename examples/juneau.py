"""Test the handoff between five-year series and the Juneau council memo."""
import csv
from pathlib import Path

# 2504448, Table 3 (PDF p.15) followed by Figure 11 (p.16).
# Last advertising entry is inferred by subtraction. Percentages as printed.
YEARS = [
    (153.7, 4.2, 14.0, .029, .882, 38, 17, 28, 17),
    (154.8, 4.2, 14.1, .076, .893, 51, 17, 26, 6),
    (152.2, 5.0, 16.6, .123, .832, 60, 18, 19, 3),
    (158.3, 4.0, 13.8, .170, .899, 29, 25, 41, 5),
    (168.3, 3.2, 11.71, .181, .917, 29, 41, 30, 0),
]


def audit():
    with Path(__file__).with_suffix(".csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        categories = ["environment","infrastructure","subsidy","advertising"]
        w.writerow(["year","visitors","rate_pct","receipts_m","index","satisfaction",
                    *[k+"_pct" for k in categories], *[k+"_m" for k in categories]])
        for t, (n,tax,m,env,sat,*shares) in enumerate(YEARS, 1):
            assert sum(shares) == 100
            w.writerow([t, round(n*10000), tax,m,env,sat,*shares, *[round(m*x/100,5) for x in shares]])
    for j,name in enumerate(["visitors","tax","receipts","index","satisfaction"]):
        values = [v[j] for v in YEARS]
        print(name, "years of decline", [i+2 for i,(a,b) in enumerate(zip(values,values[1:])) if a>b],
              "end to end", round(values[-1]-values[0],4))
    # 2505199. An equal-spend illustration. Gross local revenue in the prompt
    # is a scale reference only. The taxable base is not supplied here.
    for base in (375e6/1.6e6,500,1000):
        n = 12000
        a, b = n*(.08*base+15), n*(80+15)
        print("Base",base,"ad valorem",a,"flat",b,"difference",b-a,"unassigned",a*.10)
    # 2501687. Does rounding preserve feasibility for identical ships?
    for load in (2700,2800,2900):
        print("Ship load",load, "whole ships under 13993 vs 14000",13993//load,14000//load)
    # 2517929. Shortfall identities from p.18, with a hypothetical revenue of 75.
    w = 6.5
    for c1,c2 in ((1,1),(3,2)):
        road,capacity = 75*w/(1+w)/c1, 75/(1+w)/c2
        assert abs(c1*road+c2*capacity-75)<1e-8
        print("Road and capacity increments",road,capacity,"costs",c1*road,c2*capacity)


if __name__ == "__main__":
    audit()
