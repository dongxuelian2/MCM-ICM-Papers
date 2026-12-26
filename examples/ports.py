"""Two different rankings from 2020A-2017785, Table 3 on PDF page 19."""
from pathlib import Path

DATA = [
    ("Shetland", 42180000, 60288000, 42.9),
    ("Aberdeenshire", 23134000, 51820000, 124.0),
    ("Hebrides", 2657000, 22208000, 735.8),
    ("Dumfries", 494000, 8895798, 1700.8),
]


def contrasts():
    for place, base, projected, printed in DATA:
        percent = 100 * (projected - base) / base
        assert round(percent, 1) == printed
        yield place, base / 1e6, percent, (projected - base) / 1e6


def render():
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 378" '
        'width="1000" height="378" role="img" aria-labelledby="title desc">',
        '<title id="title">Refrigeration and modeled herring revenue</title>',
        '<desc id="desc">Dumfries ranks first in relative gain and last in '
        'additional dollars. Aberdeenshire leads in added revenue.</desc>',
        '<rect width="100%" height="100%" fill="#f6f8f9"/>',
        '<g font-family="Arial, sans-serif" fill="#132d46">',
    ]

    def label(x, y, message, size=17, weight=400, anchor="start"):
        lines.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
                     f'text-anchor="{anchor}">{message}</text>')

    label(25, 40, "A 1,701% gain can still be the smallest in dollars", 26, 700)
    label(25, 68, "Four Scottish ports in the same simulated change from icing to on-board refrigeration")
    label(25, 110, "Location", 16, 700)
    label(223, 110, "Base ($m)", 16, 700, "end")
    label(260, 110, "Gain over base (%)", 16, 700)
    label(650, 110, "Added revenue ($m)", 16, 700)
    for i, (name, base, percent, added) in enumerate(contrasts()):
        y = 145 + 51 * i
        label(25, y+6, name)
        label(223, y+6, f"{base:.3f}", anchor="end")
        for x, value, cap, color, txt in (
            (260, percent, 1800, "#9b4610", f"{percent:,.1f}%"),
            (650, added, 30, "#08776f", f"{added:.2f}"),
        ):
            width = 245 * value / cap
            lines.append(f'<rect x="{x}" y="{y-9}" width="245" height="18" fill="#dfe7ea"/>')
            lines.append(f'<rect x="{x}" y="{y-9}" width="{width:.2f}" height="18" fill="{color}"/>')
            label(x+width+7, y+6, txt, 17, 700)
    label(25, 348, "Source  2020A-2017785, Table 3. Each scale starts at zero. Revenue precedes upgrade costs.", 16)
    lines.append("</g></svg>")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    for place, base, percent, added in contrasts():
        print(f"{place:14} {base:6.3f} {percent:7.1f}% {added:6.3f}")
    Path(__file__).with_suffix(".svg").write_text(render(), encoding="utf-8", newline="\n")
