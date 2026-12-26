# What happened to the misses?

Both [2015 B](../data/briefs/2015B.tsv) and [2024 B](../data/briefs/2024B.tsv) make the participant tell a story about an unsuccessful search. The apparent hero of that story can be the fastest method, the one with the most finds, the instrument with the best reading, or the policy that does most with a failed pass. A reader needs to know which event the number counts. This is an exercise in contest writing. No operational conclusions about search or safety follow.

## Stop the paper on the first miss

Suppose a hidden token lies in box A with probability 0.6, otherwise B. Inspect the boxes in order A, B, A. An inspection finds the token with probability 0.5 when the token is present, independently on each pass. For now the token stays put. An unsuccessful look in A leaves masses 0.30 and 0.40. Conditional on that miss, A still has probability 3/7.

| Pass | At risk before | Chance on this pass among those left | First find as share of all starts | Found so far | Still missing |
|---|---:|---:|---:|---:|---:|
| A | 100% | 30% | 30% | 30% | 70% |
| B | 70% | 28.57% | 20% | 50% | 50% |
| A | 50% | 30% | 15% | 65% | 35% |

Adding the third column gives 88.57%, a plausible looking error. Adding the fourth gives 65%. If `q` is chance of detection given no earlier success, add `previously unresolved × q` to the running total. Exactly the same probability leaves the unresolved column. The total found can never decrease. A chance *on this pass* can. The first two conditional probabilities would sum to 160% with perfect inspections in this example.

[Run the 32 small cases](misses.py) · [96 intermediate rows](misses.csv). Letting 20% of remaining mass switch boxes symmetrically between inspections changes the 65% to 63.7%. Starting instead at 0.8 with imperfect detection and no switching, A has posterior probability 2/3 after one miss. Compare second-pass choices in the file. A failed pass can be informative even when it leaves a box worth revisiting.

## Six different handoffs

Use [2024 B readings](../data/readings/2024B.tsv) and [source URLs](../data/papers.csv). The four Outstanding and two Finalist reports below do not run the same experiment. **Their reported percentages cannot rank the plans.**

| Team and pages | Writing device worth keeping | Where the reader should push |
|---|---|---|
| 2404311, Finalist, 16–17, 23 | Two surfaces distinguish peak height and time to peak. Explicit discussion of spurious polynomial spikes. | A spike can control either criterion. Mark the proposed point on both displays before and after removing the suspect fits. The memo can say when the choice changes. |
| 2407038, O, 19–20, 24 | The annotated grid points from searched to current to next. A close view of the beginning accompanies the long time curve. | The text defines B using absence from searched grids but later describes the denominator in terms of mass of searched grids. Name both masses and the detection assumption. The quoted 71.60% at fifty hours also leaves 28.40% unresolved. |
| 2411570, O, 17–18, 24 | The movement between rings takes time in the equations. | The illustrated probability starts above zero and drops twice. A cumulative event needs a different curve or a more explicit label. A statement of values in the memo leaves the discrepancy unresolved. |
| 2419984, O, 19–20, 25 | Three delays with the same stated duration create a simple comparison. | The prose gives about 43% and 10% for the endpoints. The memo prints 46% and 13%. Check raw versus fitted, run ID and time origin before assuming the source of the difference. |
| 2420391, Finalist, 18–19, 24–25 | Three successive heat maps make the update after failure legible. | Equation 16 adds probabilities after a described redistribution. It works for disjoint first-hit masses. Show that the factors counting survivors are present. An empty central patch entails assumptions about missed detections and return. |
| 2425792, O, 16, 21, 25 | A moving target is a reason to question permanent exclusion of an area. | The printed reciprocal-time form under a cumulative heading decreases for a positive coefficient and is unbounded near zero. Distinguish cumulative likelihood of a find from the probability of success on a later attempt. The argument for dropping past information deserves a comparison. |

## Now charge time to the unresolved cases

[2015 B](../data/readings/2015B.tsv) offers three ways to take the story further. Team 32879 distinguishes daily and cumulative rates and discusses computing time. Team 36178 includes a spectacular simulated delay of about 35,000 days. Put such a case in a failure category at a declared horizon. Team 38720 supplies enough numbers to show a **ranking reversal**. See [the two strategies](search_time.py). Charging the 24-hour deadline to unsuccessful trials gives 7.10 versus 8.65 hours per start, whereas mean time among successes is 6.21 versus 4.76. A different population answered each question.

### A short editing drill

1. Ask the modeler to fill the six cells of the last row from one saved run.
2. Ask the writer to turn **only that row** into a one-sentence result. For the toy example, *After three inspections, 65 of every 100 tokens are found in expectation and 35 remain missing, even though every box has been checked.*
3. Ask a fresh reader to locate the clock origin, observation assumption and a condition that changes the next action. If the reader needs the source code, move a condition into the caption.
4. Send the exact same values to the summary, technical table and client document. Keep their interpretations distinct. A simulation can support a comparison on the chosen task. Authorization for real operations requires much more evidence.
