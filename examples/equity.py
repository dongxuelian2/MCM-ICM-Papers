"""What follows from each layer of two printed 2022 F models?"""
import csv
from pathlib import Path

# 2204803 pp.13,15,16,18. Each letter represents a probability row, in order.
A = [.15568,.25402,.10114,.15807,.06324,.03681,.03437,.04799,.02395,
     .01481,.06775,.00372,.00645,.00599,.02603]
ROWS = {
    "a": (.7,.3,0,0,0),
    "b": (.3,.7,0,0,0),
    "c": (0,.3,.7,0,0),
    "d": (0,.7,.3,0,0),
    "e": (0,0,0,.7,.3),
    "f": (0,0,0,.3,.7),
}
R = ["abcbcccabbeeccc", "bbcacccdcceeccc", "bbcbcccccceeccc", "bbcccccbbbffccc"]
B = [[.234,.462,.233,.050,.021], [.237,.571,.192,.050,.021],
     [.202,.474,.253,.050,.021], [.149,.477,.302,.021,.050]]
IM = [2.332, 2.312, 2.003, 1.708]
SCORES = [5,2,1,-2,-5]


def dot(a,b):
    assert len(a) == len(b)
    return sum(x*y for x,y in zip(a,b))


def multiply(r, weights=A):
    return [dot(weights, col) for col in zip(*(ROWS[t] for t in r))]


def allocation_test():
    # Minimize total weight moved, while retaining nonnegative entries and sum.
    impact = [[dot(ROWS[t],SCORES) for t in r] for r in R]
    public = [x-y for x,y in zip(*impact[:2])]
    private = [x-y for x,y in zip(*impact[2:])]
    slope = [p-g for p,g in zip(private,public)]
    take = slope.index(max(slope))
    give = slope.index(min(slope))
    margin = dot(slope,A)
    delta = margin/(slope[take]-slope[give])
    assert 0 < delta < A[take]
    for gap in [public, private]:
        # Both signed differences stay positive throughout this neighborhood.
        assert dot(gap,A) > (max(gap)-min(gap))*delta
    for moved in [0, delta, .004]:
        w = A.copy()
        w[take] -= moved
        w[give] += moved
        assert min(w) >= 0 and abs(sum(w)-sum(A)) < 1e-12
        yield (take+1,give+1,moved,dot(public,w),dot(private,w))


def diagnostics():
    for i, (r,b,value) in enumerate(zip(R,B,IM), 1):
        vec = multiply(r)
        assert abs(sum(A)-sum(vec)) < 1e-10
        yield "2204803", f"IM{i}", "printed impact", value
        yield "2204803", f"IM{i}", "printed B sum", sum(b)
        yield "2204803", f"IM{i}", "impact from printed B", dot(b,SCORES)
        yield "2204803", f"IM{i}", "impact from A and R", dot(vec,SCORES)
        yield "2204803", f"IM{i}", "largest component discrepancy", max(abs(x-y) for x,y in zip(vec,b))
    for label,values in [("reported",IM), ("B",[dot(b,SCORES) for b in B]),
                         ("A and R",[dot(multiply(r),SCORES) for r in R])]:
        a,b,c,d = values
        yield "2204803", label, "public signed gap", a-b
        yield "2204803", label, "private signed gap", c-d
        yield "2204803", label, "private minus public absolute gap", abs(c-d)-abs(a-b)
    for i,j,moved,g,p in allocation_test():
        yield "2204803", f"move {moved:.9f} from {i} to {j}", "private minus public absolute gap", abs(p)-abs(g)
    # 2220722 pp.11,22. Apply the printed formula literally to the two fitted powers.
    for a,value in [(.7165,.7265),(.8941,.8531)]:
        area = .5 - 1/(1+a)
        yield "2220722", f"a={a}", "printed GE", value
        yield "2220722", f"a={a}", "power at x=0.5", .5**a
        yield "2220722", f"a={a}", "signed area", area
        yield "2220722", f"a={a}", "GE by p.11 formula", 1-area/2


if __name__ == "__main__":
    with Path(__file__).with_suffix(".csv").open("w", newline="", encoding="utf-8") as f:
        out = csv.writer(f,lineterminator="\n")
        out.writerow(["id","case","quantity","value"])
        for team,case,quantity,value in diagnostics():
            out.writerow(["2022F-"+team,case,quantity,round(value,7)])
