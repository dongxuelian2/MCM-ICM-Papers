# What survives the handover?

The [2022 A statement, p.2](../data/briefs/2022A.tsv) asks for two pages on one rider and course for a director and rider without mathematical training. [Sofya Zaytseva, pp.7–10](https://www.shumo.com/nudtdb/2023MCM/2022_MCM_A_JC.pdf#page=7) distinguishes a technical summary of decisions and results from usable instructions. She values explanatory graphics and cautions against decoration alone. These are her published observations. The comparisons and repairs below are ours.

We inspected both pages of **each** guide in the [eight retrieved papers](../data/readings/2022A.tsv). Seven are Outstanding. The Finalist is deliberately included. Archive stamps and QR codes can obscure the page in these copies. We do not attribute overprints to the authors. Run `python examples/handovers.py` for [the calculations](handovers.csv).

| Team and physical pages | An editorial move to try | Where to press the argument |
|---|---|---|
| 2200289, 23–24 | The director learns where a sprinter is especially vulnerable on the Tokyo route. The general plan reduces to a few priorities. | Label steep sections and sharp turns above the trace. Supply the comparator behind the advertised 29% maximum improvement and a fallback without live feedback. |
| 2207343, 24–25 | A personified adviser asks readers to choose a rider type, then distinguishes flat and rolling courses. | The two branching paths, many colors and an unfilled corner table demand work. Walk one rider around one route before offering the other branches. |
| 2209383, 23–24, Finalist | A specific athlete, a specific course, a profile, a power schedule and numbered actions. The start calls for 95% of ten-second power. | The local table jumps from five seconds to one minute. Table 6 on p.15 gives a ten-second figure for a male specialist. Establish that the profile is the same before carrying it over. A useful read even for a team targeting Outstanding. |
| 2209466, 22–23 | A flat specialist in Flanders gets a list of bends, a power trace and a table of acceptable arrivals. This is the most direct way here to check progress en route. | The 40 km minimum of 3,665 s is already **166 s later** than the predicted finish at 43.3 km. Even granting a minute leaves a contradiction of at least 106 s. The table also appears on p.19. Check the time notation separately. |
| 2209812, 23–24 | The guide poses practical questions and labels curves at both ends. | Pick one rider and mark a specific course. Separate group riding from individual timing. Also regenerate both clock formats on p.1. One pair agrees, the other differs by 2,447.91 seconds. |
| 2210307, 24–25 | Alice gives a face to a hierarchy of slope, bend and flat. One can trace the order to Table 14 on p.21. | Use a Tokyo landmark and one time window to make the ranking actionable. The equations on the first page assume a mathematical reader. |
| 2212245, 24–25 | Numbering regions directly on a power curve creates a short lesson in how to read it. | The last page retreats to generic terrain advice. Bring the actual cost of a persistent error into the lesson. |
| 2216547, 24–25 | A rehearsal with a meter would check the plan. The guide offers a fallback for someone unable to estimate a personal curve. | A menu for three broad groups still leaves the director to select the course and decide when the rehearsal disagrees enough to change the plan. |

### The same result in two voices

Team 2212245, pp.18–19, reports two different consequences of a 30% error. The summary selects the smaller penalty. The following are our rewrites for this modeled example, with no inference about how a particular rider should train.

> **Technical reader.** On the designed course the modeled specialist finishes in 1,260.80 s. Mixed-sign 30% deviations add 39.24 s (3.11%). Remaining 30% below target adds 97.87 s (7.76%). A tolerance claim depends on the persistence of the error. These runs supply no frequencies for the two cases.

> **Director.** On our trial loop a rider who stayed below plan lost about a minute and a half. A rider who sometimes went above and sometimes below lost about forty seconds. At rehearsal record the direction of the error at each checkpoint. A string of shortfalls deserves its own review.

**Another test for this chapter.** Every split can be inside its own marginal interval even when the combined sequence is impossible. Build the display from whole feasible trajectories. Give the reader at least one path through all the intervals and test the strongest guarantee implied by the caption against the worst allowed combination.

## An abstract can change the experiment

The [2021 C reading for 2109298](../data/readings/2021C.tsv) involves the same editorial risk. The opening reports a VGG-11 pipeline with 90.2% mean accuracy and 94.4% AUROC. On p.17, Table 1 pairs 90.2 with **95.4** for VGG11-bn + SVM and **90.3** with 94.4 for VGG16-bn + SVM. No printed row supports both summary numbers. The training dates run from September 19, 2019 to May 15, 2020. The test starts May 15, 2020 in the summary and May 16, **2019** in the body. If dates are inclusive, these imply one day and 240 days of calendar overlap respectively. Neither establishes which images actually entered a run. The fix needs a dated list of held-out cases.

The paper deserves credit for questioning accuracy under class imbalance. With 500 negatives and 27 positives, always returning negative gives **94.88% raw accuracy** and catches none of the positives. An accuracy averaged differently can have a different denominator. AUROC measures ordering across thresholds and cannot be compared directly with that 94.88%. No confusion matrix at one threshold follows from AUROC alone. Compare [1901213's own objection to 87.98%](counts.md) and 2021 C teams 2101587, pp.11–13, and 2107870, p.20. Distinguish image sources and tasks as the former does. Retain raw cell counts as in the latter so a reader can reconstruct the denominators.

**A practical handover.** Store run ID, population, dates, units, method, baseline and result in one row. Generate both accounts from it. Give a second reader only the final page and ask them to reconstruct the decision. Then hand them the table and ask which row they used. An impossible answer to either question is useful evidence before submission.
