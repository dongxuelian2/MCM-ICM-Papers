"""Audit the 2025 C first-medal question and perform rolling one-Games-ahead tests."""
import csv
import hashlib
import io
import math
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
ZIP = HERE.parent/".cache/sources/attachment/2025C.zip"
HASH = "7aa96d640cc7f47ffc9bd5ba30631498949d63aec4942b7642d49b33af176a99"
ALIASES = {"LIB":"LBN", "ROT":"EOR"}
PRINTED = {"NGA":"NGR", "PRY":"PAR"}  # 2516178. Also show unrecognized codes.
START = 1988
TEST = 2000


def entries(file):
    with (HERE/file).open(encoding="utf-8-sig") as f:
        yield from csv.DictReader(f,delimiter="\t" if file.endswith(".tsv") else ",")


def save(name, rows):
    with (HERE/name).open("w",encoding="utf-8",newline="") as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def source():
    """Read members in memory. No athlete names are saved."""
    assert hashlib.sha256(ZIP.read_bytes()).hexdigest() == HASH
    keys = {r["counts_label"]:r["key"] for r in entries("medal_keys.csv")}
    medals = defaultdict(Counter)
    field, raw, awarded = defaultdict(Counter), defaultdict(set), defaultdict(set)
    starts, podium = Counter(), Counter()
    with zipfile.ZipFile(ZIP) as z:
        def rows(k):
            with z.open("2025_Problem_C_Data/summerOly_"+k+".csv") as f:
                yield from csv.DictReader(io.TextIOWrapper(f,encoding="utf-8-sig",newline=""))
        for r in rows("medal_counts"):
            k,y = keys[r["NOC"].strip()],int(r["Year"])
            assert not medals[y][k]
            medals[y][k] = int(r["Total"])
            assert medals[y][k] == sum(int(r[c]) for c in ["Gold","Silver","Bronze"])
        for r in rows("athletes"):
            k,y = r["NOC"],int(r["Year"])
            if y not in medals:  # 1906* is outside the counts sheet.
                continue
            raw[y].add(k)
            if r["Medal"] != "No medal":
                awarded[y].add(k)
            k = ALIASES.get(k,k)
            field[y][k] += 1
            match = (k, r["Sport"].strip(), y)
            starts[match] += 1
            if r["Medal"] != "No medal":
                podium[match] += 1
        firstline = z.read("2025_Problem_C_Data/summerOly_programs.csv").splitlines()[0]
        print("Last recorded program", firstline.split(b",")[-1].decode())
    return medals, field, raw, awarded, starts, podium


def eligibility(medals,field,raw,awarded):
    ever = set().union(*awarded.values())
    merged = {ALIASES.get(k,k) for k in ever}
    totals = set().union(*(set(d) for d in medals.values()))
    for name,cohort in [("raw",raw[2024]-ever), ("merged",set(field[2024])-merged),
                        ("medal table",set(field[2024])-totals)]:
        print(name, len(cohort), "only here",sorted(cohort-(set(field[2024])-totals)),
              "only in ledger",sorted(set(field[2024])-totals-cohort))
    out = []
    for r in entries("firsts.tsv"):
        for k in r["candidates"].split():
            key = PRINTED.get(k,k)
            years = [y for y in medals if medals[y][key]>0]
            apps = [y for y in field if field[y][key]]
            out.append(dict(id=r["id"],code=k,interpreted=key,
                            last_appearance=max(apps,default=""),first_medal=min(years,default=""),
                            raw_code_in_2024=int(k in raw[2024]),
                            raw_athlete_medal=int(k in ever),merged_athlete_medal=int(key in merged),
                            totals_medal=int(key in totals),
                            in_fixed_field_risk_set=int(key in field[2024] and not years),
                            prompt_target="gold" if r["count_form"]=="gold" else "any"))
    save("medal_candidates.csv",out)
    print("Rows", len(out), "codes",len({r["code"] for r in out}))
    for r in out:
        if not r["in_fixed_field_risk_set"]:
            print(r["id"],r["code"],r["first_medal"],r["last_appearance"])
    return out


def distribution(ps):
    """Count distribution for independent Bernoulli trials with unequal chances."""
    mass = [1.]
    for p in ps:
        mass = [a*(1-p)+b*p for a,b in zip(mass+[0.],[0.]+mass)]
    assert math.isclose(sum(mass),1.)
    assert math.isclose(sum(i*q for i,q in enumerate(mass)),sum(ps),abs_tol=1e-9)
    return mass


def quantile(mass,p):
    total = 0.
    for k,v in enumerate(mass):
        total += v
        if total>=p:
            return k
    return len(mass)-1


def interval(resid,level=.90):
    # Two-sided absolute residual band from earlier forecasts.
    k = math.ceil((len(resid)+1)*level)
    return sorted(map(abs,resid))[min(k,len(resid))-1]


def rolling(medals,field):
    years = sorted(medals)
    past, err = [], defaultdict(list)
    scores, risks, counts, hists = [], [], [], []
    for i,y in enumerate(years):
        if y < START:
            continue
        prev,older = years[i-1],years[i-2]
        known = set().union(*(set(medals[t]) for t in years[:i]))
        pool = sorted(set(field[prev])-known)
        wins = set(medals[y])-known
        # Counts are athlete-event rows at the preceding Games.
        batch = [(k,1+(field[prev][k]>5)+(field[prev][k]>15),int(k in wins)) for k in pool]
        ys = [v for k,g,v in batch]
        if y>=TEST:
            for method in ("zeros","constant","size"):
                ps = []
                for k,g,v in batch:
                    donors = [u for _,b,u in past if method!="size" or g==b]
                    p = 0. if method=="zeros" else (sum(donors)+1)/(len(donors)+2)
                    ps.append(p)
                    if method=="size":
                        risks.append(dict(year=y,code=k,previous_entries=field[prev][k],
                                          size_class=g,donor_count=len(donors),first_win=v,
                                          probability=round(p,7)))
                mass = distribution(ps)
                lo,hi = quantile(mass,.05),quantile(mass,.95)
                mode = max(range(len(mass)),key=mass.__getitem__)
                scores.append(dict(year=y,model=method,pool=len(pool),within=sum(ys),
                                   extra=" ".join(sorted(wins-set(pool))),total=len(wins),
                                   expected=round(sum(ps),5),mode=mode,p_mode=round(mass[mode],6),
                                   lower90=lo,upper90=hi,hit=int(lo<=sum(ys)<=hi),
                                   correct_at_half=sum(int(p>=.5)==v for p,v in zip(ps,ys)),
                                   true_positive=sum(p>=.5 and v for p,v in zip(ps,ys)),
                                   brier=round(mean((p-v)**2 for p,v in zip(ps,ys)),7)))
                for n,prob in enumerate(mass):
                    if prob>=1e-9:
                        hists.append(dict(year=y,model=method,count=n,mass=round(prob,10)))
        past.extend(batch)
        pending = []
        for k in sorted(field[prev]):
            prior, actual = medals[prev][k],medals[y][k]
            group = "zero" if prior==0 else ("small" if prior<10 else "large")
            for method,guess in (("repeat",prior),("two",.5*(prior+medals[older][k]))):
                pending.append((method,group,actual-guess))
                if y<TEST:
                    continue
                for split in ("pooled","by_size"):
                    residuals = err[method,group if split=="by_size" else "*"]
                    width = interval(residuals)
                    lo,hi = max(0,math.ceil(guess-width)), math.floor(guess+width)
                    counts.append(dict(year=y,code=k,group=group,model=method,band=split,prior=prior,
                                       actual=actual,forecast=guess,lower=lo,upper=hi,hit=int(lo<=actual<=hi),
                                       error=abs(actual-guess),width=hi-lo))
        for method,group,e in pending:
            err[method,group].append(e)
            err[method,"*"].append(e)
    for file,data in [("medal_backtest",scores),("medal_risk",risks),("medal_mass",hists),
                      ("medal_totals",counts)]:
        save(file+".csv",data)
    for method in ("zeros","constant","size"):
        sub = [r for r in scores if r["model"]==method]
        n = sum(r["pool"] for r in sub)
        print(method,n,sum(r["within"] for r in sub),sum(r["total"] for r in sub),
              sum(r["correct_at_half"] for r in sub)/n, sum(r["true_positive"] for r in sub),
              sum(r["pool"]*r["brier"] for r in sub)/n,
              mean(abs(r["within"]-r["expected"]) for r in sub),sum(r["hit"] for r in sub))
    for method in ("repeat","two"):
        for split in ("pooled","by_size"):
            for group in ("all","zero","small","large"):
                sub = [r for r in counts if r["model"]==method and r["band"]==split and
                       (group=="all" or r["group"]==group)]
                print(method,split,group,len(sub),*(round(mean(r[k] for r in sub),4)
                                                   for k in ("error","hit","width")))
    return scores,counts


def sensitivity(medals,field,counts):
    """Alternative scoring populations. Eligibility conditions use the prior roster
    unless labeled retrospectively. The forecasts themselves are kept fixed.
    """
    out = []
    special = {"EOR", "AIN", "IOA", "ROC"}
    for how in ("all", "without_special", "returning_only", "both"):
        def include(k,y):
            return ((how not in ("both","without_special") or k not in special) and
                    (how not in ("both","returning_only") or k in field[y]))
        for period in [*range(TEST,2025,4),0]:
            sub = [r for r in counts if r["model"]=="repeat" and r["band"]=="pooled"
                   and (not period or period==r["year"]) and include(r["code"],r["year"])]
            large = [r for r in sub if r["group"]=="large"]
            risk = [r for r in sub if not any(medals[t][r["code"]] for t in medals if t<r["year"])]
            out.append(dict(setting=how,year=period or "all",risk=len(risk),
                            hits=sum(r["actual"]>0 for r in risk),
                            accuracy_no=round(mean(r["actual"]==0 for r in risk),6),
                            all_n=len(sub),covered=sum(r["hit"] for r in sub),
                            large_n=len(large),large_covered=sum(r["hit"] for r in large),
                            large_rate=round(mean(r["hit"] for r in large),6)))
    save("medal_sensitivity.csv",out)
    for r in out:
        if r["year"]=="all":
            print(r)


if __name__ == "__main__":
    med,field,raw,awarded,_,_ = source()
    eligibility(med,field,raw,awarded)
    _, counts = rolling(med,field)
    sensitivity(med,field,counts)
