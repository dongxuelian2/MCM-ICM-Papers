"""Draw the reported ranges with confidence labels and their page numbers."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def chart():
    with (HERE/"intervals.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    groups = sorted({r["id"] for r in rows},
                    key=lambda i: float(next(r for r in rows if r["id"]==i)["lower"]))
    rows.sort(key=lambda r: groups.index(r["id"]))
    assert len(groups) == 12
    assert abs(float(next(r["lower"] for r in rows if r["id"].endswith("348")))-20367*(1-.0201569)) < 1e-5
    left, right = 260, 843
    def x(n):
        return left+float(n)*(right-left)/45000
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="976" height="639" viewBox="0 0 976 639">',
           '<title>2023 C. Report volumes for March 1 as given by twelve Outstanding papers</title>',
           '<desc>Fourteen ranges. Two pairs of intervals from the same teams are linked. Labels and meanings differ across teams.</desc>',
           '<rect width="100%" height="100%" fill="#fffdf8"/>',
           '<g font-family="Arial, sans-serif" fill="#152f3c">',
           '<text x="26" y="36" font-weight="bold" font-size="24">How many reports on March 1?</text>',
           '<text x="26" y="62" font-size="15">2023 C  /  Twelve Outstanding submissions. These ranges answer different statistical questions.</text>']
    for a,b in [(26,"TEAM"),(112,"PDF"),(158,"PASSAGE"),(864,"LEVEL")]:
        out.append(f'<text x="{a}" y="98" font-weight="bold" font-size="13">{b}</text>')
    for mark in [0,10000,20000,30000,40000]:
        pos = x(mark)
        out += [f'<text x="{pos}" y="98" font-size="14" text-anchor="middle">{mark:,}</text>',
                f'<path d="M{pos} 106 V560" stroke="#d3d6d4"/>']
    for i,r in enumerate(rows):
        y = 124+i*32
        a,b = x(r["lower"]),x(r["upper"])
        repeated = i>0 and rows[i-1]["id"]==r["id"]
        col = "#a14216" if repeated else "#006863"
        if repeated:
            out.append(f'<path d="M92 {y-29} v29 h11" stroke="{col}" fill="none" stroke-width="1.7"/>')
        else:
            out.append(f'<text x="26" y="{y+5}" font-size="16" font-weight="bold">{r["id"][-7:]}</text>')
        label = r["level"]+"%" if r["level"] else "—"
        out += [f'<text x="120" y="{y+5}" text-anchor="middle" font-size="15">{r["pages"]}</text>',
                f'<text x="158" y="{y+5}" font-size="15" fill="{col}">{r["version"]}</text>',
                f'<path d="M{a} {y} H{b}" stroke="{col}" stroke-width="4"/>',
                f'<text x="868" y="{y+5}" font-size="15">{label}</text>']
        for p in (a,b):
            out.append(f'<circle cx="{p}" cy="{y}" r="4.8" fill="{col}"/>')
    out += ['<path d="M26 565 H940" stroke="#bfc5c2"/>',
            '<text x="26" y="590" font-size="15">Bent connectors mark a second passage for the same team. A dash indicates no level assigned here.</text>',
            '<text x="26" y="614" font-size="15">2307946 uses March 1 in the opening and March 31 in the body. See intervals.csv for exact endpoints.</text>',
            '</g></svg>']
    return "\n".join(out)+"\n"


if __name__ == "__main__":
    (HERE/"ranges.svg").write_text(chart(),encoding="utf-8",newline="\n")
