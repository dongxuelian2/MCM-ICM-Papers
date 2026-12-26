# Can the council spend the money in the memo?

[2025 B, pp.1–2](https://contest.comap.com/undergraduate/contests/mcm/contests/2025/problems/2025_MCM_Problem_B.pdf) asks for feedback from expenditures, transfer to another city and a one-page prediction and recommendation. A useful audit starts on the page the council will actually see. Look up each decision in the model, try to spend the proposed money, and trace one consequence to the following period.

## Eight memos in the same reading task

We inspected the rendered [seven Outstanding memos and one Finalist memo](../data/readings/2025B.tsv). All eight give a number the council can act on. Five of seven Outstanding memos quantify a proposed visitor number, three in daily units and two in annual units. Those counts include targets as well as caps. The other two recommend a tax rate or fee. Six of seven place the memo on p.24 or 25. One puts it immediately behind the summary. None of the eight memos uses a quantitative chart or table to carry its recommendation. The logo on 2517929 and the scenery behind several memos perform other functions. This is a narrow description of one problem, with no evidence that charts would hurt a memo.

| Team | Physical page | What a council reader can take away | What to check on the way back |
|---|---:|---|---|
| 2501687 | 25 | About 14,000 per peak day or roughly five ships. The glacier backdrop sits behind dense paragraphs. | Page 16 gives 13,993. A shipload can make a tiny rounding difference consequential. |
| 2502617 | 25 | Three method/effect pairs, with an annual target of 1.32 million. | Match units on the memo's 0.58 tax to p.21's change from 5%. Page 16 distinguishes weighted benefit around 8 million from unweighted performance around 15 million. Page 1 reports 10 million for the weighted number. |
| 2503268 | 2 | A daily cap of 15,000 and an illustrative 40% for environmental initiatives. A patterned frame and textured page compete with the paragraphs. | On pp.6,12,19, option seven directs 10% of tax revenue to glacier protection and 35% to waste. State the denominator, categories and run that link those amounts to the memo. |
| 2504448 | 24 | Bold labels identify a 4.2%, 5.0%, 3.2% tax path in years one, three and five. | Recheck every trend word against Table 3. |
| 2505199 | 24 | A daily 12,000 limit plus two dollar charges. | Compare the unit of the tax and the purpose of the last spending line with p.19. |
| 2509557 | 25 | Short, middle and long periods separate a temporary 6.3% levy from a later 5%. | Page 20 discusses 11–13% in overload and a return to about 5% at 1.4 million or fewer. Carry the trigger to the memo. |
| 2517929 | 24 | A 1.43 million annual goal and a list of annual observations. | Include the shortfall rule on p.18 and the fee change from the summary. |
| 2524607, Finalist | 23 | A weekly ship closure, higher fees and the complete 47.5/29.5/23 initial split. The whale and ice frame a dense block of prose. | Page 14's twenty stacks show how the split changes. Add one endpoint beside the initial shares and compare a no-policy projection to the 2044 forecast. |

## Four small computations to run before exporting

Run [juneau.py](juneau.py). These are conditional calculations from the papers. They do not establish actual visitor behavior.

**1. Is a smooth story hiding a bad year?** Read 2504448, p.15, first down the table and then across the four panels. The common year axis exposes the simultaneous dip in visitors and satisfaction at the tax peak. The first page describes revenue rising steadily. The memo describes satisfaction improving steadily. One ends lower and the other has an intervening drop. The environmental index does rise at each step.

| Year | Tax | Revenue, millions | Satisfaction | Environment share | Implied millions for environment |
|---:|---:|---:|---:|---:|---:|
| 1 | 4.2% | 14.00 | .882 | 38% | 5.320 |
| 2 | 4.2% | 14.10 | .893 | 51% | 7.191 |
| 3 | 5.0% | 16.60 | .832 | 60% | 9.960 |
| 4 | 4.0% | 13.80 | .899 | 29% | 4.002 |
| 5 | 3.2% | 11.71 | .917 | 29% | 3.396 |

The last column assumes Figure 11 on p.16 divides all the Table 3 receipts. The question specifically calls for **additional** revenue. If the base budget has prior commitments the spendable amount is different. The [transcription and arithmetic](juneau.csv) also show a genuine monotone increase in the implied infrastructure budget. Here is a possible revision.

> Our simulation places the largest tax take in year three, when resident satisfaction also reaches its lowest value, .832. By year five satisfaction recovers to .917, but receipts are $2.29 million below year one. Before extending the peak tax, check whether a smaller increase can keep satisfaction above the council's minimum while maintaining conservation work.

The proposed review is ours. Co-movement alone cannot attribute the dip to taxation.

**2. Can the collector implement the charge?** For 2505199, p.19, 8% of spend plus $15 per visitor equals p.24's $80 plus $15 only at $1,000 in taxable spend. The prompt's aggregate $375 million divided by 1.6 million passengers gives a rough $234.375 scale. If that were taxable spend, 12,000 daily visitors would yield $405,000 versus $1,140,000. The figures describe different bases and the quotient is only a stress case. On $405,000 the unallocated tenth in the 30/40/20 version is $40,500. The memo fills the budget but changes promotion to community development.

**3. Is rounding operational?** With hypothetical identical ships and no other arrivals, a cap of 13,993 allows four full ships of 2,800. A cap of 14,000 allows five. At 2,700 or 2,900 passengers the two caps agree on whole ships. Preserve the exact enforcement rule even when rounding for discussion.

**4. What happens when money runs short?** In 2517929 the relative weight 6.5 on p.18 splits a hypothetical shortfall budget of 75 into 65 for roads and 10 for capacity. Equations 20 and 22 distinguish unit costs for the two investments. At unit costs 3 and 2, purchasing 65/3 and 10/2 units exhausts 75. The quantity ratio is about 4.33 even though the spending ratio is 6.5. The council can use the split even before it has quotes for construction. Once quotes arrive the team should update the implied gains and check whether those gains still justify the split.

## The experiment to request from the modeling teammate

Hold the incoming demand path fixed across scenarios, then let each policy change realized visits. Run the status quo, the levy with receipts held in reserve, and the levy with the proposed expenditures and a one-period lag. Report the peak day, annual receipts net of existing obligations, worst resident outcome and next period's capacity. The first contrast prices the restriction. The second isolates what the spending buys under the assumed response. Repeat with a delayed build and a smaller tax base. If the recommendation reverses, put that condition beside the headline number. Reuse the experiment in the comparison destination with a locally binding instrument removed.
