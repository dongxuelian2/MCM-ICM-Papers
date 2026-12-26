# What does “minimum” mean when the response is a curve?

The [2023 A problem, pp.1–2](https://raw.githubusercontent.com/Zhangxzhang20/MCM-ICM2025/4304c3d11e9fce3d226eab511d6c2bebc8510280/2023%E7%BE%8E%E8%B5%9B%E7%89%B9%E7%AD%89%E5%A5%96/problems/2023_MCM_Problem_A.pdf) describes an observation involving four or more species in **some** communities. Then it asks for the minimum needed for benefit and the effect of further increases, types, weather and other pressures. Two decisions precede any simulation. Which outcome counts as benefit? Across different communities with that number of species, how often must it occur?

## Seven Outstanding answers

[Our readings](../data/readings/2023A.tsv) give page anchors and additional evidence. The table separates a team's reported result from our interpretation of its operative comparison. We have no signed judging account for this group in the ledger. Disagreement within an award class rules out a single compulsory numerical answer in these copies. It says little about how other answers were graded.

| Team | Reported or illustrated result | What the reader needs to see |
|---|---|---|
| 2309229, pp.1,15–16 | Two, then mean mass falls while stability improves | The scatter of individual pairs spans both sides of the single-species reference. Keep the dots. |
| 2322687, pp.1,15,24 | Two give a large gain. A fourth loses mass relative to three in one case | The paper explicitly questions universality. Check the time available to settle and the spatial layout. |
| 2300336, pp.1,17 | Three, since two still fluctuate | The two-species trace lasts the full century. Mark the fluctuation limit and fix the stray seawater caption. |
| 2321860, pp.1,19 | At least four in the opening, more than four in the discussion | Mark both positions. The slope changes gradually and different additions can have opposite signs. |
| 2316994, pp.1,12–14 | Five, where changes in indicators become small | Figure 8 magnifies the plateau. Explain why the plateau decides benefit. |
| 2303950, pp.1,16–17 | Eight in the opening and display, above eight in prose | The comparison with one depends strongly on the transformation of the second column. |
| 2300661, pp.1,10–13 | Increasing proportion of beneficial combinations | The rows offer at least three different defensible minimum counts. |

## One table, three answers

For **2300661**, Tables 4 and 5 and the text under Figure 7 give eleven signed benefits. We give each listed combination equal weight within its size. The following summaries use the units of the tables, with a multiplier of ten thousand.

| Size | Beneficial / tested | Mean benefit | Worst benefit |
|---:|---:|---:|---:|
| 2 | 3/6 | −.01095 | −2.8521 |
| 3 | 3/4 | 3.241225 | −.1416 |
| 4 | 1/1 | 6.987 | 6.987 |

A manager who can select the identities can obtain a gain at **two**. For positive mean benefit under uniform selection, the first success is **three**. Requiring every tested combination to improve gives **four**. The last result rests on a single combination. Do not treat it as near-certain field performance.

Now read the row labels. All positive mixtures contain **A** and all mixtures without A are negative. This exact partition is easy to miss under two panels with generic series labels. In the set of four species the share of size-k subsets containing A is k/4. The trend in success proportions follows immediately. To distinguish a count effect from a dependence on identity, compare mixtures of the same size with and without A and repeat with a second pool. The signs alone do not identify a causal mechanism. The numerical gains within A-containing combinations also deserve attention.

## How a plausible-looking transformation moves a crossing

![Score curves share endpoints. Printed scores first improve at eight. Own standard deviation as a cost gives two.](richness.svg)

**2303950**, p.16, reports ten means and variances, two transformed columns and a TOPSIS closeness score. Higher mass and less variation are desirable. A red circle marks .3890 at eight, just .0036 above .3854 for one. With a meaningful improvement specified as more than .01 on this scale, the first qualifying row becomes nine. That condition is our illustration.

We transcribed the figure at high magnification. Run `python examples/richness.py` for [all rows](richness.csv) and the original chart above. The following is a reconstruction from rounded observations, **not a claim about the authors' implementation or intent**.

1. Normalize mean mass by the Euclidean length of its column. Take the square roots of the variances and normalize the same way. The first column matches to .0001. The second also matches to .0001 if its ten rows are **reversed**. For instance, position two receives the normalized standard deviation of position nine. The rank direction is sensible because the variance is strictly decreasing. The distances need a rationale.
2. With both columns oriented upward, take each point's Euclidean distance from the column minima divided by the sum of its distances to the minima and maxima. This equally scaled calculation reproduces all ten scores within .00013. The threshold is eight.
3. Instead associate each community with its own standard deviation and treat smaller values as better by negating the column. Keep normalization, distance and weights fixed. The first improvement occurs at **two**, .5087 against .3855. Using own variance or own coefficient of variation as a cost also gives two in these data. The selected best count differs across measures.

The two reconstructions have virtually identical endpoints. A check of just one and ten would miss the effect. The comparison changes a value judgment about the size of an intermediate improvement. Reversal of the rank order is a possible ordinal convention, but coordinate distances then depend on observations for other communities. Explain whether such dependence is intended.

## A better problem statement for the team

> We will report the smallest richness at which a randomly selected mixture beats a single-species reference in at least three quarters of matched comparisons. We will also report the best hand-picked mixture, how much mass it trades for stability, and the first richness at which further gains fall below a stated practical threshold.

This is an example of a decision rule, with a deliberately chosen success rate. It requires a justification from the intended user. Define the single-species reference and comparable initial resources. Cross composition and weather so every candidate sees the same dry spells. Display the counts behind each fraction and intervals for sampling or simulation error where warranted. Include drought during a normally wet period. Distinguish persistence of the whole community from protection of each member. If no size clears the chosen bar, report that finding and the conditions that would change it.
