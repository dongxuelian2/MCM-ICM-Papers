# A hiring story can be true by construction

[2025 C, p.2](https://contest.comap.com/undergraduate/contests/mcm/contests/2025/problems/2025_MCM_Problem_C.pdf) asks about changes that **might** be due to a coach. The files identify athletes, events and medals. They contain no hiring register. Two questions therefore deserve different treatment. Can we identify a remarkable change? How much of it could we attribute to a particular hire?

[The coaching columns](firsts.tsv) let a reader retrieve the relevant passages for each of the 18 papers. A few illustrate the range of responses.

- **2510006 pp.18–19** selects cases with a transition from no medals to medals. Looking for the same transition in the selected cases will always succeed. Defining a success story can be useful for discovery if the team then tests it on other outcomes.
- **2514461 pp.19–22** uses two ways of finding unusual improvements. Agreement makes an interesting case for the location of a change. Both methods see outcomes. A new source of evidence is needed to name the cause.
- **2500759 pp.18–19** explains the need for comparable pre-trends and cites an upward trajectory. Show the difference between exposed and comparison series before the change. An upward series on its own says little about the gap.
- **2513314 p.14** describes searching an external database and defining coaching ability using medal weights. The prompt's restriction and the potential overlap between predictor and target are separate questions. Is the predictor available in the supplied files? Are any of its constituent medals also on the left side of the regression?
- **2524070 pp.22–23** shows diagnostics both before and after a transformation. An unresolved pattern remains visible and motivates a change in standard errors. This is worth borrowing. Better treatment of error variance still leaves the assignment of coaches unresolved.

## A negative control made from the official athlete file

Run [podium.py](podium.py) after [medals.py](medals.py). The aim is to see how impressive individual anecdotes can look under an intervention known to have no effect.

1. For each index Games from 2000 through 2020, keep a delegation and sport label observed in the previous two Games, the index Games **and** the next Games. Require no medal records for that pairing in either preceding edition. Within a sport and edition, a team medal counts once as an indicator of any award. This screen uses future presence for a follow-up audit. It is retrospective.
2. Count awards in the index Games and again four years later. A row is a delegation, exact sport label and index year. We do not attempt to join sports split across disciplines over time. Changing labels and selective return can affect the results.
3. At random label one tenth of eligible rows per index Games as receiving a coaching change just before that edition, rounding the number down. This creates **381 fictional switches** per run. Repeat 2,000 times using the fixed seed in the script. Hold every observed result fixed.

Of **3,845** eligible rows, **411** improved from two medal-free Games to a medal. Of these, **180/411** won again at the next Games, compared with **312/3,434** of the rest. The signal persists often enough to merit investigation. Team strength, investment, athlete cohorts and other factors could explain persistence.

Under random assignment, an average of **40.64** fictional switches coincides with a breakthrough, close to the expectation of 40.73 obtained by multiplying the number of switches in each edition by that edition's breakthrough rate. The middle 95% of simulations runs from 30 to 53 coincidences. An author who explores the entire list before choosing three persuasive stories has plenty to choose from.

[Six index editions](medal_placebo.csv) · [All eligible rows](medal_groups.csv)

This exercise measures the supply of anecdotes under random labels. It cannot estimate the effect of any real coach, test a paper's actual appointment dates or show that the 411 improvements arose by chance. It also does not provide an independent test of after-the-fact case selection. A genuine intervention may matter greatly.

## An answer the files can support

Start from the two names and disciplines supplied in the question. Fix the periods for a hypothesis before looking at the relevant curves, or identify a change in early Games and reserve later Games to evaluate persistence. Make a comparison set of countries with similar **prior** participation and awards in that sport. Draw the pre-period differences. Report absolute changes, the contrast with those comparisons, and a distribution of the same statistic at placebo breakpoints. Keep alternative explanations on the figure. Treat historical accounts beyond the permitted data as contextual interpretation only.

For the three investment recommendations, provide a **scenario** with a range of assumed conversion rates from near misses to medals. If only finish categories are available, define a measurable opportunity such as repeat qualification without a medal. Ten qualifying event opportunities and an assumed five-percentage-point improvement correspond to half an expected medal if each opportunity permits one medal and the forecast is feasible. The arithmetic is illustrative. A claim that a named coach actually causes that change requires information the event files do not contain. A committee could make a reversible trial contingent on stronger evidence. Report where the allocation changes if the improvement is zero, half as large or shared across rivals.

## Five checks before trusting the performance paragraph

| Paper and page | What the visible numbers permit |
|---|---|
| 2500759 pp.13,22 | A p-value is a tail probability under a specified null. It does not estimate a future win probability. Also, on common observations and weights, root mean square error must be at least mean absolute error. Gold training errors 1.16 and 1.49 respectively need reconciliation. |
| 2501869 p.11 | If 107 zero and 85 positive results partition the same 192 observations, exact-hit rates of 41.3% and 22.4% imply 32.9% combined. The table gives 21.9%. The other model's implied 43.1% is close to its 43.2%. Recheck the denominators and the Great Britain bounds. |
| 2503389 p.14 and 2517690 p.13 | Odds for probability `p` equal `p/(1−p)`. An accuracy of .8809 would give 7.40 to 1 if treated as a probability, against the 4 to 1 in the first paper. It is the wrong target for a particular country anyway. The second paper correctly converts .81 into about 4.26 to 1. The odds that exactly four win require a count distribution. |
| 2517690 p.19 | Taking the displayed rows (12,1) and (4,1) literally gives Pearson chi-square .554 with one degree of freedom, approximate p=.457. With the small cell counts the conditional two-sided Fisher calculation gives .490. The text reports .009. Also check which axis of this country-by-coach table measures winning. |
| 2521556 p.14 | The ten printed masses sum to .98 and give a first moment of 2.63, or 2.68 after normalization. Rounding could explain the difference from the reported 2.67. For two independent events each at .20 a weighted average stays at .20. The probability of at least one win is .36. Estimate that union within each simulation draw. |

Two other traps recur across very different models. For a count of zero or two with equal probabilities, the mean is one but the probability of any award is one half. Capping the mean at one as in 2516178 pp.15–16 does not solve the problem. If structural zeros have probability `s` and the remaining process gives zero with probability `q`, the chance of a positive outcome is `(1−s)(1−q)`. The complement of the structural-zero probability in 2524070 p.10 still includes the sampling zeros.

## A possible summary paragraph

> In seven historical forecasts, always predicting no debut medal gave 94% accuracy and missed all 32 breakthroughs in the prior participant pool. We therefore report the distribution of the number of new winners. In our 2024 backtest the modal forecast was three, with a 22% chance, and the 90% interval was one to seven. Five delegations won their first medals under our ledger definition, including the Refugee Olympic Team. We flag sustained changes in specific sports for review. A randomly assigned coaching label still produced about 41 apparent breakthroughs per simulation, so our investment estimates are conditional on the improvement each committee believes it can achieve.

This original paragraph reports our [historical tests](medals.md). A contest submission would also need the requested future forecasts, explicit country and sport choices, event assumptions and a concise decision rule. The useful narrative is how an initially comforting result failed, what replaced it and what the reader can do with the revised evidence.
