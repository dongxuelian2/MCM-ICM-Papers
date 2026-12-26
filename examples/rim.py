"""One counterexample at two scales. Run after repeater.py."""
from math import sqrt
from repeater import PRINT, U, RANGE, HERE, witness


def render():
    cream, ink, teal, rust = "#fbfaf6", "#132e40", "#086c66", "#b34019"
    buf = ['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="582" viewBox="0 0 980 582">',
           '<title>A full map can hide a narrow coverage gap</title>',
           '<desc>Eleven service circles look sufficient at whole-disk scale. At (6, 39.5) '
           'the nearest center is 15.491 miles away, beyond its 15.28 mile range.</desc>',
           f'<rect width="980" height="582" fill="{cream}"/>',
           f'<g font-family="Arial, sans-serif" fill="{ink}">']

    def note(x, y, label, size=15, color=ink, weight="normal", anchor="start"):
        buf.append(f'<text x="{x}" y="{y}" font-weight="{weight}" text-anchor="{anchor}" '
                   f'fill="{color}" font-size="{size}">{label}</text>')

    def line(path, color=ink, width=1, fill="none"):
        buf.append(f'<path d="{path}" stroke="{color}" stroke-width="{width}" fill="{fill}"/>')

    note(28,39,"Can all eleven circles reach every point?",27,weight="bold")
    note(28,67,"2011 B     /     Team 9440, Table 5     /     Our reconstruction in miles")
    line("M28 85H952","#bac6c3")
    note(28,115,"Whole service area",18,weight="bold")
    note(494,115,"Near the northern rim",18,weight="bold")
    px, py, s = 217, 304, 3.35
    buf.append(f'<circle cx="{px}" cy="{py}" r="{s*40}" fill="#e3efed"/>')
    for i,(u,v) in enumerate(PRINT,1):
        x, y = px+s*u/U, py-s*v/U
        buf.extend([f'<circle cx="{x}" cy="{y}" r="{s*RANGE/U}" fill="none" stroke="{teal}"/>',
                    f'<circle cx="{x}" cy="{y}" r="3.3" fill="{teal}"/>'])
        if i in (6,8):
            note(round(x+(-15 if i==6 else 8),2),round(y-3,2),i,14,teal,"bold")
    buf.append(f'<circle cx="{px}" cy="{py}" r="{s*40}" fill="none" stroke="{ink}" stroke-width="2"/>')
    buf.append(f'<circle cx="{px+6*s}" cy="{py-39.5*s}" r="10" fill="none" stroke="{rust}" stroke-width="3"/>')
    line("M249 169L451 146H483",rust)
    left, top, width, height = 494, 135, 452, 310
    X = lambda x: left+(x-5.2)*width/1.6
    Y = lambda y: top+(40-y)*width/1.6
    xx = [5.2+i/200 for i in range(321)]
    rim = [sqrt(1600-x*x) for x in xx]
    def edge(x):
        return max(b/U+sqrt((RANGE/U)**2-(x-a/U)**2) for a,b in (PRINT[5],PRINT[7]))
    def curve(values):
        return "M"+"L".join(f"{X(x):.2f},{Y(y):.2f}" for x,y in zip(xx,values))
    def area(values):
        return curve(values)+f"L{left+width},{top+height}H{left}Z"
    line(area(rim),"none",0,"#f6b592")
    inside = [min(y,edge(x)) for x,y in zip(xx,rim)]
    line(area(inside),"none",0,"#cfe8e2")
    line(curve(rim),ink,2.5)
    line(curve(inside),teal,2)
    line(f"M{left},{top}h{width}v{height}h-{width}Z","#bac6c3")
    note(722,174,"Outside the disk",15,anchor="middle")
    note(532,399,"Site 6 in range",15,teal,"bold")
    note(783,399,"Site 8 in range",15,teal,"bold")
    note(515,211,"Unserved",15,"#8c280c","bold")
    line("M590 208L680 267",rust,1.5)
    buf.append(f'<circle cx="{X(6)}" cy="{Y(39.5)}" r="5" fill="{ink}" stroke="white" stroke-width="2"/>')
    line("M726 278L795 311H811",ink,1.4)
    note(817,318,"(6, 39.5)",15,weight="bold")
    line("M28 475H952","#bac6c3")
    d = witness(PRINT,60000,395000)[2]
    note(28,508,f"Nearest site at the marked point     {d:.3f} mi",18,weight="bold")
    note(494,508,f"Service radius     {RANGE/U:.2f} mi",18,weight="bold")
    note(28,544,"A point inside the disk is out of reach. Moving the sites can close the gap without adding a twelfth.",16)
    buf.append("</g></svg>")
    (HERE/"rim.svg").write_text("\n".join(buf)+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    render()
