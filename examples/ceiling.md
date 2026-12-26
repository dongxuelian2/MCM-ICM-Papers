# The four exhibits a head judge selected

[David H. Olwell's commentary, pp.2–6](https://www.shumo.com/nudtdb/2023MCM/2022_MCM_C_JC.pdf#page=2) supplies a rare link between the [2022 C task](../data/briefs/2022C.tsv), named examples, and the language of evaluation. We matched all four exhibits visually to our [eleven copies](../data/readings/2022C.tsv), including a Finalist for comparison. The speaker says many teams failed to give evidence for *best*. He describes the memo as an early entry point. The title he uses for its recipient on p.2 is inconsistent with the actual problem. Follow the statement's trader.

| Commentary → paper, physical pages | What the judge selected | How to use it and what we would still check |
|---|---|---|
| p.3 Table 1 → 2218931 p.17 Table 2 | A choice tested against a set of rivals | Start the proof with the strongest feasible rival. Five alternatives range from passive holdings to an assumed 30% growth example. Label the assumption. A parameter search answers a separate question. |
| pp.3–4 Figure 1 → 2200688 p.14 left of Figure 7 | Forecast bounds explicitly helped the Outstanding decision | The dark points stop before the band widens. Mark the forecast origin and check held-out coverage. Ask which decision the uncertainty changed. On p.19 the stated sensitivity range ends at 0.3% for both fees. It excludes the prompt's 1% and 2% base values. |
| pp.4–5 Figure 2 → 2200401 p.25 lower panel | A retrospective benchmark, with the multiplier clarified in the commentary | A turning-point example with future information can expose a gap. The description alone cannot certify a mathematical upper bound. Check the allowed state changes. |
| pp.5–6 Figure 3 → 2229059 p.12 Figure 4 | A readable graphic combining total value and its components | The near-vertical switches into cash explain the flat stretches. The paragraph identifies three moments to inspect. Keep that reading path even if the caption is expanded. Reconcile 220,486 in the body with 219,799 in the memo on p.21. |

The third row is presented as an example, with a warning about assumptions. The second carries explicit award language. The strength of the evidence differs. None establishes a universal requirement for a particular chart or statistical method.

## An independent check on the word *best*

Run `python examples/ceiling.py` after fetching `attachment/2022C`. See [six results](ceiling.csv) and the [file hashes](../data/sources.csv). This is historical contest arithmetic with future observations known, unsuitable for live decisions. We use the two price files only. The two pinned mirrors agree after normalizing line endings, as checked against Git blob identifiers. There are 1,826 calendar observations from September 11, 2016 through September 10, 2021. Of 1,265 dated gold rows, ten have no price. We forbid trading gold then and on absent dates. The prompt specifies commissions on purchases and sales, and a terminal investment value. We test two conventions for purchase fees and both cash and marked endpoints.

**First check the easy rows.** With a fee taken from the gross starting budget and no final sale, apply the endpoint ratio to 990 for gold or 980 for bitcoin. The values are 1,341.28 and 73,097.91. Splitting the initial amount evenly gives 37,219.59. All three are within eight cents of 2218931, pp.16–17. This puts the authors' 270,836 in perspective. It gives no assurance about information timing in their main simulation.

**Then build an exact ceiling for an explicit set of rules.** Start with 1,000 cash. Allow fractional holdings, no shorts, no borrowing, no interest and linear fees. Each day keep three separate records of the most cash, most gold units and most bitcoin units attainable by a single path ending entirely in each. These records are mutually exclusive. For each available price, a sale turns one unit into price times one minus the fee. A purchase using one dollar gives either one divided by price times (1 + fee), with the whole product in the denominator, or (1 − fee) divided by price under the gross convention. Take the maximum of holding and each allowed conversion. On a closed day carry the gold record through unchanged.

Why does this also cover portfolios? Decompose a divided initial dollar into fractions, following each through its sequence of conversions. Proportional costs and fractional units make final wealth the weighted average of the outcomes had the entire dollar taken each path. No mixture can beat the best path. Induction gives the largest attainable units in each state. A same-day switch allows a sale and immediate purchase, paying both fees. The restricted version can buy only with cash available at the start of the day. There are no shared fixed fees, market impact, position caps or constraints coupling different fractions here. The script also enumerates every state path on a five-date example with a closed day and checks all four fee and switch combinations.

| Perfect information, starting with 1,000 | Purchase fee on amount acquired | Fee taken from gross budget |
|---|---:|---:|
| Cash and bitcoin alone | 24.29 billion | 23.12 billion |
| Both assets, no same-day switch | 29.18 billion | 27.79 billion |
| Both assets, same-day switch | 33.70 billion | 32.06 billion |

For these data cash and marked endpoints agree. The enormous magnitudes come from knowing future moves throughout the sample. The smaller model with just cash and bitcoin already exceeds the roughly million-scale turning-point illustration in 2200401 and the 14.36 billion printed by 2224507 on p.20. Under our stated assumptions neither number is a ceiling. To diagnose why, compare the first allowable purchase, missing dates, fees on both legs, information set, solver termination and constraints using a path with known value. The papers may impose additional restrictions. These comparisons do not identify their implementation details.

**Counterexample for a proof by daily improvement.** The [Finalist 2215557, p.14](../data/readings/2022C.tsv) acknowledges a one-day view, then argues for global optimality. Take a synthetic four-step path with 1.5% growth each step and a 2% purchase fee on notional. Starting from cash each single step looks unprofitable even before selling. Holding cash throughout gives 1,000. One initial purchase and final sale give `1000 × 1.015⁴ × .98 / 1.02 = 1019.74`. Even a perfect one-step forecast cannot supply the missing proof. This challenges the argument and leaves the actual simulation unevaluated.

## A claim the table can support

> Among the five comparisons specified before evaluation, our rule produced the largest terminal value on the contest history. We separately report the strongest fixed alternative and an infeasible benchmark with advance knowledge. We have yet to measure how much of the observed advantage survives selecting settings on an earlier period alone.

Use the first clause only if the comparisons really were specified in advance. To test the last sentence, freeze the settings before the evaluation period and rerun each prediction after deleting all later observations. Check preprocessing, model selection and the calendar as well as the prediction function. Present the decisions that change, commission paid, the outcome under a common end rule, and the closest admissible rival.
