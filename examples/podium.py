"""Two outcome audits for 2025 C plus a placebo for the coaching narrative."""
from collections import Counter
from math import comb, erfc, sqrt
from random import Random
from statistics import mean
from medals import source, save, entries, HERE


def coach(starts,podium):
    """Outcome = any medal record for a given team-sport, not medal volume."""
    rng = Random(202501)
    out = []
    samples = []
    for y in range(2000,2021,4):
        # Keep identical sport labels over four consecutive editions.
        pool = []
        for k,s,t in sorted(starts):
            if t != y or any(not starts[k,s,y+l] for l in (-8,-4,4)):
                continue
            if podium[k,s,y-8] or podium[k,s,y-4]:
                continue
            now = int(podium[k,s,y]>0)
            future = int(podium[k,s,y+4]>0)
            pool.append((now,future))
            samples.append(dict(year=y,code=k,sport=s,breakthrough=now,next_win=future))
        n = len(pool)
        a = sum(u for u,v in pool)
        b = sum(v for u,v in pool if u)
        c = sum(v for u,v in pool if not u)
        out.append(dict(year=y,eligible=n,breakthrough=a,repeat=b,later_only=c,
                        rate=round(a/n,6),follow_hit=round(b/a,6),follow_miss=round(c/(n-a),6)))
    save("medal_placebo.csv",out)
    save("medal_groups.csv",samples)
    print("Conditional screens",out)
    n,a,b,c = (sum(r[key] for r in out) for key in ("eligible","breakthrough","repeat","later_only"))
    print("Aggregate",n,a,b,c,a/n,b/a,c/(n-a))
    # Assign a fictional coaching switch to a random 10% in each edition.
    # Even a randomly assigned label can produce impressive cases ex post.
    sims = []
    for _ in range(2000):
        draws = 0
        for r in out:
            selected = rng.sample(range(r["eligible"]),r["eligible"]//10)
            draws += sum(i<r["breakthrough"] for i in selected)
        sims.append(draws)
    sims.sort()
    print("Expected chance coincidences",sum(r["eligible"]//10*r["rate"] for r in out))
    print("Switch label coincidences",mean(sims),sims[49],sims[1949],
          sum(r["eligible"]//10 for r in out))


def arithmetic():
    # 2517690, Table 9, exactly as printed.
    a,b,c,d = 12,1,4,1
    n = a+b+c+d
    x = n*(a*d-b*c)**2/((a+b)*(c+d)*(a+c)*(b+d))
    probs = [comb(13,i)*comb(5,2-i)/comb(n,2) for i in range(3)]
    print("Pearson statistic, p-value",x,erfc(sqrt(x/2)))
    print("Conditional masses, two-sided Fisher p",probs,sum(v for v in probs if v<=probs[b]))
    # 2521556, Table 3
    mass = [.06,.18,.25,.22,.14,.08,.03,.01,.01,0]
    print("Printed mass, first moment and normalized mean",
          sum(mass),sum(i*q for i,q in enumerate(mass)),sum(i*q for i,q in enumerate(mass))/sum(mass))
    # 2501869, p.11. Disjoint zero and positive groups as described.
    for r,s in [(.413,.224),(.691,.104)]:
        print("Implied exact accuracy",(107*r+85*s)/192)
    print("Candidate forms",Counter(r["count_form"] for r in entries("firsts.tsv")))


def chart():
    data = list(entries("medal_totals.csv"))
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="884" height="361" viewBox="0 0 884 361">',
           '<title>Past medal totals reveal a blind spot in pooled intervals</title>',
           '<desc>Overall coverage of 92 percent drops to 52 percent among teams with ten or '
           'more medals at the last Games. Wider bands raise coverage at substantial cost.</desc>',
           '<rect width="884" height="361" fill="#fbfaf6"/>',
           '<g font-family="Arial,sans-serif" fill="#192d3c">',
           '<text x="26" y="36" font-size="23" font-weight="bold">Which teams pay for a narrow forecast?</text>',
           '<text x="26" y="65" font-size="15">Repeat the previous medal total. Test 1,420 forecasts across seven Games, 2000–2024.</text>',
           '<g font-size="14" font-weight="bold"><text x="26" y="106">Last total</text>',
           '<text x="173" y="106">Covered by the 90% band</text>',
           '<text x="587" y="106">Mean width in medals</text></g>']
    for j,(scale,start,grid) in enumerate([(6.5,173,[50,60,70,80,90,100]),(4.6,587,[0,10,20,30,40])]):
        for tick in grid:
            x=start+scale*(tick-grid[0])
            out.append(f'<path d="M{x} 124V285" stroke="{"#647280" if tick==90 else "#d3d6d9"}" stroke-dasharray="4 2"/>')
            out.append(f'<text x="{x}" y="305" text-anchor="middle" font-size="13">{tick}{"%" if not j else ""}</text>')
    for i,(key,label) in enumerate([("zero","0"),("small","1–9"),("large","10+"),("all","Overall")]):
        y = 142+i*43
        out.append(f'<text x="26" y="{y+5}" font-size="15" font-weight="bold">{label}</text>')
        for m,(k,color) in enumerate([("pooled","#933e15"),("by_size","#00675c")]):
            sample = [r for r in data if r["model"]=="repeat" and r["band"]==k and
                      (key=="all" or r["group"]==key)]
            if not m:
                out.append(f'<text x="94" y="{y+5}" font-size="13">n={len(sample)}</text>')
            rate = mean(int(r["hit"]) for r in sample)*100
            width = mean(float(r["width"]) for r in sample)
            for x,v in [(173+6.5*(rate-50),f"{rate:.1f}%"),(587+4.6*width,f"{width:.1f}")]:
                yy = y-9+18*m
                out.append(f'<circle cx="{x:.2f}" cy="{yy}" r="4.5" fill="{color}"/>')
                out.append(f'<text x="{x+8:.2f}" y="{yy+4}" font-size="13" fill="{color}">{v}</text>')
    out.append('<text x="26" y="341" font-size="15" font-weight="bold" fill="#933e15">Top row per group · one common error band</text>')
    out.append('<text x="440" y="341" font-size="15" font-weight="bold" fill="#00675c">Bottom row · use past errors for that group</text></g></svg>')
    (HERE/"medals.svg").write_text("\n".join(out)+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    *_,starts,podium = source()
    arithmetic()
    coach(starts,podium)
    chart()
