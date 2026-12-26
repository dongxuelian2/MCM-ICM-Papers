"""Original counterexamples for 2020 B. The nine durations are from 2007698 p.13."""
from math import prod
from pathlib import Path

DURATION = (163, 209, 163, 147, 150, 90, 88, 34, 33)
NODES = range(len(DURATION))
OFFSETS = (-0.004, -0.016)


def remaining(t):
    """Two hypothetical loss schedules, in percent at integer minutes."""
    return max(0, 100 - t), max(0, 100 - min(t, 20) / 2 - 2 * max(0, t - 20))


def fits(t):
    # The displayed water-to-sand ratios equal 0.02 + 0.03*t at the nine nodes.
    p = sum(y * prod((t-j)/(i-j) for j in NODES if j != i)
            for i, y in enumerate(DURATION))
    v = prod(t-j for j in NODES)
    return tuple(p + v * (-0.006 * (t-4) + c) for c in OFFSETS)


def draw():
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 400" '
        'width="900" height="400" role="img" aria-labelledby="title desc">',
        '<title id="title">Two fits through the same nine values</title>',
        '<desc id="desc">Both degree-ten curves pass through all the displayed '
        'data but have peaks around 0.031 and 0.055 water per sand.</desc>',
        '<rect width="100%" height="100%" fill="#f9fafb"/>',
        '<g font-family="Arial, sans-serif" font-size="16" fill="#172a40">',
        '<text x="28" y="35" font-size="23" font-weight="bold">'
        'The best tested ratio is clear. The peak between tests is not.</text>',
        '<text x="28" y="66">Duration in simulation steps</text>',
    ]
    for value in range(0, 251, 50):
        y = 330-value
        lines.append(f'<path d="M76 {y} H853" stroke="#d2dbe2"/>')
        lines.append(f'<text x="64" y="{y+6}" text-anchor="end">{value}</text>')
    for i in NODES:
        lines.append(f'<text x="{76+97*i}" y="356" text-anchor="middle">'
                     f'{.02+.03*i:.2f}</text>')
    for j, color in enumerate(("#9b4610", "#155ea0")):
        points = [f"{76+97*i/100:.1f},{330-fits(i/100)[j]:.1f}" for i in range(801)]
        dash = 'stroke-dasharray="6 4"' if j else ""
        lines.append(f'<polyline points="{" ".join(points)}" stroke="{color}" '
                     f'stroke-width="2.5" fill="none" {dash}/>')
        y = 116 + 29*j
        lines.append(f'<path d="M540 {y} h48" stroke="{color}" stroke-width="3" {dash}/>')
        lines.append(f'<text x="600" y="{y+5}">Curve {j+1}   c = {OFFSETS[j]}</text>')
    for i, d in enumerate(DURATION):
        lines.append(f'<circle cx="{76+97*i}" cy="{330-d}" r="5"/>')
    lines.append('<text x="464" y="386" text-anchor="middle">Water per unit sand</text>')
    lines.append('</g></svg>')
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    print("At 20 minutes", remaining(20))
    print("First at or below 50%", [next(t for t in range(101)
          if remaining(t)[j] <= 50) for j in (0, 1)])
    assert all(fits(i) == (d, d) for i, d in enumerate(DURATION))
    grid = [(i/1000, fits(i/1000)) for i in range(8001)]
    for j in (0, 1):
        t, values = max(grid, key=lambda row: row[1][j])
        print(f"Curve {j+1}: {.02+.03*t:.5f}, duration {values[j]:.2f}")
        assert min(row[1][j] for row in grid) > 0
    Path(__file__).with_suffix(".svg").write_text(draw(), encoding="utf-8", newline="\n")
