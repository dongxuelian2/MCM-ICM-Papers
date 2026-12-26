"""An original annotated reading of Wimbledon 1701 from the supplied point log."""
from html import escape

from tennis import HERE, data, forecasts, score_forecasts

ink = "#102d37"
teal = "#006960"
rust = "#aa3f21"
muted = "#49636c"
line = "#ccd9d8"


def build():
    rows,y,s = data()
    cases = list(forecasts(rows,y,s,15))
    final = {r["point"]:r for r in cases if r["match"]=="1701"}
    score = next(r for r in score_forecasts(cases) if r["match"]=="1701" and r["method"]=="serve")
    ends = [int(r["point_no"]) for r in rows if r["match_id"].endswith("1701") and r["set_victor"]!="0"]
    svg = ['<svg width="1080" height="805" viewBox="0 0 1080 805" '
           'xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc">',
           '<title id="title">A break of serve need not reverse the rolling lead</title>',
           '<desc id="desc">Final 1701. A false alert on point 296, then a break without '
           'a sign change on point 297. The rolling 15-point advantage stays positive.</desc>']
    def rect(x,y,w,h,c):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')

    def text(x,y,t,n=17,c=ink,weight="normal",anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" font-size="{n}" fill="{c}" font-weight="{weight}" '
                   f'text-anchor="{anchor}" font-family="Arial, sans-serif">{escape(t)}</text>')

    def rule(x,y,u,v,c=line,w=1):
        svg.append(f'<path stroke="{c}" stroke-width="{w}" d="M{x} {y} L{u} {v}" />')

    rect(0,0,1080,805,"white")
    rect(40,35,6,56,teal)
    text(62,49,"WIMBLEDON 2023    /    FINAL 1701    /    A COACH'S VIEW",15,teal,"bold")
    text(61,89,"A warning at 296. A break at 297.",35,ink,"bold")
    text(40,128,"Points won above service expectation in the last 15 points. Positive favors Alcaraz.",19)
    x = lambda k: 76+2.86*k
    v = lambda a: 311-a*23
    last = 0
    for i,end in enumerate(ends,1):
        if i%2:
            rect(x(last),164,x(end)-x(last),274,"#f3f7f6")
        text((x(last)+x(end))/2,184,f"SET {i}",14,muted,"bold","middle")
        rule(x(end),164,x(end),438)
        text(x(end),460,str(end),15,muted,"normal","middle")
        last = end
    for t in [-4,-2,0,2,4]:
        rule(x(0),v(t),x(334),v(t),muted if t==0 else line)
        text(64,v(t)+5,str(t),15,muted,"normal","end")
    rect(x(285),192,x(303)-x(285),232,"#ffebc8")
    path = " ".join(f"{x(k):.1f},{v(r['after']):.1f}" for k,r in final.items())
    svg.append(f'<polyline points="{path}" fill="none" stroke="{teal}" stroke-linejoin="round" stroke-width="2.2"/>')
    text(40,460,"Point",15,muted)
    text(40,507,"The marked stretch in set five",22,ink,"bold")
    text(40,535,"An alert forecasts a change of sign on the next point. A break means the returner won the game.",17,muted)
    for j,t in enumerate(["Point","Alert before","Turn after","Break"]):
        text(40,577+32*j,t,16,muted,"bold" if j==0 else "normal")
    for k in range(285,304):
        u = 178+(k-285)*46
        r = final[k]
        mark = k in [296,297]
        if mark:
            rect(u-21,555,42,129,"#ffebc8")
        text(u,577,str(k),15,ink,"bold" if mark else "normal","middle")
        game = rows[len(rows)-334+k-1]
        assert game["point_no"]==str(k)
        events = [r["p_switch"]>=.5,r["actual"],game["game_victor"] not in ("0",game["server"])]
        for j,yes in enumerate(events):
            text(u,609+32*j,"yes" if yes else "-",15,[rust,teal,ink][j] if yes else muted,
                 "bold" if yes else "normal","middle")
    rule(40,701,1036,701)
    text(40,733,f"{score['calls']} alerts, {score['hits']} hits, {score['false_alarms']} false alarms and "
                f"{score['misses']} missed turns in {score['n']} forecasts.",21,ink,"bold")
    text(40,766,"Source  /  2024 C point log. Round 3 serving rate, 50% alert threshold. Contest illustration.",16,muted)
    svg.append("</svg>")
    (HERE/"court.svg").write_text("\n".join(svg)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    build()
