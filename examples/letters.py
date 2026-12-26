"""Conditional arithmetic for six 2024 E letters. No prices from outside the papers."""
from math import isclose

# 2400860, p.25. Five equal undiscounted installments.
print("Tokyo Tower",320_000*5)

# 2401102, p.25. Assume the printed 'monthly' wage is spread evenly over
# 20 or 30 days. The scenario is illustrative. No current price claim.
for days in [20,30]:
    worker_days = 3*2
    print("Drainage, days",days,"from 700",700*worker_days/days,
          "implied wage",1_400_000*days/worker_days)

# 2410578, pp.22–23. Currency conversion at the ratio implicit in the valuation.
base = 1_055_000
fx = 7_592_700/base
costs = [27.0234*10_000,29.4765*10_000,30*10_000,38.9762*10_000]
print("Alternatives USD",costs)
print("RMB per USD",fx,"from printed RMB",1_943_200/fx,
      "letter / table",27_000_000/costs[0])
print("Loss fraction times value",.276*base,"project fraction times value",.0085*base)
assert isclose(.276*base,291_000,rel_tol=.001)
assert isclose(1_943_200/fx,costs[0],rel_tol=.002)

# 2413552, p.18. Compare reported Asian scenarios as levels, then as changes.
asia = {"none":(175,375),"community":(200,325),"owner":(225,350)}
for name,(initial,last) in asia.items():
    growth = last-initial
    print(name,"growth",growth,"end gap",last-asia["none"][1],
          "gap in growth",growth-(asia["none"][1]-asia["none"][0]))

# Huizhou, pp.20–22. Constant year-end stream as a reading of equation 34.
factor = sum(1/1.08**i for i in range(1,11))
for name,total,loss,project in zip(["maintain","restore","none"],[costs[0],costs[1],costs[3]],
                                  [.276,.1333,.3988],[.0085,.1683,0.]):
    print(name,"PV if rates annual",round(factor*base*(loss+project),2),
          "annualized total as percent of value",round(total/factor/base*100,3))
print("If 291k is an annual expense",round(291000*factor,2))
