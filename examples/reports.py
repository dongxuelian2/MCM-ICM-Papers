"""2023 C. Use only the hashed attachment. No later observations."""
from collections import Counter, defaultdict
import csv
from datetime import date, timedelta
from hashlib import sha256
import math
from pathlib import Path
from statistics import mean, median
import unicodedata
from xml.etree import ElementTree
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
START = date(2022,1,7)
WINDOW = 56
H = 60
N_CAL = 60
LEVEL = .90


def data():
    path = ROOT / ".cache/sources/attachment/2023C.xlsx"
    with (ROOT / "data/sources.csv").open(encoding="utf-8") as f:
        digest = next(r["sha256"] for r in csv.DictReader(f)
                      if r["source"] == "attachment/2023C")
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("Wrong workbook")
    with ZipFile(path) as book:
        ss = ["".join(c.itertext()) for c in ElementTree.fromstring(book.read("xl/sharedStrings.xml"))]
        sheet = ElementTree.fromstring(book.read("xl/worksheets/sheet1.xml"))
    result = []
    for row in sheet.find("{*}sheetData"):
        vals = {}
        for c in row:
            v = c.findtext("{*}v")
            if v is not None:
                vals[c.get("r")[0]] = ss[int(v)] if c.get("t") == "s" else int(v)
        if "B" not in vals or vals["B"] == "Date":
            continue
        assert set(vals) == set("BCDEFGHIJKLM")
        item = tuple(vals[k] for k in "BCDEFGHIJKLM")
        result.append(item)
    result.sort()
    assert len(result) == 359
    for i,row in enumerate(result):
        assert row[0] == 44568+i and row[1] == 202+i and row[3] > row[4] > 0
    return result


def write(name, rows):
    with (HERE/name).open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def predict(y, t, h, model):
    """Only y[:t] is visible. Predict y[t+h-1]. Work in log count."""
    a = y[t-WINDOW:t]
    assert len(a) == WINDOW
    if model == "level":
        return median(a[-14:])
    if model == "trend":
        mid = (len(a)-1)/2
        slope = sum((i-mid)*v for i,v in enumerate(a))/sum((i-mid)**2 for i in range(len(a)))
        return mean(a)+(mid+h)*slope
    if model == "median_trend":
        # Medians are centered 28 days apart. Last center is 13.5 days before issue.
        past,now = median(a[:28]),median(a[28:])
        return now+(h+13.5)*(now-past)/28
    raise KeyError(model)


def band(y, t, model, calibration_horizon, h=H):
    """An empirical band with a nominal 90% target. No exchangeability assumption."""
    p = predict(y,t,h,model)
    g = calibration_horizon
    residuals = [abs(y[s+g-1]-predict(y,s,g,model))
                 for s in range(t-g-N_CAL+1,t-g+1)]
    assert len(residuals) == N_CAL
    radius = sorted(residuals)[math.ceil(LEVEL*N_CAL)-1]
    return [math.exp(p+d) for d in (-radius,0,radius)]


def hindcasts(rows):
    # Causal variant. Flag only using the current row. No interpolation from future rows.
    for handling in ["raw","flag"]:
        y = []
        for _,_,_,n,hard,*_ in rows:
            y.append(median(y[-7:]) if handling == "flag" and hard/n > .5 else math.log(n))
        for model in ["level","trend","median_trend"]:
            for g in [1,H]:
                for t in [*range(WINDOW+H+N_CAL-1,len(y)-H+1),len(y)]:
                    lo,mid,hi = band(y[:t],t,model,g)
                    future = t == len(y)
                    # Always score the raw outcome. Dropping the flagged target is a separate contrast.
                    actual = None if future else rows[t+H-1][3]
                    case = None if future else rows[t+H-1][1]
                    out = dict(handling=handling,model=model,cal_days=g,
                               origin=str(START+timedelta(days=t-1)),
                               target=str(START+timedelta(days=t+H-1)),contest=case,
                               low=round(lo,3),center=round(mid,3),high=round(hi,3),
                               hit="",absolute_log_error="",log_width=round(math.log(hi/lo),6),
                               log_interval_score="")
                    if actual:
                        miss = max(0, math.log(lo/actual), math.log(actual/hi))
                        out.update(hit=int(lo<=actual<=hi),
                                   absolute_log_error=round(abs(math.log(actual/mid)),6),
                                   log_interval_score=round(math.log(hi/lo)+2*miss/(1-LEVEL),6))
                    yield out


def scores(trials):
    groups = defaultdict(list)
    for row in trials:
        if row["contest"] is not None:
            groups[row["handling"],row["model"],row["cal_days"]].append(row)
    for (handling,model,g),rows in groups.items():
        for subset in ["all","exclude529","first60","last65"]:
            sample = dict(all=rows,exclude529=[r for r in rows if r["contest"]!=529],
                          first60=rows[:60], last65=rows[60:])[subset]
            assert len(rows)==125
            yield dict(handling=handling,model=model,cal_days=g,targets=subset,n=len(sample),
                       hits=sum(r["hit"] for r in sample),
                       mean_abs_log_error=round(mean(r["absolute_log_error"] for r in sample),5),
                       mean_log_width=round(mean(r["log_width"] for r in sample),5),
                       mean_log_interval_score=round(mean(r["log_interval_score"] for r in sample),5))


def contrasts(rows):
    """Within-block contrasts, weighted by variation in the binary predictor."""
    for feature in ["initial_vowel","repeat","late_or_fail"]:
        for width in [359,28,7]:
            for censor in [False,True]:
                groups = defaultdict(list)
                for i,(_,num,raw,n,h,*shares) in enumerate(rows):
                    if censor and num == 529:
                        continue
                    word = "".join(c for c in unicodedata.normalize("NFD",raw.strip().lower())
                                   if not unicodedata.combining(c))
                    if feature != "late_or_fail" and len(word)!=5:
                        continue
                    if feature == "late_or_fail" and abs(sum(shares)-100)>3:
                        continue
                    x = {"initial_vowel":word[0] in "aeiou", "repeat":len(set(word))<5,
                         "late_or_fail":sum(shares[5:])>=20}[feature]
                    groups[i//width].append([int(x),100*h/n,math.log(h),math.log(n-h)])
                parts = []
                for group in groups.values():
                    a = [v for v in group if v[0]]
                    b = [v for v in group if not v[0]]
                    if not a or not b:
                        continue
                    w = len(a)*len(b)/len(group)
                    delta = [mean(v[j] for v in a)-mean(v[j] for v in b) for j in range(1,4)]
                    parts.append([w,*delta])
                def effect(blocks,j):
                    return sum(v[0]*v[j] for v in blocks)/sum(v[0] for v in blocks)
                diffs = [effect(parts,j) for j in range(1,4)]
                leave = [effect(parts[:k]+parts[k+1:],1) for k in range(len(parts))] if len(parts)>1 else []
                yield dict(feature=feature,block_days=width,remove529=int(censor),
                           n=sum(map(len,groups.values())),mixed_blocks=len(parts),
                           hard_share_pp=round(diffs[0],5),log_hard=round(diffs[1],5),
                           log_normal=round(diffs[2],5),log_odds=round(diffs[1]-diffs[2],5),
                           delete_min_pp=round(min(leave),5) if leave else "",
                           delete_max_pp=round(max(leave),5) if leave else "")


if __name__ == "__main__":
    rows = data()
    print("Share sums",sorted(Counter(sum(r[5:]) for r in rows).items()))
    print("Flagged",[(r[1],sum(r[5:])) for r in rows
                      if r[4]/r[3]>.5 or abs(sum(r[5:])-100)>3 or len(r[2].strip())!=5])
    trials = list(hindcasts(rows))
    write("report_trials.csv",trials)
    write("report_scores.csv",list(scores(trials)))
    write("report_contrasts.csv",list(contrasts(rows)))
