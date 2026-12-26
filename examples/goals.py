"""Read a real table, then vary the meaning of success in a synthetic case."""
import csv
from pathlib import Path
from statistics import mean

# 2300229 pp.19 and 21. These three rows are observations about the typeset tables.
PROGRESS = {
    "start":[81,66,66,93,64,70,73,73,44,56,71,93,93,65,51,71,51],
    "plan":[96,78,100,100,81,100,54,91,100,81,57,76,100,82,66,72,59],
    "shock":[91,70,100,100,77,77,60,83,100,69,60,80,98,78,60,72,57],
}
START = (89,74,100)


def next_state(policy, action, loss=15, reach=9):
    """New example. State components are percentage points in health, jobs and water."""
    health,jobs,water = START
    if policy == "upkeep" and action != "water":
        water -= loss
    if policy != "retire" and water == 100:
        health += reach
        jobs += 1
    if action == "health":
        health += 8
    if action == "jobs":
        jobs += 6
    return min(health,100),min(jobs,100),water


def choices(reach=9, loss=15):
    for policy in ["retire","persist","upkeep"]:
        by_action = {a:next_state(policy,a,loss,reach) for a in
                     (["health","jobs","water"] if policy=="upkeep" else ["health","jobs"])}
        best = max(map(sum,by_action.values()))
        for action,(h,j,w) in by_action.items():
            yield dict(rule=policy,action=action,health=h,jobs=j,water=w,
                       gain=h+j+w-sum(START),optimal=int(h+j+w==best))


if __name__ == "__main__":
    for key,values in PROGRESS.items():
        assert len(values)==17
        print(key, mean(values),values.count(100))
    print("Declines under the plan", [j+1 for j,(a,b) in
          enumerate(zip(PROGRESS["start"],PROGRESS["plan"])) if b < a])
    for reach in (4,5,6,9):
        print(reach,[(r["rule"],r["action"]) for r in choices(reach) if r["optimal"]])
    rows = list(choices())
    with Path(__file__).with_suffix(".csv").open("w",newline="",encoding="utf-8") as f:
        out = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
