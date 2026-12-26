"""2011 B, team 9440. Bound geometric coverage and load with integer boxes.

All coordinates are in 1/10,000 mile units until further integer scaling.
The certificate needs no optimizer or geometric library.
"""
from __future__ import annotations
import csv
from math import pi
from pathlib import Path

import numpy as np

U = 10000
R = 40*U
RANGE = 152800
# Physical page 25, Table 5, same order as the paper.
PRINT = [(-383765, 0), (-243880, -230549), (-243880, 230549), (-124503, 0),
         (-36744, -277292), (-39222, 275753), (46059, 0), (145012, 265499),
         (150139, -265499), (292673, -110660), (292673, 110660)]
# Our alternative, paired about the horizontal axis, rounded to tenths.
NEW = [(1000*x, 1000*y) for x,y in
       [(-357,0),(-246,-239),(-246,239),(-109,0),(-38,-278),(-38,278),
        (59,0),(142,269),(142,-269),(306,-119),(306,119)]]
HERE = Path(__file__).resolve().parent


def bounds(sites, depth=17, radius=RANGE, load=False):
    """Partition a closed square. Return lower/upper areas in square miles.

    Test areas of unserved land, or, separately, the nearest-site cell for
    each site. Every decision uses int64 comparisons. Max depth 18 keeps a
    coordinate difference below 820 million. Twice its square fits int64.
    """
    if not 1 <= depth <= 18 or not 0 < radius <= R:
        raise ValueError("Invalid scale")
    scale = 2**max(0, depth-7)
    domain = R*scale
    r2 = (radius*scale)**2
    centers = np.array(sites, dtype=np.int64)*scale
    assert np.max(np.abs(centers)) <= domain
    assert domain % 2**depth == 0
    # Track exact integer multiples of the smallest square.
    counts = np.zeros((2, len(sites) if load else 1), dtype=np.int64)
    h = domain
    todo = np.zeros((1,2),dtype=np.int64)
    visited = 0
    for level in range(depth+1):
        pieces = []
        visited += len(todo)
        weight = 4**(depth-level)
        for start in range(0, len(todo), 15000):
            mid = todo[start:start+15000]
            parts = np.abs(mid)
            possible = (np.maximum(parts-h, 0)**2).sum(1) <= domain**2
            mid, parts = mid[possible], parts[possible]
            inside = ((parts+h)**2).sum(1) <= domain**2
            sep = np.abs(mid[:,None,:]-centers)
            lo = (np.maximum(sep-h, 0)**2).sum(2)
            hi = ((sep+h)**2).sum(2)
            if load:
                # No cell with lower distance above this ceiling can own a point.
                rivals = lo <= hi.min(axis=1)[:,None]
                certain = inside & (rivals.sum(1)==1)
                counts[0] += rivals[certain].sum(0)*weight
                residual = ~certain
                if level == depth:
                    counts[1] += rivals[residual].sum(0)
            else:
                outside_all = lo.min(1) > r2
                certain = inside & outside_all
                counts[0,0] += int(certain.sum())*weight
                # If one disk contains the whole box it cannot hold a miss.
                residual = ~certain & (hi.min(1)>r2)
                if level == depth:
                    counts[1,0] += int(residual.sum())
            pieces.append(mid[residual])
        todo = np.concatenate(pieces)
        if not len(todo) or level == depth:
            break
        h //= 2
        offsets = np.array([[-1,-1],[-1,1],[1,-1],[1,1]], dtype=np.int64)*h
        todo = (todo[:,None,:]+offsets).reshape(-1,2)
    # When counts[1] is zero, no unresolved boxes remain.
    unit_area = (80/2**depth)**2
    return counts.cumsum(axis=0)*unit_area, visited, level


def witness(sites, x, y):
    assert x*x+y*y <= R*R
    dist, i = min(((x-a)**2+(y-b)**2, i+1) for i,(a,b) in enumerate(sites))
    return i, dist, dist**.5/U


def audit():
    records = []
    for name, sites in [("Table 5",PRINT), ("Alternative",NEW)]:
        print(name)
        for xy in [(60000,395000), (400000,0), (59845,395497), (294318,270881)]:
            if sum(x*x for x in xy) <= R**2:
                print(xy, witness(sites, *xy))
        for depth in [12, 15, 17]:
            area, count, level = bounds(sites,depth)
            print("Uncovered", depth, area[:,0], "boxes", count, "last level", level)
            records.append([name, "uncovered", depth, "", "", "", *area[:,0],
                            count,level])
        if name == "Alternative":
            assert area[1,0] == 0
        else:
            assert area[0,0] > 0
        area, count, level = bounds(sites,depth=12,load=True)
        print("Largest cell",area.max(1),"highest mean load",area.max(1)/(1.6*pi))
        assert area[0].sum() <= 1600*pi <= area[1].sum()
        assert area[1].max() < 118*1.6*3.14
        for i, (x,y) in enumerate(sites):
            records.append([name,"nearest cell",12,i+1,x/U,y/U,*area[:,i],count,level])
    # The smallest radius for a fixed layout lies between a witness and
    # the radius at which the entire closed disk is certified covered.
    for sites, low, high, point in [(PRINT,155410,155420,(59845,395497)),
                                    (NEW,152320,152340,(294318,270881))]:
        assert witness(sites, *point)[1] > low**2
        assert bounds(sites,18,high)[0][1,0]==0
        print("Covering radius in miles",low/U, high/U)
    assert witness(PRINT,60000,395000)[1]>RANGE**2
    with (HERE / "repeater.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f,lineterminator="\n")
        writer.writerow(("layout","area_type","depth","site","x_miles","y_miles",
                         "low_sq_miles","high_sq_miles","boxes_checked","last_level"))
        writer.writerows(records)


if __name__ == "__main__":
    audit()
