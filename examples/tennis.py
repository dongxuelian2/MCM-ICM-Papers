"""2024 C. Timing, units of observation and a coach's objection. Python 3.11+, NumPy."""
from collections import defaultdict, Counter
import csv
from hashlib import sha256
from math import sqrt, erfc
from pathlib import Path
from statistics import mean

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
B = 4999
SEED = 20241701


def source(s):
    path = ROOT / f".cache/sources/{s}.csv"
    with (ROOT/"data/sources.csv").open(encoding="utf-8") as f:
        digest = next(r["sha256"] for r in csv.DictReader(f) if r["source"]==s)
    assert sha256(path.read_bytes()).hexdigest()==digest
    with path.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def save(name, rows):
    rows = list(rows)
    with (HERE/(name+".csv")).open("w",encoding="utf-8",newline="") as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:round(float(v),7) if isinstance(v,(float,np.floating)) else v
                        for k,v in row.items()})


def group(rows, *keys):
    d = defaultdict(list)
    for i,r in enumerate(rows):
        d[tuple(r[k] for k in keys)].append(i)
    return list(d.values())


def data():
    rows = source("attachment/2024C")
    print("Dictionary",next(r["explanation"] for r in source("attachment/2024C/dictionary")
                            if r["variables"]=="point_no"))
    assert len(rows)==7284
    for m in group(rows,"match_id"):
        assert [int(rows[i]["point_no"]) for i in m]==list(range(1,len(m)+1))
    assert all(r["server"] in ("1","2") and r["point_victor"] in ("1","2") for r in rows)
    # A 1 always means that player 1 served or won.
    y = np.array([r["point_victor"]=="1" for r in rows],dtype=np.int8)
    s = np.array([r["server"]=="1" for r in rows],dtype=np.int8)
    print("Checks for 1701",[(r["point_no"],r["set_no"],r["game_no"],r["game_victor"])
                              for r in rows if r["match_id"].endswith("1701")
                              and r["point_no"] in ["68","296","297"]])
    return rows,y,s


def runs(x):
    n = len(x)
    m = int(x.sum())
    r = 1+int((x[1:]!=x[:-1]).sum())
    extra = 2*m*(n-m)/n
    var = extra*(extra-1)/(n-1)
    if var<=0:
        return n,m,r,None,None
    z = (r-1-extra)/sqrt(var)
    return n,m,r,z,erfc(abs(z)/sqrt(2))


def scales(rows,y):
    for label,keys in [
        ("file",()), ("match",("match_id",)), ("set",("match_id","set_no")),
        ("game",("match_id","set_no","game_no")),("match_server",("match_id","server")),
    ]:
        tests = [runs(y[ix]) for ix in group(rows,*keys)]
        ps = [t[-1] for t in tests if t[-1] is not None]
        yield dict(scope=label,groups=len(tests),defined=len(ps),p_below_10pct=sum(p<.10 for p in ps),
                   p_below_5pct=sum(p<.05 for p in ps),raw_runs=sum(t[2] for t in tests),
                   min_z=min(t[3] for t in tests if t[3] is not None),
                   max_z=max(t[3] for t in tests if t[3] is not None),min_p=f"{min(ps):.8g}")


def legal_groups(rows,y,s):
    """Exchangeable subsets given every game length, server and winner. Freeze tiebreaks."""
    result = []
    for ix in group(rows,"match_id","set_no","game_no"):
        if rows[ix[0]]["game_no"]=="13":
            assert len(set(s[ix]))==2
            continue
        assert len(set(s[ix]))==1
        assert rows[ix[-1]]["point_victor"]==rows[ix[-1]]["game_victor"]
        if len(ix)<=6:
            assert (y[ix[:-1]]==y[ix[-1]]).sum()==3
            if len(ix)>4:
                result.append(ix[:-1])  # winner has three in the prefix
        else:
            assert len(ix)>=8 and len(ix)%2==0
            assert y[ix[:6]].sum()==3 and y[ix[-1]]==y[ix[-2]]
            result.append(ix[:6])
            for t in range(6,len(ix)-2,2):
                assert y[ix[t]]!=y[ix[t+1]]
                result.append(ix[t:t+2])
    return result


def shuffled(y,blocks,draws,rng):
    # Equal-length blocks can be permuted in one call. Axis -1 is shuffled for
    # each independent row and block. Unlisted positions remain unchanged.
    z = np.tile(y,(draws,1))
    for ix in blocks:
        z[:,ix] = rng.permuted(z[:,ix],axis=-1)
    return z


def diagnostics(z,server,same,starts):
    # Rejoin every synthetic sequence in original match order. Omit 30 seams.
    follow = z[:,1:]==z[:,:-1]
    total = len(starts)+(~follow[:,same]).sum(axis=1)
    same_server = same & (server[1:]==server[:-1])
    repeat = follow[:,same_server].mean(axis=1)
    # Unconditional clustering in adjacent four-point windows.
    four = follow[:,2:] & follow[:,1:-1] & follow[:,:-2]
    all_same = four[:,same[2:] & same[1:-1] & same[:-2]].sum(axis=1)
    return {"runs":total,"repeat_same_server":repeat,"windows_of_four":all_same}


def nulls(rows,y,s):
    starts = np.array([v[0] for v in group(rows,"match_id")])
    same = np.ones(len(y)-1,bool)
    same[starts[1:]-1] = False
    obs = diagnostics(y[None,:],s,same,starts)
    for j,(label,subsets) in enumerate([
        ("all",group(rows)), ("match",group(rows,"match_id")),
        ("match_server",group(rows,"match_id","server")),
        ("set_server",group(rows,"match_id","set_no","server")),
        ("legal_game",legal_groups(rows,y,s)),
    ]):
        rng = np.random.default_rng(SEED+j)
        by_size = defaultdict(list)
        for ix in subsets:
            by_size[len(ix)].append(ix)
        blocks = [np.array(v) for v in by_size.values()]
        trials = defaultdict(list)
        for b in range(0,B,100):
            z = shuffled(y,blocks,min(100,B-b),rng)
            for key,v in diagnostics(z,s,same,starts).items():
                trials[key].extend(v)
        for key,orig in obs.items():
            a = np.array(trials[key])
            statistic = orig[0]
            extreme = int((a<=statistic).sum() if key=="runs" else (a>=statistic).sum())
            lo,hi = np.quantile(a,[.025,.975],method="nearest")
            yield dict(null=label,stat=key,observed=statistic,mean=a.mean(),low=lo,high=hi,
                       tail="lower" if key=="runs" else "upper",draws=B,extreme=extreme,
                       p=(extreme+1)/(B+1))


def after_win(rows,y,s):
    match = np.array([r["match_id"] for r in rows])
    for a in [1,0]:
        for serving in [True,False]:
            eligible = (s==a)==serving
            base = (y[eligible]==a).mean()
            for method in ["adjacent","same_server","previous_in_subseries"]:
                # For the last definition, consider the previous point for the
                # same server even when a return game lies between observations.
                idx = np.flatnonzero(eligible) if method=="previous_in_subseries" else np.arange(len(y))
                now,prev = idx[1:],idx[:-1]
                mask = (match[now]==match[prev]) & eligible[now] & (y[prev]==a)
                if method=="same_server":
                    mask &= s[prev]==s[now]
                rate = (y[now[mask]]==a).mean()
                yield dict(player=2-a,serving=int(serving),method=method,all_points=sum(eligible),
                           overall=base,after_wins=mask.sum(),after=rate,gap_pp=100*(rate-base))


def legal_exact(rows,y):
    """PGF of the total number of runs, conditional on game lengths and winners.

    The final bit of each game is fixed, so the comparison across a boundary
    belongs entirely to the following game. Count legal prefixes exactly and
    convolve in float64. Keep the tiebreak traces fixed as in legal_groups.
    """
    from itertools import combinations,product
    dist = np.ones(1)
    observed = 0
    previous,match = None,None
    for ix in group(rows,"match_id","set_no","game_no"):
        g = rows[ix[0]]
        if g["match_id"]!=match:
            previous,match = None,g["match_id"]
        w = int(y[ix[-1]])
        seq = tuple(int(y[i]) for i in ix)

        def score(bits):
            return int(previous!=bits[0])+sum(a!=b for a,b in zip(bits,bits[1:]))

        observed += score(seq)
        if g["game_no"]=="13" or len(seq)==4:
            counts = Counter([score(seq)])
        else:
            pre = min(6,len(seq)-1)
            counts = Counter()
            for wins in combinations(range(pre),3):
                head = tuple(w if j in wins else 1-w for j in range(pre))
                if pre<6:
                    counts[score(head+(w,))] += 1
                    continue
                for pairs in product([0,1],repeat=(len(seq)-8)//2):
                    mid = tuple(b for p in pairs for b in [p,1-p])
                    counts[score(head+mid+(w,w))] += 1
        assert counts[score(seq)]
        previous = w
        part = np.bincount(list(counts),weights=list(counts.values()))
        dist = np.convolve(dist,part/part.sum())
    assert abs(dist.sum()-1)<1e-10
    return dict(observed=observed,mean=dist@np.arange(len(dist)),lower_tail=dist[:observed+1].sum(),
                mass_at_observed=dist[observed])


def prior_models(rows,y,s):
    # Estimate from round 3 only. All later rounds are held out by match.
    training = np.array([r["match_id"].split("-")[-1][1]=="3" for r in rows])
    previous_won = np.roll(y,1)==s
    ok = training & np.array([r["point_no"]!="1" for r in rows])
    w = y==s
    q = w[training].mean()
    q_by = [w[ok & (previous_won==flag)].mean() for flag in [False,True]]
    return training,q,q_by


def forecasts(rows,y,s,width):
    """Forecast a sign reversal on the next point from the prior trailing window."""
    training,q,q_by = prior_models(rows,y,s)
    for ix in group(rows,"match_id"):
        mid = rows[ix[0]]["match_id"][-4:]
        for t in ix[width:]:
            past = y[t-width:t]
            exp = np.where(s[t-width:t],q,1-q)
            current = past.sum()-exp.sum()
            keep = past[1:].sum()-exp[1:].sum()
            p = q if s[t] else 1-q
            qh = q_by[int(s[t]==y[t-1])]
            ph = qh if s[t] else 1-qh
            a = keep-p
            b = keep+1-p
            assert min(abs(current),abs(a),abs(b))>1e-8
            # Compute the probability of a switch before reading this point.
            flip0,flip1 = int(a*current<0),int(b*current<0)
            base = p*flip1+(1-p)*flip0
            with_history = ph*flip1+(1-ph)*flip0
            observed = (flip0,flip1)[y[t]]
            yield dict(match=mid,train=int(training[t]),width=width,
                       point=int(rows[t]["point_no"]),before=current,after=(a,b)[y[t]],
                       y=int(y[t]),p1=p,p1_history=ph,possible=int(flip1!=flip0),
                       actual=observed,p_switch=base,p_switch_history=with_history)


def score_forecasts(cases):
    for width in sorted(set(r["width"] for r in cases)):
        pool = [r for r in cases if r["width"]==width]
        train = [r for r in pool if r["train"]]
        test = [r for r in pool if not r["train"]]
        constant = mean(r["actual"] for r in train)
        for match in ["all"]+sorted(set(r["match"] for r in test)):
            sample = [r for r in test if match=="all" or r["match"]==match]
            for method,key in [("no_turn",None),("prevalence",None),
                               ("serve","p_switch"),("serve_prev","p_switch_history")]:
                def predict(r):
                    if key:
                        return r[key]
                    return constant if method=="prevalence" else 0.
                y = [r["actual"] for r in sample]
                p = [predict(r) for r in sample]
                calls = sum(q>=.5 for q in p)
                hits = sum(v for v,q in zip(y,p) if q>=.5)
                yield dict(match=match,width=width,method=method,n=len(y),turns=sum(y),
                           uncertain=sum(r["possible"] for r in sample),calls=calls,hits=hits,
                           false_alarms=calls-hits,misses=sum(y)-hits,
                           accuracy=mean(int(v==(q>=.5)) for v,q in zip(y,p)),
                           brier=mean((v-q)**2 for v,q in zip(y,p)),
                           point_brier=mean((r["y"]-r["p1_history" if method=="serve_prev" else "p1"])**2
                                            for r in sample) if key else "")


def definitions(rows,y,s):
    training,q,_ = prior_models(rows,y,s)
    for width in [9,15,21]:
        reference = {ix[i] for ix in group(rows,"match_id") if not training[ix[0]]
                     for i in range(width,len(ix))
                     if sum(y[ix[i-width:i]]-np.where(s[ix[i-width:i]],q,1-q))*
                     sum(y[ix[i-width+1:i+1]]-np.where(s[ix[i-width+1:i+1]],q,1-q))<0}
        for rate in [q-.01,q,q+.01]:
            for deadband in [0.,.01,.25,.5]:
                marks = set()
                for ix in group(rows,"match_id"):
                    if training[ix[0]]:
                        continue
                    delta = np.where(s[ix],rate,1-rate)
                    series = np.convolve(y[ix]-delta,np.ones(width),mode="valid")
                    # Retain leader inside the neutral zone. Start without a leader.
                    last = 0
                    for i,d in zip(ix[width-1:],series):
                        side = (1 if d>deadband else -1 if d< -deadband else last)
                        if last and side!=last:
                            marks.add(i)
                        last = side
                if rate==q and deadband==0:  # cross-check against the two-window rule
                    assert marks==reference
                yield dict(width=width,rate=rate,neutral=deadband,turns=len(marks),
                           same_point=len(marks & reference),lost=len(reference-marks),
                           added=len(marks-reference))


def ambiguity(test):
    for width in [9,15,21]:
        sample = [r for r in test if r["width"]==width and not r["train"]]
        yield dict(width=width,turns=sum(r["actual"] for r in sample),
                   near_zero=sum(bool(r["actual"]) and min(abs(r["before"]),abs(r["after"]))<.01
                                 for r in sample),
                   must_change=sum(r["p_switch"]==1 for r in sample),
                   cannot_change=sum(r["p_switch"]==0 for r in sample))


if __name__=="__main__":
    rows,y,s = data()
    save("tennis_scales",scales(rows,y))
    save("tennis_after",after_win(rows,y,s))
    save("tennis_null",nulls(rows,y,s))
    save("tennis_exact",[legal_exact(rows,y)])
    train,q,q_by = prior_models(rows,y,s)
    print("Training points, server, conditional on previous loss and win",train.sum(),q,q_by)
    cases = [r for width in [9,15,21] for r in forecasts(rows,y,s,width)]
    save("tennis_forecasts",score_forecasts(cases))
    save("tennis_definitions",definitions(rows,y,s))
    save("tennis_ambiguity",ambiguity(cases))
