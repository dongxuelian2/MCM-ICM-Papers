# A change in what gets counted can be the story

The [2025 F statement, pp.1–2](https://contest.comap.com/undergraduate/contests/mcm/contests/2025/problems/2025_ICM_Problem_F.pdf) starts with selective disclosure. It asks for a testable explanation of national policy effectiveness, limitations of the evidence and a nontechnical memo. It explicitly discourages developing a new cybersecurity measure. A useful distinction is between measuring the **change associated with a particular law** and declaring which country is generally more secure.

## Begin with the unit on the vertical axis

Suppose recorded cases rise from 100 to 120. Let $r$ denote the fraction of events that reach the register. Holding definitions fixed, the implied incidence ratio is $1.2r_0/r_1$. At 50% reporting before and 60% after, the underlying count is unchanged. At 40% then 60%, the underlying count falls from 250 to 200. At constant reporting it rises by 20%. These are **hypothetical** observation processes that fit the same two counts.

Run `python examples/reporting.py` to produce a [25-cell grid](reporting.csv) and the two audits below. The grid has no probability weights. To narrow the interval, seek independent estimates of coverage, a stable comparison group and a common denominator. With no such evidence, publish the change in reporting required to reverse the conclusion and keep the claim conditional.

## Read the table in both directions

[2513705](../data/readings/2025F.tsv), pp.14–17, describes a normalized case count. Take the conventional difference-in-differences interpretation in which a group flag is constant and time changes for both groups. In a model with group, period and interaction, the control change is the period coefficient and the treated change adds the interaction. This is a conditional calculation from the printed tables.

| Table | Control change | Treated change | Relative change in count units | Treated minus control after |
|---|---:|---:|---:|---:|
| 3 | −.814 | −.106 | +.708 | +.502 |
| 4 | −.448 | −.138 | +.310 | −.092 |
| 5 | −.448 | −.138 | +.310 | +.099 |

The treated series falls in all three rows. The comparison series falls **faster** in all three. If larger normalized values mean more cases, the positive interactions alone cannot support attributing a reduction to policy. Even the observation of a relative increase could reflect improved recording. A valid causal reading would also require credible parallel paths in the absence of the law. There are only one or two countries in each group per theme on p.14.

There is a second fork. Page 14 can be read as turning the treatment flag on only once policy starts. If so, multiplying that flag by the post indicator leaves the same column and the two coefficients cannot be separately estimated. Print a two-by-two design before doing inference. In Table 5 the printed group coefficient divided by its standard error is about −1.67 against the printed −3.204. The interaction has .047 in prose and .01 in the table. Check the source output before giving leaders a list of three successes.

**2521039, pp.14–15.** The paper explicitly discusses orienting the first two measures in the opposite direction. Table 4 may already incorporate this change. Multiplying its printed entries directly by the five stated weights recovers five of the six values in Table 5 within .01, allowing .005 for each side of the comparison. In the third row the result is −.475 against −.74. Changing the signs of both first columns before weighting recovers zero rows within that tolerance. State the transformation before the table. Mark which score is a policy contrast and identify the pre-period. The 2018 policy marker in Figure 10 leaves only one strictly earlier year visible. A difference in levels in 2017 cannot demonstrate parallel slopes.

## Five routes to a summit memo

We inspected all five rendered pages. These are editorial observations. The award does not tell us which device a judge liked.

| Team, page | What the reader can find | Revision to try |
|---|---|---|
| 2504223 p.25 | A one-to-two-year horizon sits in one dense block. | Use the horizon as a heading and put the criterion for reassessment below it. |
| 2507789 p.25 | A consistent five-part diagram, table and bold numerical claims. | Trace each percentage back to a comparison. Searching extracted text for 35%, 25% and 28% found them on this page alone. This check misses raster labels and differently expressed numbers. Section 7.4 explicitly uses virtual data. |
| 2513705 p.25 | Three icon-led blocks mirror the paper's methods. | Replace the acronym lines with the two group changes above and a short warning about registration. |
| 2517199 p.25 | A three-column brief acknowledges duplicates and names the choice if only one option is affordable. | Give the choice first. Show the effect of counting a cluster once versus retaining each affected party. A heading spills from the first column to the second. |
| 2521039 p.24 | Two distinct measures to monitor appear in a bold bullet. | Retain the separation of reporting and prevention. Use a small table with a date, source and expected direction for each. |

**A possible first paragraph for the fictional example**

> The register grew by a fifth after the rule changed. Raising coverage from half to three fifths would explain the entire increase even if the underlying number stayed flat. Compare a stable panel of reporting institutions before concluding that prevention failed.

The most consequential mathematical object here is small enough to survive translation. It is the break-even change in coverage.
