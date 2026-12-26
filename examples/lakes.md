# The year the client would check first

Read [2024 D, pp.1–3](https://contest.comap.com/undergraduate/contests/mcm/contests/2024/problems/2024_ICM_Problem_D.pdf) alongside `problems/2024Dadd`, pp.1–2, and `attachment/2024D` in [sources](../data/sources.csv). The supervisor uses **optional** for a list of possible issues. The core ask is a management plan with a model and a one-page case to IJC leadership. A network-wide story and a close Ontario analysis can coexist. The addendum identifies especially controversial high water in 2017 and 2019. A stress year is a chance to win trust.

## A counterfactual needs two histories and a target

Use [2417004](../data/readings/2024D.tsv). On p.18 Table 5 gives twelve target levels. The text describes seasonal ranges. On p.19 the prose reports satisfactory recorded levels throughout 2017. The caption of Figure 14 instead suggests data under the proposed algorithm. The plotted series around 74.6–75.1 m cannot be the unmodified monthly Ontario series from the supplied file. It could be an alternative outcome. Its identity is crucial.

| Month | Supplied monthly mean | Maximum in same month 2000–16 | Table 5 target | Actual minus target |
|---|---:|---:|---:|---:|
| January | 74.62 m | 74.98 m | 74.67 m | −5 cm |
| May | 75.80 m | 75.30 m | 75.12 m | +68 cm |
| June | 75.81 m | 75.33 m | 75.16 m | +65 cm |
| August | 75.43 m | 75.11 m | 74.97 m | +46 cm |

Nine of the twelve observations exceed all earlier values for the same calendar month in the workbook. Take the smallest and largest **printed targets** in each season as one reproducible reading of a range. Only January and March lie inside. Different bands or a new simulation would need their own labels. The file itself notes modification after conversion to metric units. This is an audit against the contest data, with no claim about present conditions or official measurements.

A useful rival is the calendar-month mean. Across the twelve targets its mean absolute distance is 6.08 cm for 2000–16, just 0.69 cm for 2000–22 and 34.67 cm for the actual 2017 row. This proximity cannot establish how the authors computed their targets. It does suggest a cheap comparison and a question about the availability date of every input. [Recalculate](lakes.py) · [All months](lakes.csv).

**A tempting false alarm.** Equation 34 on p.17 gives an upper level of 74.79. Several targets exceed it. Page 15 explicitly introduces **January** data. Check whether bounds change by month before charging the whole table with infeasibility.

**A harder objection.** The addendum lists a preference for seasonal highs and lows alongside a different preference for steady levels. The environmental term in equation 30 is largest at 74.83 m. If that January shape were reused all year, a constant path at 74.83 would score 1 on it, outscoring the paper's targets at 0.870 and the supplied record at 0.770. This is our conditional test, and it does not imply that any flat path is feasible. Ask for a two-season example of the stated preference before refining the optimizer.

## Four ways to ask for selection

All four [papers](../data/readings/2024D.tsv) have a one-page pitch. Compare the rendered pages at the same size.

| Team and page | What reaches the reader | What to bring across from the body |
|---|---|---|
| 2417004, 23 | Headings explain what to keep and what to change about the previous approach. A small lake outline gives place. | State one historical number, a separate proposed result and the condition behind it. |
| 2417831, 24 | A plain letter explains the origins of inputs, lag relationships and monthly goals. | Label each trace in the radar chart on p.18. Identify one group for whom a rapid change still poses trouble, as suggested by p.20. |
| 2419588, 25 | A named product, icons and three short feature blocks give an unusually quick scan. | Page 21 juxtaposes monthly levels and dense simulations. Replace a claim of precision with one same-resolution error and a difficult month. |
| 2429211, 20 | Bold phrases and three bullets connect historical measurements to a decision over two time scales. | The small multiples on p.15 show that the lakes respond differently. Give one beneficiary and the interest that still bears a burden. |

**A defensible opening before a policy simulation is ready**

> In nine months of 2017, Lake Ontario exceeded every corresponding monthly value in the supplied 2000–16 record. June was 65 cm above our proposed seasonal target for that month. We ask the commission to compare two replays of that year under identical historical inputs. The test is how much of that gap can be closed, when, and at whose expense.

Label the replay with existing rules, its error against the observation, the alternative replay and the desired target. An observed-to-target gap measures the challenge. Only the difference between comparable replays estimates an intervention within the model. Publish the losing stakeholder's row too.
