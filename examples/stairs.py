"""An observational equivalence test and arithmetic audits for 2025 A."""
import csv
from collections import Counter
from pathlib import Path
from random import Random

WIDTH, DEPTH = 61, 21


def history(paired, compressed):
    """Integer positions. One time slot is a single crossing opportunity."""
    rng = Random(2501909)
    for i in range(400):
        for lane in (0, 1):
            t = 2*i + (0 if paired else lane)
            if not compressed:
                t *= 10
            x = 15 + 30*lane + round(rng.triangular(-6, 6))
            y = 10 + round(rng.triangular(-4, 4))
            yield t, x, y


def surface(steps, extra=0):
    """Uncalibrated additive wear, optionally with an extra cost per paired step."""
    occupancy = Counter(t for t, _, _ in steps)
    z = Counter()
    for t, x, y in steps:
        weight = 1 + extra*(occupancy[t] - 1)
        for dx in range(-5, 6):
            for dy in range(-6, 7):
                z[x + dx, y + dy] += weight*(6-abs(dx))*(7-abs(dy))
    assert all(0 <= x < WIDTH and 0 <= y < DEPTH for x, y in z)
    return [z[x,y] for y in range(DEPTH) for x in range(WIDTH)]


def diagram(profile):
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="840" height="365" viewBox="0 0 840 365">',
           '<title>Two histories leave the same two paths</title>',
           '<desc>In each time slot two people cross together or a single person crosses '
           'in alternating lanes. Both transverse profiles coincide exactly.</desc>',
           '<rect width="840" height="365" fill="#fbfaf6"/>',
           '<g font-family="Arial,sans-serif" fill="#192d3c">',
           '<text x="28" y="37" font-weight="bold" font-size="22">Can wear tell us who walked together?</text>',
           '<text x="28" y="68" font-size="15">First eight time slots of each sequence</text>',
           '<text x="425" y="68" font-size="15">Depth summed along the tread, arbitrary units</text>']
    for j, (rule, color) in enumerate([("Two at once", "#893816"), ("One at a time", "#03665e")]):
        y = 108 + j*109
        out.append(f'<text x="28" y="{y}" fill="{color}" font-size="16" font-weight="bold">{rule}</text>')
        for i, lane in enumerate(["Left", "Right"]):
            top = y + 25 + i*26
            out.append(f'<text x="28" y="{top+5}" font-size="14">{lane}</text>')
            for t in range(8):
                fill = color if t % 2 == i*j else "#e1e2dd"
                out.append(f'<circle cx="{98+t*36}" cy="{top}" r="7" fill="{fill}"/>')
    for t in range(8):
        out.append(f'<text x="{98+t*36}" y="300" text-anchor="middle" font-size="13">{t+1}</text>')
    coords = " ".join(f"{424+6*x},{282-158*v/max(profile):.2f}" for x,v in enumerate(profile))
    out.append('<path d="M424 96V282H784" stroke="#a8afb4" fill="none"/>')
    for color, thick, dash in [("#893816", 6, "none"), ("#e8e8e1", 3.8, "none"),
                               ("#03665e", 2.5, "6 4")]:
        out.append(f'<polyline points="{coords}" stroke="{color}" stroke-width="{thick}" '
                   f'stroke-dasharray="{dash}" fill="none"/>')
    out += ['<text x="604" y="104" font-size="15" text-anchor="middle">Both curves coincide</text>',
            '<text x="424" y="306" font-size="14">Left edge</text>',
            '<text x="784" y="306" font-size="14" text-anchor="end">Right edge</text>',
            '<text x="28" y="344" font-size="15">800 simulated crossings in each history. '
            'Maximum difference over all 1,281 surface cells = 0.</text></g></svg>']
    return "\n".join(out)+"\n"


def run():
    rows = []
    same = None
    for paired in (True, False):
        for compressed in (True, False):
            steps = list(history(paired, compressed))
            z = surface(steps)
            if same is None:
                same = z
            assert z == same and len(steps) == 800
            assert sum(z) == 800*36*49
            ts = Counter(t for t, x, y in steps)
            for extra in (0, .25):
                zz = surface(steps, extra)
                diff = max(abs(a-b) for a,b in zip(zz, same))
                rows.append([int(paired), int(compressed), len(ts), max(ts)+1,
                             max(ts.values()), extra, sum(zz), diff])
    profile = [sum(same[x::WIDTH]) for x in range(WIDTH)]
    with Path(__file__).with_suffix(".csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["paired", "compressed", "occupied_slots", "elapsed_slots", "max_users",
                    "extra_per_companion", "total_wear", "max_cell_difference_from_additive"])
        w.writerows(rows)
    Path(__file__).with_suffix(".svg").write_text(diagram(profile), encoding="utf-8", newline="\n")
    # 2500836, eq. 3, change only the duration.
    print("Daily rate after changing exposure", 1175*654/312.5)
    # 2501567, p.22. Stress and Young's modulus converted to pascals.
    print("Energy density (MPa)", (34300**2/(2*30e9))/1e6)
    print("Literal substitution", (1.96e-3/.1)**2 * 1e-5 * 34.3)
    print("Reported ratio and constant-strain ratio", 1.1e-4/2.3e-6, 2**5)
    # 2501909. Independent Bernoulli trials would give the exact equal-tailed interval.
    a,b = 0.,1.
    for _ in range(60):
        m = (a+b)/2
        if 6*m**5*(1-m)+m**6 < .025:
            a = m
        else:
            b = m
    print("Five of six", 5/6, b, .975**(1/6))
    print("All successes needed for a lower limit above .95",
          next(n for n in range(1,100) if .025**(1/n) > .95))


if __name__ == "__main__":
    run()
