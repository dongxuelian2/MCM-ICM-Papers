"""2025 D. Perturb the data choices behind a network planning story."""
import csv
import hashlib
import io
import re
from collections import Counter, defaultdict
from math import atan2, acos, cos, hypot, radians, sin
from pathlib import Path
from statistics import correlation, median, quantiles
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ZIP = HERE.parent/".cache/sources/attachment/2025D.zip"
SHA = "f36e0150f266cc548e66c7cc9e367b8c1937c11d4f7b6709940c243ce270fba8"

# Team 2504188, PDF pp.15–17. Coordinate order here is longitude, latitude.
X0,X1,Y0,Y1 = -76.617382,-76.584337,39.207759,39.23756
NEW = [(-76.605466,39.232),(-76.594134,39.220),(-76.592677,39.22711),
       (-76.590588,39.23373),(-76.585844,39.2345)]
R = 6371000


def rows(z,name):
    with z.open("2025_Problem_D_Data/"+name+".csv") as b:
        yield from csv.DictReader(io.TextIOWrapper(b,encoding="utf-8-sig",newline=""))


def output(file,data):
    with (HERE/file).open("w",encoding="utf-8",newline="") as f:
        w = csv.DictWriter(f,fieldnames=list(data[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(data)


def rank_vector(nums):
    counts = Counter(nums)
    ranks,idx = {},0
    for v in sorted(counts):
        ranks[v] = idx+(1+counts[v])/2
        idx += counts[v]
    return [ranks[v] for v in nums]


def shelters(stops):
    # 2507692, pp.13–16, equations 10, 12, 13. Reconstruct rankings
    # on the supplied rows. Do not infer later construction decisions.
    for r in stops:
        for k in ["Rider_On","Rider_Off","Rider_Tota","Stop_Rider","stop_id"]:
            r[k] = int(r[k])
    ranked = [s["Stop_Rider"] for s in stops]
    counts = [s["Rider_Tota"] for s in stops]
    print("Stop data",len(stops),Counter(s["Shelter"] for s in stops))
    print("Spearman",correlation(rank_vector(ranked),rank_vector(counts)))
    print("On + off vs total",Counter(s["Rider_On"]+s["Rider_Off"]-s["Rider_Tota"] for s in stops))
    out = []
    for field in ["Stop_Rider","Rider_Tota","Rider_On"]:
        for trimmed in (False,True):
            col = [r[field] for r in stops]
            q1,_,q3 = quantiles(col,method="inclusive")
            gap = 1.5*(q3-q1)
            sample = [s for s in stops if not trimmed or q1-gap<=s[field]<=q3+gap]
            candidates = [s for s in sample if s["Shelter"]=="No"]
            lo,hi = min(s[field] for s in sample),max(s[field] for s in sample)
            def close(r,k,c):
                # Compute the denominator outside the sort below.
                return abs(float(r[k])-c)
            dx = max(close(r,"X",-76.619) for r in sample)
            dy = max(close(r,"Y",39.29) for r in sample)
            for rule in ("eq12","eq13"):
                def score(r):
                    a = .6*(r[field]-lo)/(hi-lo)
                    if rule=="eq12":
                        return a+.4
                    return a+.2*(1-close(r,"X",-76.619)/dx)+.2*(1-close(r,"Y",39.29)/dy)
                order = sorted(candidates,key=lambda s:(-score(s),s["stop_id"]))
                for n in (10,25,50,100):
                    chosen = order[:n]
                    out.append(dict(field=field,trim=int(trimmed),rule=rule,eligible=len(candidates),
                                    budget=n,board=sum(r["Rider_On"] for r in chosen),
                                    total=sum(r["Rider_Tota"] for r in chosen),
                                    median_total=median(r["Rider_Tota"] for r in chosen),
                                    ids=" ".join(str(r["stop_id"]) for r in chosen)))
    for r in out:
        ids = set(r["ids"].split())
        def comparable(field):
            return next(a for a in out if a["field"]==field and
                        all(a[k]==r[k] for k in ("budget","trim","rule")))
        for name in ("Stop_Rider","Rider_Tota","Rider_On"):
            r["overlap_"+name] = len(ids.intersection(comparable(name)["ids"].split()))
        if r["budget"]==25:
            print(*(v for k,v in r.items() if k!="ids"))
    output("baltimore_shelters.csv",out)


def floor_at(x):
    return max(Y0,-.90186*x-29.860591)


def inside(x,y):
    return X0<=x<=X1 and floor_at(x)<=y<=Y1


def fraction(points,radius,n):
    """Longitude quadrature of spherical caps clipped to the printed triangle."""
    area = covered = 0.
    threshold = cos(radius/R)
    stops = [(x,sin(radians(y)),cos(radians(y))) for x,y in points]
    for i in range(n):
        x = X0+(X1-X0)*(i+.5)/n
        low = radians(floor_at(x))
        high = radians(Y1)
        if low>=high:
            continue
        area += sin(high)-sin(low)
        pieces = []
        for lon,a,b in stops:
            # Angular condition a sin(y) + c cos(y) >= cos(radius/R).
            c = b*cos(radians(x-lon))
            norm = hypot(a,c)
            if norm<threshold:
                continue
            root,half = atan2(a,c),acos(min(1,threshold/norm))
            left,right = max(low,root-half),min(high,root+half)
            if left<right:
                pieces.append((left,right))
        end = low
        for left,right in sorted(pieces):
            left = max(left,end)
            if right>left:
                covered += sin(right)-sin(left)
                end = right
    return covered/area


def coverage(stops):
    nearby = [(float(s["X"]),float(s["Y"])) for s in stops
              if X0-.01 < float(s["X"]) < X1+.01 and Y0-.01 < float(s["Y"]) < Y1+.01]
    within = [s for s in nearby if inside(*s)]
    assert all(inside(*p) for p in NEW)
    out = []
    for policy,pts in [("inside",within),("nearby",nearby)]:
        for r in (200,250,300,350,400,500):
            for n in ((1024,4096) if r==300 else (1024,)):
                a,b = fraction(pts,r,n),fraction(pts+NEW,r,n)
                assert a<=b<=1
                row = dict(policy=policy,stops=len(pts),radius_m=r,strips=n,
                           baseline=round(a,7),expanded=round(b,7),gain_pp=round(100*(b-a),6))
                print(*row.values())
                out.append(row)
    output("baltimore_area.csv",out)
    return within


def simulate(within):
    """Independent numerical check. Sample uniformly on the sphere in the wedge."""
    import numpy as np
    rng = np.random.default_rng(4188)
    x = rng.uniform(X0,X1,400000)
    y = np.degrees(np.arcsin(rng.uniform(sin(radians(Y0)),sin(radians(Y1)),len(x))))
    take = y>=-.90186*x-29.860591
    x,y = np.radians(x[take]),np.radians(y[take])
    cos_y = np.cos(y)
    def covered(points):
        use = np.zeros(len(x), dtype=bool)
        for a,b in points:
            h = np.sin((y-radians(b))*.5)**2
            h += cos_y*cos(radians(b))*np.sin((x-radians(a))*.5)**2
            use |= h<=sin(300/(2*R))**2
        return use
    before = covered(within)
    after = before | covered(NEW)
    print("Independent sample",len(x),before.mean(),after.mean())
    assert abs(before.mean()-.67987)<.005 and abs(after.mean()-.88743)<.005


def roads(z):
    # 2519935, pp.1,5–6. Counts are of rows in edges_all, including reverse links.
    by_raw = defaultdict(set)
    by_single = defaultdict(set)
    named_component = set()
    blank = Counter()
    edges = 0
    large = Counter()
    for r in rows(z,"edges_all"):
        edges += 1
        ids = tuple(re.findall(r"\d+",r["osmid"]))
        if len(ids)>=3:
            large["named" if r["name"] else "unnamed"] += 1
        if r["name"].strip():
            by_raw[ids].add(r["name"])
            named_component.update(ids)
            if len(ids)==1:
                by_single[ids[0]].add(r["name"])
        else:
            blank[ids] += 1
    total = sum(blank.values())
    lookup = sum(n for key,n in blank.items() if len(by_raw.get(key,()))==1)
    any_key = sum(n for ids,n in blank.items() if any(k in by_single for k in ids))
    component = sum(n for ids,n in blank.items() if any(k in named_component for k in ids))
    rows_out = [dict(edges=edges,missing_names=total,three_or_more=sum(large.values()),
                     named_three_or_more=large["named"],blank_three_or_more=large["unnamed"],
                     unique_full_id_match=lookup,any_single_id_match=any_key,
                     any_component_match=component,
                     distinct_named_id_tuples=len(by_raw),
                     ambiguous_named_id_tuples=sum(len(v)>1 for v in by_raw.values()))]
    print(rows_out)
    output("baltimore_edges.csv",rows_out)


if __name__ == "__main__":
    assert hashlib.sha256(ZIP.read_bytes()).hexdigest()==SHA
    with ZipFile(ZIP) as archive:
        points = list(rows(archive,"Bus_Stops"))
        shelters(points)
        simulate(coverage(points))
        roads(archive)
