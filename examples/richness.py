"""Decision thresholds under alternative readings of printed 2023 A results."""
import csv
import math
from pathlib import Path

# 2300661, pp.10–12, Tables 4–5 and text below Figure 7, in units of 10^4
MIXES = {"AB":2.1257, "AC":2.7259, "AD":1.2740, "BC":-2.8521, "BD":-1.0951,
         "CD":-2.2441, "ABC":5.1470, "ABD":3.6501, "ACD":4.3094,
         "BCD":-.1416, "ABCD":6.987}

# 2303950, p.16, Figure 7, rows for counts 1 through 10
MASS = [946.7,816.2,718.9,647.4,588.5,545.7,511.3,482.2,458.5,431.1]
VAR = [60119.4,30061.8,24348.6,14108.8,11546.3,10504.2,8892.4,7438.2,5607.4,5267.8]
LEFT = [.4714,.4064,.3580,.3224,.2930,.2717,.2546,.2401,.2283,.2146]
RIGHT = [.1720,.1775,.2044,.2235,.2429,.2547,.2816,.3699,.4110,.5813]
SCORE = [.3854,.3192,.2718,.2355,.2164,.2078,.2396,.3890,.4464,.6145]


def normalize(col):
    norm = math.hypot(*col)
    return [x/norm for x in col]


def closeness(x,y):
    # Both columns benefit oriented. An overall sign reversal makes a cost so.
    points = list(zip(x,y))
    low = min(x),min(y)
    high = max(x),max(y)
    return [math.dist(p,low)/(math.dist(p,high)+math.dist(p,low)) for p in points]


def crossing(col, margin=0):
    return next((k for k,v in enumerate(col,1) if v > col[0]+margin),None)


def maxerr(a,b):
    return max(abs(u-v) for u,v in zip(a,b))


def models():
    m = normalize(MASS)
    s = normalize([math.sqrt(v) for v in VAR])
    rev = s[::-1]
    assert maxerr(m,LEFT) < .0001
    assert maxerr(rev,RIGHT) < .0001
    assert maxerr(closeness(m,rev),SCORE) < .00013
    return {"printed":SCORE, "rounded_columns":closeness(LEFT,RIGHT),
            "reversed_sd":closeness(m,rev), "own_sd_cost":closeness(m,[-v for v in s]),
            "own_variance_cost":closeness(m,normalize([-v for v in VAR])),
            "own_cv_cost":closeness(m,normalize([-math.sqrt(v)/x for x,v in zip(MASS,VAR)]))}


def svg(curves):
    width, height = 840, 406
    x = lambda k: 70+67*(k-1)
    y = lambda v: 317-470*(v-.15)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
           '<title>Two ways to reward stable biomass in 2023 A, 2303950</title>',
           '<desc>With the printed scores eight is the first improvement. With each community judged on its own standard deviation, two is the first improvement.</desc>',
           '<rect width="100%" height="100%" fill="#fbfaf6"/>',
           '<g font-family="Arial, sans-serif" fill="#192d3c">',
           '<text x="30" y="34" font-size="22" font-weight="bold">Which community first beats a single species?</text>',
           '<text x="31" y="60" font-size="15">Closeness to high mass and low variability, on a 0–1 scale</text>']
    for t in [.2,.3,.4,.5,.6]:
        out.extend([f'<path d="M70 {y(t)} H673" stroke="#dadbd6"/>',
                    f'<text x="55" y="{y(t)+5}" font-size="14" text-anchor="end">{t:.1f}</text>'])
    for k in range(1,11):
        out.append(f'<text x="{x(k)}" y="338" font-size="14" text-anchor="middle">{k}</text>')
    out.append('<text x="371" y="360" text-anchor="middle" font-size="15">Number of species</text>')
    out.append(f'<path d="M70 {y(SCORE[0])} H673" stroke="#514e40" stroke-dasharray="6 6"/>')
    for name,color,label,dy in [("own_sd_cost","#04695d","Own SD", -4),("printed","#913b15","Printed", 19)]:
        col = curves[name]
        k = crossing(col)
        coords = " ".join(f"{x(i)},{y(v):.2f}" for i,v in enumerate(col,1))
        out.append(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="2.7"/>')
        for i,v in enumerate(col,1):
            out.append(f'<circle cx="{x(i)}" cy="{y(v)}" r="4" fill="{color}"/>')
        out.append(f'<text x="690" y="{y(col[-1])+dy}" fill="{color}" font-weight="bold" font-size="16">{label}</text>')
        out.append(f'<circle cx="{x(k)}" cy="{y(col[k-1])}" r="9" fill="none" stroke="{color}" stroke-width="2"/>')
        out.append(f'<text x="{x(k)-2}" y="{y(col[k-1])-18}" fill="{color}" text-anchor="middle" font-weight="bold" font-size="16">First at {k}</text>')
    out.append('<text x="30" y="390" font-size="14">2303950, Figure 7 and our recalculation. Both endpoints coincide to plotting precision.</text></g></svg>')
    return "\n".join(out)+"\n"


if __name__ == "__main__":
    for n in [2,3,4]:
        rows = [x for k,x in MIXES.items() if len(k)==n]
        print(n, sum(x>0 for x in rows), len(rows), round(sum(rows)/len(rows),5), min(rows))
    assert all((x > 0)==("A" in k) for k,x in MIXES.items())
    curves = models()
    for name,col in curves.items():
        print(name,crossing(col),crossing(col,.01),maxerr(col,SCORE))
    with Path(__file__).with_suffix(".csv").open("w",newline="",encoding="utf-8") as f:
        w = csv.writer(f,lineterminator="\n")
        w.writerow(["id","species","mass","variance","printed_mass","printed_stability",*curves])
        for i in range(10):
            w.writerow(["2023A-2303950",i+1,MASS[i],VAR[i],LEFT[i],RIGHT[i],
                        *(round(col[i],7) for col in curves.values())])
    Path(__file__).with_suffix(".svg").write_text(svg(curves),encoding="utf-8",newline="\n")
