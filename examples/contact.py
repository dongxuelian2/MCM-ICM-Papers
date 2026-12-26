"""A route-time audit of 2018A-77845, physical PDF p.18 Table 6.

Elapsed time begins at the left endpoint of the first zone. Assumes uniform
speed along increasing distance. No radio physics or measured track is added.
"""

from pathlib import Path
from xml.sax.saxutils import escape

ZONES = [(2828, 3031), (5656, 6049), (8484, 9055), (11312, 12070)]
SPEED = 41.67


def intervals(zones, speed):
    if speed <= 0 or not zones:
        raise ValueError("Supply a nonempty route and positive speed")
    start = zones[0][0]
    for a, b in zones:
        if b <= a or a < start:
            raise ValueError("Invalid interval or origin")
    if any(a[1] >= b[0] for a, b in zip(zones, zones[1:])):
        raise ValueError("Merge touching or overlapping contact zones first")
    return [((left - start) / speed, (right - start) / speed) for left, right in zones]


def figure(windows):
    durations = [b - a for a, b in windows]
    total, longest = sum(durations), max(durations)
    peak = durations.index(longest)
    gaps = [b[0] - a[1] for a, b in zip(windows, windows[1:])]
    assert abs(total + sum(gaps) - windows[-1][1]) < 1e-8
    print("Hours of contact", [round(x, 2) for x in durations])
    print("Hours between", [round(x, 2) for x in gaps])
    print(f"Total {total:.2f} h, longest {longest:.2f} h")
    left, width, baseline = 60, 920, 198
    scale = width / windows[-1][1]
    ink, teal, faint, gray = "#14293d", "#006f68", "#e1e8eb", "#485d70"
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 392" width="1040" height="392"',
        ' role="img" aria-labelledby="title info">',
        '<title id="title">Four radio contact windows on one clock</title>',
        f'<desc id="info">From first contact to last takes {windows[-1][1]:.2f} hours. '
        f'Total contact is {total:.2f} hours. The longest window lasts {longest:.2f} hours.</desc>',
        '<rect width="1040" height="392" fill="#fff"/>',
        '<g font-family="Arial, Helvetica, sans-serif">',
    ]

    def label(x, y, words, size, color=ink, weight=400, anchor="start"):
        svg.append(f'<text x="{x:.2f}" y="{y}" fill="{color}" font-size="{size}" '
                   f'font-weight="{weight}" text-anchor="{anchor}">{escape(words)}</text>')

    label(left, 42, "2018 A    /    TEAM 77845    /    TABLE 6 REANALYSIS", 15, teal, 700)
    label(left, 86, f"{total:.2f} hours in contact, {longest:.2f} hours at most in one stretch", 27, ink, 700)
    label(left, 118, f"Elapsed hours from first contact at 2,828 km, traveling outward at {SPEED} km/h.", 18, gray)
    svg.append(f'<rect x="{left}" y="{baseline}" width="{width}" height="31" fill="{faint}"/>')
    for i, (a, b) in enumerate(windows):
        x, w = left + scale * a, scale * (b - a)
        color = teal if i == peak else ink
        svg.append(f'<rect x="{x:.2f}" y="{baseline}" width="{w:.2f}" height="31" fill="{color}"/>')
        label(x + w / 2, 182, f"{b - a:.2f} h", 17, color, 700, "middle")
        if i:
            gap = gaps[i - 1]
            label(x - scale * gap / 2, 219, f"Gap {gap:.2f} h", 15, gray, anchor="middle")
    for n in [0, 40, 80, 120, 160, 200, windows[-1][1]]:
        x = left + n * scale
        svg.append(f'<path d="M{x:.2f} 231v8" stroke="{gray}"/>')
        label(x, 261, f"{n:g}" if n == int(n) else f"{n:.2f}", 16, gray, anchor="middle")
    label(left, 311, "Each dark segment is a different distance interval. The longest spans 11,312 to 12,070 km.", 18, ink, 700)
    label(left, 344, "The clock assumes the ship crosses every zone in sequence with no other coverage.", 17, gray)
    label(left, 369, "Times use the reported endpoints and speed. Rounding each duration before adding loses 0.01 h.", 15, gray)
    return "\n".join(svg + ["</g>", "</svg>", ""])


if __name__ == "__main__":
    path = Path(__file__).with_name("contact.svg")
    path.write_text(figure(intervals(ZONES, SPEED)), encoding="utf-8", newline="\n")
