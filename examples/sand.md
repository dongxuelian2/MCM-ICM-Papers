# Five winning foundations, two traps in “best”

In [2020 B](../data/briefs/2020B.tsv), keep the beach, position, sand, amount and mixture comparable while choosing a foundation. Then choose a mixture, consider rain, suggest additional strategies and write for vacationers. Each of the [five Outstanding papers](../data/readings/2020B.tsv) supplies a different way of making the comparison concrete.

| Team | Design story in the opening | What to ask when trying it |
|---|---|---|
| 2007698 | A triangular frustum survives a cellular experiment | How many top cells must a foundation keep? |
| 2010821 | A cylinder remains attractive in rain | Does the memo distinguish a winner within a family from the winner across families? |
| 2011873 | Narrow the cuboid face toward the water | How little usable area can the builder accept? |
| 2013836 | Buffer, interrupt and support using a shell-like section | Which direction must the builder face and how tightly must the mixture be measured? |
| 2019696 | Optimize a frustum and modify the exposed face | Does the percentage left at a fixed time tell us how long the upper structure survives? |

## Ask the clock the right question

Team 2007698, pp.6,9, uses a stopping rule based on half the top cells. Team 2019696, pp.1,18, compares proportions remaining after exposure. Even if we gave both methods **one common measure** of remaining material, a fixed-time ranking need not predict a time-to-failure ranking.

Consider invented bases starting at 100%. A loses one percentage point per minute. B loses half a point per minute for 20 minutes and two per minute thereafter. After 20 minutes B leads 90 to 80. Counting first contact with 50% as failure, B lasts 40 minutes and A lasts 50. Crossing curves suffice for the reversal. This is a logical counterexample to the proxy, independent of whether this particular erosion law fits wet sand.

Run the competing shapes under the same forcing and volume, then show both rankings. If every trajectory for one shape remains above its rival's, the time-to-threshold comparison follows for any common threshold. With random waves, compare the distributions of crossing times directly. A crossing of mean curves is insufficient.

## Ask what the table identifies

The summary of 2007698 gives a sand-to-water ratio of 0.55. In Table 2 on p.13 the **water-to-sand** ratio of 0.05 has the greatest printed duration, 209. Page 14 and the article on p.21 support about 0.05 in that direction. Its reciprocal is 20. Simply reversing the wording cannot account for 0.55. Compare 2013836, pp.1,19,25, where 2.63 liters of sand per liter of water and 0.38 liter of water per liter of sand agree to rounding, despite a confusing label on p.19.

![Two polynomial fits that match nine dots and reach their highest region on different sides of the best tested value.](sand.svg)

Team 2007698 describes a degree-ten fit after printing nine pairs. The methods also describe more iterations. We do not know whether the team used further points, restrictions or defaults. The graphic above is **our construction**, independent of the team's plotted curve. Run `python examples/sand.py` to reproduce both counterexamples.

Let $x$ be water per sand and $t=(x-0.02)/0.03$. The table then has nodes 0 through 8. Let $P$ be their interpolating polynomial of degree at most eight. Each curve

$$
P(t)+[-0.006(t-4)+c]\prod_{j=0}^{8}(t-j)
$$

has degree ten and agrees at all nine nodes, because the added term vanishes there. On an 8,001-point grid the peaks occur at $x=0.03122$ and $0.05450$ for $c=-0.004$ and $-0.016$ respectively. Both curves stay positive on the sampled grid. They demonstrate ambiguity in the published table alone. Neither is proposed as a physical model.

**A defensible paper sentence**

> Among nine tested mixtures the largest duration was 209 simulation steps at 0.05 water per unit sand. The nearest tests on either side both lasted 163 steps. We would repeat those ratios and add tests near 0.03 and 0.055 before specifying a finer recipe.

**A reader's version**

> Start with the narrow face toward the waves if you are trying the rectangular design. Make two small test bases, add water a little at a time and see which still has a flat top after the same number of waves.

The reader version combines a heuristic from the cuboid paper and a proposed experiment. A useful recipe should state whether parts are by mass or volume and whether the sand starts dry. The more precise the number sounds, the more clearly the reader needs those conditions.
