"""Draw the field check for 2025 D using the verified contest archive."""
import csv
from hashlib import sha256
from statistics import median
from zipfile import ZipFile
from baltimore import HERE, SHA, ZIP, rows


def render():
    assert sha256(ZIP.read_bytes()).hexdigest() == SHA
    with ZipFile(ZIP) as z:
        d = sorted(rows(z,"Bus_Stops"),key=lambda r:(int(r["Stop_Rider"]),int(r["stop_id"])))
    with (HERE/"baltimore_shelters.csv").open(encoding="utf-8") as f:
        outcomes = {r["field"]:r for r in csv.DictReader(f)
                    if r["rule"]=="eq12" and r["budget"]=="25" and r["trim"]=="0"}
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="890" height="390" viewBox="0 0 890 390">',
           '<title>One field changes all 25 shelter choices</title>',
           '<desc>At larger Stop_Rider, median traffic falls. Selecting on boarding counts '
           'instead of the rank-like field leads to entirely different stops.</desc>',
           '<rect width="890" height="390" fill="#fbfaf6"/>',
           '<g font-family="Arial,sans-serif" fill="#192d3c">',
           '<text x="25" y="38" font-size="23" font-weight="bold">Which stops would get a shelter?</text>',
           '<text x="25" y="69" font-size="15">Median traffic by tenth of Stop_Rider</text>',
           '<text x="468" y="69" font-size="15">Recorded boardings at 25 selected stops</text>']
    dec = []
    for j in range(10):
        group = d[j*len(d)//10:(j+1)*len(d)//10]
        value = median(int(r["Rider_Tota"]) for r in group)
        dec.append(value)
    for j,v in enumerate(dec):
        x = 43+37*j
        y = 285-v/max(dec)*155
        out.append(f'<rect x="{x}" y="{y}" width="24" height="{285-y}" fill="#255e78"/>')
        out.append(f'<text x="{x+12}" y="{y-9}" font-size="12" text-anchor="middle">{v:g}</text>')
    out.append('<path d="M32 285H415" stroke="#a5a6a0" fill="none"/>')
    out.append('<text x="39" y="309" font-size="14">Smallest values</text>')
    out.append('<text x="414" y="309" font-size="14" text-anchor="end">Largest values</text>')
    for i,k in enumerate(["Stop_Rider","Rider_Tota","Rider_On"]):
        color = "#973e18" if i==0 else "#03665e"
        n = int(outcomes[k]["board"])
        y = 115+70*i
        px = 280*n/18636
        out += [f'<text x="470" y="{y}" font-size="15" font-weight="bold">{k}</text>',
                f'<path d="M470 {y+20}h280" stroke="#e1e3dd" stroke-width="11"/>',
                f'<path d="M470 {y+20}h{px:.2f}" stroke="{color}" stroke-width="11"/>',
                f'<circle cx="{470+px:.2f}" cy="{y+20}" r="6" fill="{color}"/>',
                f'<text x="824" y="{y+26}" fill="{color}" text-anchor="end" font-size="16" font-weight="bold">{n:,}</text>']
    out += ['<text x="469" y="309" font-size="14">Same rule, different input column</text>',
            '<path d="M25 332H865" stroke="#c1c5c3"/>',
            '<text x="25" y="362" font-size="14">2025 D · 2,654 records. Ranking among 2,295 '
            'unsheltered stops using 2507692, eq. 12. No trimming or clustering.</text></g></svg>']
    (HERE/"shelters.svg").write_text("\n".join(out)+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    render()
