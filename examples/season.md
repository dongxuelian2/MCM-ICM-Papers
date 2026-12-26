# A recommendation from 38 matches

The [2020 D coach](../data/briefs/2020D.tsv) has a single season, two fixtures against each opponent, thousands of passes and a decision for next year. The number of passes is a poor guide to the number of independent opportunities to evaluate a pre-match decision.

## Follow two papers into the dressing room

[2022868, pp.14–18](../data/readings/2020D.tsv) reports a failed predictive use of an earlier coordination model. A second line of reasoning distinguishes an overall favorite from a style contingent on the opponent. Table 8 lets a reader look up a way to maximize wins, maximize draws or minimize losses. Against a long-ball opponent the first and last objectives have different answers. The promotion and relegation examples explain why a coach might care. This is a valuable narrative resolution even though the authors acknowledge a small sample. Put counts beside the percentages, explain how the rival's style would be known before play, and allow for error in guessing it.

[2015044, p.17](../data/readings/2020D.tsv) puts four small contingency tables on one page, with enough information to rerun the statistical comparison. The text treats the indicators as informative. How much of that sentence can travel to the coach?

## Recalculate, then perturb

Run `python examples/season.py`. The outcome totals are 13 wins, 10 draws and 15 losses. The high group in each table gives the counts below. For example, the composite PI has 12 wins in 23 high games compared with one in 15 low games.

| Indicator | High W/D/L | Printed p | Pearson, asymptotic | Fixed margins, exact | Exact range if one match changes group |
|---|---|---:|---:|---:|---:|
| Structural | 12/4/10 | .03 | .02742 | .02683 | .00601–.09163 |
| Configurational | 11/4/7 | .05 | .05242 | .06852 | .01585–.16417 |
| Spatial-temporal | 11/6/14 | .10 | .10241 | .11965 | .02265–.33921 |
| Composite | 12/3/8 | .01 | .00775 | .00598 | .00109–.02590 |

The original p-values reproduce at printed precision. The first recalculation uses the chi-square tail with two degrees of freedom. For the second, fix both margins and allocate the same number of high labels uniformly across the 38 matches. Count the fraction with a Pearson statistic at least as large as observed. The script enumerates every possible table, weights by the number of corresponding allocations and checks that the weights sum to the full number of labelings. This avoids an asymptotic approximation for sparse counts. Exchangeability of labels is still an assumption.

The final column is a [new diagnostic](season.csv). Move one match from high to low or back while keeping the outcome and recompute using the changed margins. Only the composite stays below an unadjusted .05 in every such perturbation. This exercise cannot tell whether a particular threshold change would cause such a move. A cutoff could also move several matches. The tests share data. Selection of thresholds, repeated opponents and knowledge of the result when constructing a score can all matter more than the third decimal place.

## A stricter version for next season

> The composite separated results most clearly in this season. The high group won 12 of 23 matches and the low group one of 15. We would use the score to choose clips for review. Before using it to choose a starting formation, we would freeze the rule and test it on fixtures the model has yet to see.

For a rehearsal, train on fixtures already played, record a recommendation before each return game and compare it with a fixed-style rule and an opponent-only forecast. If a score needs the passes from the game itself, postpone the decision to halftime and compare against a baseline that also knows the halftime score. A successful prediction would establish predictive value in this setting. Estimating the gain from a change of tactic requires a comparison of interventions.
