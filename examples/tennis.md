# The coach can be right about one question and wrong about another

[2024 C, pp.1–2](https://contest.comap.com/undergraduate/contests/mcm/contests/2024/problems/2024_MCM_Problem_C.pdf) gives a reader, an objection, an observed match and a structural advantage of serving. It asks for a visualization, an examination of chance, advance warning, transfer and coaching advice. Read those as **separate burdens of proof**. Eleven Outstanding strategies and one Finalist strategy appear in [the case file](../data/readings/2024C.tsv). The following is our reconstruction and experiment. We have no authenticated panel explanation for these twelve results.

![Wimbledon final. A serve-only forecasting rule calls a turn at point 296 which does not occur. Alcaraz breaks at 297 without a reversal in the rolling advantage.](court.svg)

## Start with the point a coach remembers

A particularly effective device in 2406324, pp.11–12, is to star two events on the curve and tell the reader what happened. Try to reproduce just those two events. The [data dictionary](../data/sources.csv) describes `point_no` as a number within a game. In every one of 31 matches the field runs from one to the total number of points in that **match**. The team places point 68 in the first set and 296 in the second. In final 1701 the first set ends at 45. Point 68 is a Djokovic break in set two. At 296, set five, Alcaraz wins the point at 30–30. The following point, **297**, completes the break. Zero-based indexing could explain a shift by one. It cannot by itself explain the set labels.

Our plot deliberately separates a break, a sign change in an index and a warning issued before a point. The index remains positive through 296 and 297. Calling 296 a successful forecast because something dramatic happened soon after would change the target. The caption accounts for every alert. The overlay is computed from the supplied point log, with no author artwork.

## What was actually tested?

| Team, physical pages | How the skeptic enters the paper | One reason to narrow the claim |
|---|---|---|
| 2401298, 9–10, 17–20 | Splits serve sequences. Most tests fail to reject. Looks at a small post-win excess and builds a residual model. | A prior point under the same server can mean consecutive points or separate service games. Resolve a repeated player label in Table 2 and specify which matches were held out. |
| 2401445, 11–12, 15, 19 | Simulates seven score paths with ability and serve components and compares time-warping distances. | The exception on p.12 is worth preserving. Vary random seeds, show a reference distribution and freeze the algorithm when testing surfaces. |
| 2401919, 13–15 | Tests score sequences for white noise. Reports 60 of 62 sequences judged non-white. | Pass independent points through exactly the same scoring and smoothing. A constructed index can inherit serial dependence. |
| 2403774, 14–15, 19 | Uses predicted-versus-actual and random comparisons. The two bundles of colored lines look strikingly different. | Check whether the two inputs preserve the same service, rules and feature relationships. The 75.70% in the opening matches the largest of five reported accuracies. Their mean is 74.79%. |
| 2406176, 13–14, 18 | Compares pre-match and in-play expectations and tests a distributional implication. | Even independent points can generate bounded, non-normal changes in win probability. A set-end prediction and a point warning serve different purposes. |
| 2406324, 11–12, 19 | Tests labeled turns and then narrates specific events. | A displayed p of 0.000 is interpreted as statistical randomness. State the test null and direction. A narrative explanation alone cannot resolve that conflict. |
| 2409404, 11, 14, 17 | Uses the point winner and two win-related series, followed by a contingency analysis. | The raw runs statistic can be reproduced. Keeping the server in place changes what counts as unusual. Current-point predictors need an information cutoff. |
| 2409961, 9–10, 19–20 | Compares rates by server and shows what remains after normalization. | A spline drawn with later observations is suitable for retrospective commentary. Establish a one-sided version before treating it as an alert. |
| 2410482, 12, 18, 23 | Converts the objection into a conditional regression and distinguishes point and match probabilities. | A significant link depends on what the index already contains. Losing extreme events to smoothing can matter more than ordinary squared error. |
| 2416613, Finalist, 10, 14, 20 | Pits a stochastic predictor against a recurrent one, with a chart for individual matches. | The two models change more than memory. Keep architecture and information equal when removing history. |
| 2418251, 14–16, 21 | Links predicted winning percentages to a constructed score by rank correlation. | Common inputs can generate a strong relationship. Test on separately timed quantities and ask whether perturbations change the recommendation. |
| 2425454, 12–13, 16, 21 | Tests point runs game by game and relates current advantage to the point winner. | Report undefined statistics for games won in four straight points. A score incorporating that point cannot establish advance warning of it. |

This disagreement among winners makes a useful teaching case. A blanket rule to agree or disagree with the skeptical coach would discard evidence from the sample.

## Reproduce the easy answer, then change what chance means

For `m` wins and `n` losses define `a = 2mn/(m+n)`. Under a uniform ordering with fixed counts, runs have mean `1+a` and variance `a(a−1)/(m+n−1)`. The standard normal approximation without continuity correction, using every point winner in file order, gives **3,402 runs, z = −5.61324**. This recovers the printed value in 2409404, Table 4. It includes comparisons across matches where the player identities change.

Restart at each match and the total rises to 3,413. Among 31 match tests, 5 have two-sided p below .05. Separating by match and server gives 2 of 62. Neither count is a corrected multiple-test result. The subseries no longer contain consecutive points of play. For the reported 45.11% in 2425454, a literal grouping on match, set and game gives 1,188 games. Of these, 278 have zero variance and only 61 of the 910 defined tests pass a two-sided .10 cutoff. The normal approximation is poor for short, rule-terminated games. We cannot recover the reported fraction by this interpretation. [Groups and results](tennis_scales.csv).

An alternative contrast is easier to understand. On the 3,567 points served by player 1, that player wins 68.74%. Restrict to the 1,886 points immediately following a win by that player with no change of server, and the rate becomes 69.78%. That pair recovers one row comparison in 2401298. [All twelve versions](tennis_after.csv) show why the restrictions matter. The reference includes the subset and mixes players with different strengths. No causal effect follows.

### Five nulls for the same 3,413

Randomize the winner labels in five ways. Always restart runs at each match. Fewer runs indicate more clustering. Use the inclusive **lower** tail for this directional question, with a plus-one Monte Carlo correction and 4,999 draws per row.

| Constraint held fixed | Mean runs | Central 95% of draws | Lower tail |
|---|---:|---:|---:|
| Total wins for each player slot in the whole file | 3,657 | 3,571–3,740 | .0002 |
| Wins within each match | 3,644 | 3,563–3,727 | .0002 |
| Wins within each match and server | 3,355 | 3,278–3,432 | .9302 |
| Wins within each set and server | 3,349 | 3,274–3,424 | .9526 |
| Legal point orders with same game length and winner, tiebreaks fixed | 3,477 | 3,413–3,540 | .0254 |

The first four are sequence diagnostics. Moving a point within a fixed service schedule can make the resulting score impossible. The last test makes a different compromise. It conditions away changes to game length and winners, fixing much of what a coach might call momentum. In an ordinary game ending before deuce, shuffle the prefix while fixing the last point. In a deuce game, reorder three wins and three losses, then the split pairs, and keep the final two points. Leave the 31 tiebreak traces unchanged. Each ordering is equally likely under independent constant scoring probability within that game, conditional on those constraints.

**Exact check.** Count the ways to obtain each number of runs contributed by each game. The preceding game's terminal winner is fixed, so the comparison across games belongs to the new game. Convolve the distributions within and across matches, resetting at each match. This gives mean 3,476.75 and lower tail **.02434** by enumeration and floating-point convolution. Another statistic, repeated winners on adjacent same-server points, has upper tail .1206 in the same simulation. [Enumeration](tennis_exact.csv) · [All three statistics and five nulls](tennis_null.csv).

These are exploratory contrasts selected while reading, with several related tests. A small tail under one conditioning scheme is evidence about that particular ordering. Player-slot effects, fatigue, pressure at particular scores, fixed game boundaries and dependence in play are distinct explanations. The experiment does not isolate psychology.

## An impressive forecast without a hot hand

Train only on the 3,788 points of the sixteen third-round matches. The observed server win rate is 0.666315. Set the expected player 1 win to that value on serve and its complement on return. Define the trailing advantage as actual minus expected points won in the past 15 points. Call a change in its sign a turn. This is a deliberately simple illustrative definition, chosen after inspecting the supplied cases.

**Issue the call just before each point.** We already know which outcome leaves the window, the remaining fourteen outcomes and the new server. Compute the next index for each of the two possible outcomes. The service-only probability of a turn is the sum of the probabilities of outcomes that reverse the sign. A history version estimates the server's win probability separately after that server lost or won the last point, giving 0.65483 and 0.67595. Both methods score against the same labels. The server column identifies who serves next. No winner, running score including that point or later match statistics enter the forecast. Later rounds share players with training. This is a new-match test, with a warm-up at the start of each match. It does not test a new tournament or entirely new players.

| Later rounds, 3,271 eligible points | Accuracy at .50 | Calls / hits / missed | Mean squared probability error |
|---|---:|---:|---:|
| Always assign zero chance | 88.96% | 0 / 0 / 361 | .11036 |
| Use training prevalence | 88.96% | 0 / 0 / 361 | .09818 |
| Use the serve and known window | 93.43% | 328 / 237 / 124 | .04436 |
| Also use the previous point winner | 93.43% | 328 / 237 / 124 | .04423 |

The history term reduces the probability loss in 11 of the 15 matches but changes **zero alerts** at this threshold. A fairer assessment of its size would also use stronger opponent-specific baselines, prospectively chosen windows and the cost of a coaching intervention. The overall rate above cannot be compared to accuracy in a paper with a different label, split or lead time.

**Why is this so easy?** Regardless of who wins the next point, 2,580 windows cannot reverse and 30 must. Only 661 have genuinely uncertain labels. Of 361 actual turns, 183 touch a margin of less than .01 points in absolute value on at least one side. Raise the reference serving rate by one percentage point. The turn count moves from 361 to 357, yet only **178** remain at exactly the same points. Keep the rate fixed but retain the previous leader while the advantage is within .01 of zero, and only 213 of the original turns remain, with 73 new ones. A smooth total can conceal an unstable event definition.

[Forecasts by width and match](tennis_forecasts.csv) · [Forced and ambiguous labels](tennis_ambiguity.csv) · [36 definition checks](tennis_definitions.csv). Windows overlap. Treating thousands of predictions as independent trials would exaggerate precision.

### A replacement closing paragraph for the coach

> In the final we called 35 changes in the recent scoring lead. Twenty occurred on the next point, and we missed 17 others. Our alert before point 296 was early for the break and wrong about the lead. For preparation, replay that exchange together with a missed turn. Use the display to locate passages for review. Adding the previous point winner changed none of our alerts in the later rounds. We have little basis here for changing tactics on a streak alone.

### Rebuild

Run `python examples/tennis.py` then `python examples/court.py` with NumPy and both `attachment/2024C` inputs. [Tests and forecasts](tennis.py) · [Figure](court.py). The log supplies player and match information, the papers supply the competing interpretations, and the five randomizations, forecasts, chart and replacement passage are ours.
