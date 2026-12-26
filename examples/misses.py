"""Illustrative probability bookkeeping. Contest exercise only."""
import csv
from math import isclose
from pathlib import Path


def experiment(start_a, detection, switch, passes):
    """Unconditional masses still undiscovered in boxes A and B."""
    a,b = start_a,1-start_a
    total = naive = 0.
    for t,chosen in enumerate(passes,1):
        before = a+b
        hit = detection*(a if chosen=="A" else b)
        rate = hit/before if before else 0
        naive += rate
        total += hit
        if chosen=="A":
            a -= hit
        elif chosen=="B":
            b -= hit
        else:
            raise ValueError(chosen)
        assert min(a,b)>=0 and isclose(total+a+b,1)
        yield dict(program=passes,start_a=start_a,detection=detection,switch=switch,
                   time=t,choice=chosen,prior_unresolved=before,conditional=rate,first_hit=hit,
                   cumulative=total,unresolved=a+b,wrong_sum=naive,
                   posterior_a=a/(a+b) if a+b else "")
        # A fraction switches boxes between observations, in either direction.
        a,b = (1-switch)*a+switch*b,(1-switch)*b+switch*a


def all_rows():
    for p in [.6,.8]:
        for d in [1.,.5]:
            for s in [0,.2]:
                for seq in ["AAA","ABA","AAB","ABB"]:
                    rows = list(experiment(p,d,s,seq))
                    assert all(l["cumulative"]<=r["cumulative"] for l,r in zip(rows,rows[1:]))
                    for row in rows:
                        yield {k:(round(v,6) if type(v)==float else v) for k,v in row.items()}


if __name__=="__main__":
    rows = list(all_rows())
    with Path(__file__).with_suffix(".csv").open("w",encoding="utf-8",newline="") as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    for row in rows:
        if row["start_a"]==.6 and row["program"]=="ABA" and row["detection"]==.5:
            print(*row.values())
