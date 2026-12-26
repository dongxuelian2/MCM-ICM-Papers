# Two good answers to an uncomfortable value judgment

The [2022 E problem, pp.1–2](../data/briefs/2022E.tsv) asks first for carbon in both forests and products, then for a social choice, then for a local argument to people who oppose cutting. It also asks what happens when the interval between harvests grows by ten years. This makes a complete submission harder than a good carbon model. The [panel, pp.3–4](https://www.shumo.com/nudtdb/2023MCM/2022_ICM_E_JC.pdf#page=3) values engagement with difficult considerations and warns against graphics that interrupt the argument.

## What the panel liked, and what it still wanted

All ten entries are Outstanding. We joined institutions on [the results list, p.2](https://contest.comap.com/undergraduate/contests/mcm/contests/2022/results/2022_ICM%20Problem_E_Results.pdf#page=2) with each section of the [signed commentary](https://www.shumo.com/nudtdb/2023MCM/2022_ICM_E_JC.pdf). Each of these institutions has just one Outstanding team on this problem. See the [coded comments](../data/commentary/2022E.tsv) and [individual readings](../data/readings/2022E.tsv). Numbers in the first column locate the **commentary**, those in the last locate the **submission**. The center columns summarize the panel. The rightmost column is our independent editorial reading.

| Team, commentary pp. | Strength | Reservation | Inspect this in the paper |
|---|---|---|---|
| 2203489, 5 | Unusually thorough sensitivity work | Implementation text interrupts the argument | pp.22–23. Check whether additive steps are relative changes. Label the five growth curves with actual values. |
| 2223495, 6–7 | A lucid opening, synthesis of literature and useful markers on a curve | Too many techniques, weak schedule and sensitivity | p.11. Preserve the two marked points. The peak at 37.48% and later crossing near 76.2% answer different questions. Mark the selected rate for the actual community. |
| 2218144, 7–8 | A modified algorithm, different settings and a revealing Sudan comparison | Weak assumption support and missing habitat measure | pp.1,20–21. The improvement factor locates a likely exponent problem. Give both bar panels the same scale. |
| 2220714, 9–10 | Concrete advice for particular forests and transparent judgments in a familiar method | Paired graphs invite too much guessing. A plywood jump needs an explanation. | pp.1,9,14. Ten small panels compare a grid twice. Put one decision table beside them. |
| 2202171, 11–12 | Qualitative protection changes which forests qualify | The rationale undermines assumptions. A harvest category lacks a rule. | pp.4,14. Variation by latitude and altitude is a reason to test the single-unit simplification. |
| 2223269, 12–13 | An implementable calendar, a memorable comparison in houses and attention to slope | The stock prediction remains opaque. Two values are set aside. | p.20. A fourth-period trough deserves an explanation. Check area units and the chart's first date. |
| 2216618, 13–14 | Recycling, climate zones and informative illustrations | Managers still need a concrete plan | pp.21,25. Eligibility by age and expected longevity does not specify annual volume or timing. |
| 2202838, 14–15 | The treatment of biodiversity helped distinguish this paper from Finalists | The output is harder to understand than the model | pp.12,19. Translate the four shares into feasible zones and check the printed inequality. |
| 2202666, 15–16 | Real cases and measures of social value | The rate seems low. The proxy and recovery claim are questionable. | pp.1,15–16. The selected rate is 0.06% here. The commentary gives 0.065%. Even critiques need a version check. |
| 2209336, 16 | Simple exposition, equations coupled to reasoning | A crucial prediction procedure is missing detail | pp.19–20. A century sum can be clear while its two projected inputs are difficult to verify. |

Ten named reviews mention ten limitations. The panel explicitly set out to discuss weaknesses. This number describes the form of the commentary. It cannot estimate the prevalence of mistakes in other years.

## Should biodiversity get a number?

In **2202171**, p.14, reserve status or endangered species can exclude harvesting. In **2202838**, pp.12–13, counts and relative abundance inform a measure. The panel praised both. For a third comparison, it questioned whether **2202666** had an adequate proxy in average biomass. Our inference is that the real design decision concerns what evidence may be traded against what other evidence.

Run `python examples/forest.py`. Here is a deliberately artificial example. A community can leave a parcel untouched, cut selectively, or cut broadly. Relative gains in an agreed economic and carbon score are 0, 4 and 7. Habitat losses in a separately defined unit are 0, 1 and 5. A trade-off rule subtracts weight × loss from gain. Under a protected-site rule the last two options are infeasible.

| Cost per habitat unit | Trade-off rule | Protected site |
|---|---|---|
| Below 0.75, nonnegative | Broad | Leave |
| 0.75 | Broad or selective | Leave |
| Between 0.75 and 4 | Selective | Leave |
| 4 | Selective or leave | Leave |
| Above 4 | Leave | Leave |

These are exact crossings of three lines. The protected-site decision is invariant to the weights. The most useful next measurement in that column is whether the site actually meets the protected criterion. An elaborate sweep of an irrelevant weight would add little. Where no such exclusion applies, ask what range of values local users can defend, and show any crossing within it.

## Four checks before publishing the article

[Reconstructed diagnostics](forest.csv) concern the printed accounts. They do not identify which inputs were used in the original programs.

1. **State the alternative.** In 2220714, p.14, the printed century amounts for the carbon choice and untouched case imply a 15.53% increase. The summary also recommends a 15-year cycle with 40% cutting under a broader criterion. The 15.53% figure belongs to the ten-year, 20% plan. Ask for the carbon amount of the broader choice before using a benefit in the article.
2. **Rebuild the multiplier.** In 2218144 the ratio of 1.7419 × 10¹¹ on p.21 to 4.1384 × 10⁹ on p.20 is 42.09. Substituting the opening 4.1384 × 10¹³ gives 0.004209. The ratio for the Z column of Table 3 is 4.21, another reason to define its scale separately. Keep the year and two units visible.
3. **Check every constraint.** In 2202838, p.19, all four shares exceed a printed upper limit of 10%. A lower limit might have been intended. They sum to 99.93%. If these are exclusive exhaustive shares, rounding four numbers to the nearest .01 percentage point could explain at most .02 of the .07 gap.
4. **Divide the totals.** In 2223269, p.20, the five rows reproduce both sums. Taken literally, volume over area corresponds to a layer of wood 276.17 m deep. Interpreting the area as hectares would give .0276 m. This diagnostic identifies a question for the authors. It cannot authorize silently changing the unit.

## Build the article backward

Choose one local reader with a reason to object. Give the untouched outcome, the proposed outcome under the same accounting rule and the protected exception together. Tell the reader what is left standing, how long harvested products keep their carbon, and what happens to income or access during the extra ten years. Avoid presenting a transfer between stores as a new capture. End with an observation that would lead managers to reverse the decision. Then check that every number, forest name, timescale and condition can be found in the technical paper.
