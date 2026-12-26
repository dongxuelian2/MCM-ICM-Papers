# What the CEO can still see

The [2002 B prompt](https://contest.comap.com/undergraduate/contests/mcm/contests/2002/problems/mcm.php) asks how overbooking should change after a market shock. William Fox, problem co-author and judge, records a striking outcome. Every judge who read team 180 rated it Outstanding. He praises the combination of research and original work, multiple fares and the connection between each shock and model parameters. He also reports widespread weakness in justifying assumptions, including among winners. See [his commentary, PDF pp.185–189](https://people.math.wisc.edu/~spagnolie/COMAP/solns/2002mcmsolutions.pdf#page=185) and the [indexed observations](../data/commentary/2002.tsv). This gives us unusually good evidence of approval, but no way to isolate the effect of any one writing choice.

## Follow one number across versions

| Location | What the reader can recover |
|---|---|
| [Duke manuscript, pp.34–35](https://sites.math.duke.edu/news/awards/student/mcm2002.pdf#page=34) | Higher security friction and a change in who buys tickets can pull in different directions. The team raises attendance from .85 to .90. It assumes fewer flights, a smaller market, more expensive displacement and other changes. Table 6 gives American's old and new choices. |
| [Journal, pp.118–119](https://people.math.wisc.edu/~spagnolie/COMAP/solns/2002mcmsolutions.pdf#page=118) | The market-size estimate draws on impressions of crowded flights in the absence of fresh data. Table 3 preserves American's 1.171 and 1.094 bookings per seat and an outlying Alaska result. |
| [Manuscript p.38](https://sites.math.duke.edu/news/awards/student/mcm2002.pdf#page=38) and journal p.120 | The CEO gets both rates, compensation advice, the stakes and a request for company data. The individual parameter choices and trade between competing mechanisms largely disappear. |

A shift of .077 bookings per seat is 7.7 fewer bookings per 100 seats, or about 6.58% of the old number of bookings. As a fraction of the *excess over capacity*, the fall is about 45%. Choose one denominator and repeat it. For this client we would add a concrete request for attendance and compensation history by route, plus a condition for revising the recommendation. Jointly changing inputs supports a scenario comparison. It cannot establish how much each change caused.

## A cheaper way to expose the trade

[Team 273](../data/editions/2002.tsv) supplies a test a team can finish before building a network. Its single-flight model on PDF pp.172–174 has independent attendance, a $300 fare and a $300 voucher. With X arrivals and c seats the payoff is 300 times the number seated less 300 times the excess. At 90% attendance, [exact summation](overbooking.py) recovers all three optima and the rounded revenues and probabilities in Table 1.

| Reservations for 100 seats | Expected revenue | At least one displaced | Mean people displaced |
|---:|---:|---:|---:|
| 110 | $29,224.73 | 32.90% | 0.792 |
| 111 | $29,249.81 | 44.11% | 1.200 |
| 112 | $29,213.74 | 55.42% | 1.710 |

**The price of restraint is about $25 per flight.** Dropping one reservation from 111 reduces the probability of any displacement by 11.21 percentage points. At 111, displaced people divided by arrivals across many flights would be about 1.20%. Both percentages can be true. Neither identifies involuntary displacement per boarding, the statistic available to team 583 on p.133.

Our [stress test](overbooking.csv) moves attendance to 85% and 95%. The best counts move to 117 and 105. Holding 111 fixed in the latter case costs about $1,119 per flight against its optimum. Reproducing the exact sum checks arithmetic. The independence assumption, constant demand and voucher valuation still need evidence. These are our calculations on 273's simplified equation. They cannot validate 180's multi-airline simulation.

**Writing drill.** Give the CEO two counts, the small revenue difference and its service consequence. Ask for the data most likely to change the choice. Now give a technical reader the probability model, the threshold, the replication and the limiting assumption. Make both readers able to identify the same flight and unit.

Run `python examples/overbooking.py`. For a second instance of the wrong denominator changing a decision, see [wheel selection](reversals.md).
