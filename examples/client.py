"""Project delivery is a different event from a project outcome. 2024 F."""
from math import comb, exp, factorial, floor, prod


def binomial(n,p,cut):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(floor(cut)+1))


def bounds(p):
    return max(0,sum(p)-len(p)+1),min(p)


def audit():
    # 2417340, pp.20–22, equations 31–34. q is the required fraction.
    q = .95
    printed = [.8286,.9185,.9960]
    cut = [(5*365/q-1696)/8,5*(1-q)/(1-.2),365*(1-q)/.4]
    print("Thresholds",cut)
    probs = [binomial(166,.1536,cut[0]),binomial(5,.1,cut[1]),
             sum(exp(-30)*30**i/factorial(i) for i in range(floor(cut[2])+1))]
    for label,p in [("printed",printed),("equations",probs),
                    ("second cutoff per eq.34",[probs[0],binomial(5,.1,1.25),probs[2]]),
                    ("printed stress",[.8286,.7373,.9960])]:
        print(label,p,"independent",round(prod(p),5),
              "possible joint",tuple(round(x,5) for x in bounds(p)))
    # 2413565, pp.20–21
    print("Percent drops",[(base,round(100*(1-17.54/base),3)) for base in [25.6,26.5]])
    print("Five equal marginal probabilities",prod([.872]*5),bounds([.872]*5))
    # 2422054, pp.2, 18, 23
    a = 33555.44/46650.64
    print("Across four intervals",1-a,"annual equivalent",1-a**.25,
          "if repeated",1-(1-.281)**4)
    low,high = 241.359/152.883-1,957.571/739.115-1
    print("Changes",low,high,"weight on low for 47.5%",(.475-high)/(low-high))
    # 2426941, p.20
    print("52.4 remaining from 100 implies a drop of",100-52.4)


if __name__=="__main__":
    audit()
