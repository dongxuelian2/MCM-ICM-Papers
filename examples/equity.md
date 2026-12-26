# A treaty clause should change something in the model

The [2022 F prompt, pp.1–2](https://contest.comap.com/undergraduate/contests/mcm/contests/2022/problems/2022_ICM_Problem_F.pdf) grants the economics of extraction. Its hard question is who gains. It asks teams to define and validate global equity, justify a possible world, change conditions and use the analysis to recommend policies. The [panel, p.5](https://www.shumo.com/nudtdb/2023MCM/2022_ICM_F_JC.pdf#page=5) explicitly describes an **implicit** requirement. The analysis must reach the policy. A lever tested earlier can suffice if the team explains the connection. Otherwise run a policy experiment.

## Seven ways to leave the reader with a question

The [seven papers](../data/readings/2022F.tsv) all received Outstanding. Use [the results, p.2](https://contest.comap.com/undergraduate/contests/mcm/contests/2022/results/2022_ICM%20Problem_F_Results.pdf#page=2) and the titles in [the commentary](../data/commentary/2022F.tsv) to cross-check identities. There are two entries each from Wuhan and Renmin. The second column summarizes reviewers. The last two columns give our observations and proposed revisions.

| Team | Response from the panel, commentary pp. | An opening for a concrete revision, submission pp. | Question for a treaty negotiator |
|---|---|---|---|
| 2220722 | 6–7. Appreciated continuity and technology diffusion, questioned the country selection and diversion to Finland | 21–22. Finland and Chile can both improve as the gap widens | Would access alone suffice, or does technology support change the verdict? |
| 2224021 | 7–8. Three explicit policies in the summary, weak connection to calculations | 19–20. Capping market share moves the peak from .789 to .739 and shifts its location by about 600 firms | Which approval rule enforces the cap? What does the peak represent? |
| 2209952 | 8–9. Concrete advice from results, too little detail about that advice on page one | 21–23. A change of .0016 in dispersion and a noise test on weights answer different questions | How much participation will registration buy? Could measurement error reverse the preference? |
| 2211240 | 9–10. A memorable recovery time, attractive policy categories lacking specific links | 20–22. Entry at year 10 instead of 20 moves recovery from about 25 to 21.5 years | Can an incentive shift entry by that much and how deep is the loss before recovery? |
| 2218577 | 10–12. A useful calendar, national and global scores need separation | 23. Five three-year stages give the proposal a clock | At each review date, what evidence would justify moving on? |
| 2208238 | 12–14. Strong interdisciplinary reasoning, inconsistent interpretation of the Theil measure | 10,19. A single favorable direction is hard to recover across the cases | When benefits shift toward a poorer country, which way should the measure move? |
| 2204803 | 14. Particularly strong narrative, one measure revisited, more detail wanted on indicators and dynamics | 16,18–19. A short sign check exposes an important conflict | Which financing arrangement leaves the smaller gap, and could that ranking change? |

Read the second and third rows together. The team with the clearest announcements needed better evidence for them. Another team had made the connection in the paper but undersold it in the summary. Treat **selection of the lever**, **evidence of its effect** and **visibility of the conclusion** as separate editorial decisions.

## Follow the argument down three levels

The next calculations are our own. They concern the typeset copies, without access to author code. Run `python examples/equity.py` and inspect [the numerical results](equity.csv). All page numbers here are physical.

**2204803.** The paper uses one group contrast under two financing systems. Page 18 repeats the state funding label inside the private section. We assign the last two values to the private case following the section heading and subsequent comparison. Page 19 prints a greater-than sign where the adjacent prose and the final scores imply less-than. Rounding each score to .001 can move a gap by at most .001.

Start from each of three printed levels independently. At the first, subtract the less developed group's impact from the more developed group's. At the second, multiply each five-component vector B by the scoring column (5, 2, 1, −2, −5) on p.13. At the third, form B by multiplying the 15 weights in equation 10 with each of the four matrices in equations 11–14, in the printed order.

| Starting point | Public signed gap | Private signed gap | Private minus public absolute gap |
|---|---:|---:|---:|
| Final impacts, pp.16,18 | .020000 | .295000 | .275000 |
| Reported B, pp.16,18 | −.192000 | .297000 | .105000 |
| Weights and matrices, pp.13,15,16,18 | .174324 | .199876 | .025552 |

All three favor public funding on **absolute disparity**. They disagree on the scale and even on who gains more in the public case. The printed weights sum to 1.00002 and each matrix row to one. The second printed B sums to 1.071. Rounding five entries to three decimals permits only .0025 of discrepancy. The first printed B gives 2.122 against the reported 2.332. These discrepancies warrant checking indicator order, matrix versions and the calculation used for publication.

### How much uncertainty would actually matter?

Hold all four matrices and the score column fixed. Use the last row of the table. Preserve total weight and require nonnegative weights. Cost is the mass moved, half the sum of absolute changes. The difference of signed gaps is linear in the weights. Its largest coefficient is 2.8 at position four and its smallest is −4 at position eight. Moving one unit of weight can therefore reduce the margin by at most 6.8.

The least transfer to a tie is .025552 / 6.8 = **.003758**, about .38 percentage points. The fourth position has ample weight. The signed gaps stay positive in this neighborhood, verified in [the script](equity.py) by bounding each change by its own coefficient range times mass moved. Transferring .004 from position four to eight reverses the ordering. This is a stress test on a printed model. Whether such a shift is plausible under the original weighting procedure needs data. No change to the small number of reviewed reports can establish an award rule.

**A concise replacement passage for the exercise**

> Both funding arrangements favor the more developed group in our reconstruction. Public funding leaves the smaller gap, .174 against .200. Moving four thousandths of total weight between two indicators reverses the preference. Before writing a financing preference into the treaty we would verify the indicator weights, then compare both arrangements under the same transfer rule.

## Test the picture as well as the integral

**2220722.** Page 11 fits a power $x^a$, defines a signed area $S = \int_0^1 (x-x^a) dx = 1/2 - 1/(1+a)$ and prints $GE = 1-S/2$. Substituting .7165 yields 1.04129 against the reported .7265. Applying that rule to .8941 on p.22 gives 1.01398 against .8531. Even the direction of change differs. At $x=.5$ the second power gives .5381, above the diagonal, while the empirical curve in Figure 12 is below it. Figure 2 on p.10 invites the same check.

A reader cannot determine the intended axis order or normalization from those statements. Plot the fitted function over the points. Label both cumulative shares. Show the area for two equally endowed countries and one extreme allocation, then verify that a small equalizing transfer moves the index as promised. Return to the two-country gain and growing gap on p.21. That paradox is worth saving.

## Draft one clause before adding a method

Write down a responsible body, one practicable action, an affected variable, an implementation delay and the decision measure. In a second sentence specify the alternative world. A participation experiment might identify a useful date without explaining how a grant gets countries there. In that case present a required shift and cost ceiling as **conditions**. Let the technical section expose the uncertainty, and preserve the same conditions in the opening and treaty text.
