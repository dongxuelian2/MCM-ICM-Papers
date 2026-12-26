# A forecast for one day, a forecast for one word

The [2023 C statement, pp.2–3](https://comap.org/component/zoo/?element=71992483-3d3b-47dc-a146-3c901bdea04f&format=raw&item_id=3324&method=download&task=callelement#page=3) asks for the number of **reported** results on March 1, a seven-part distribution for EERIE and a classification with an accuracy discussion. It also asks whether word attributes affect the proportion of reports from Hard Mode. Keep three populations separate, people who play, those who choose a mode and those who report the result. Only reports are in the attachment.

## Compare the promises

![Twelve reports with fourteen forecast ranges. Two reports change their ranges in a second passage.](ranges.svg)

[Exact ranges and page anchors](intervals.csv) · [Figure source](ranges.py) · [Twelve independent readings](../data/readings/2023C.tsv)

These are selected reported intervals. The chart retains the level at the chosen location where identifiable. It takes the principal range at one passage per paper and adds two revealing second passages. The primary range for 2300348 is calculated from its displayed percentage. Plotting the numbers together exposes the range of promises. It cannot rank accuracy or infer a preferred degree of confidence. No March observation enters our study.

**First identify the random event.**

- **2309397**, pp.9–10, resamples predicted values for 60 future periods. A declining curve could vary considerably across dates even if each day were perfectly predictable. A flat forecast could represent many possible actual paths.
- **2311035**, p.10, repeats training 150 times. A deterministic fit would give zero variation over runs even if its future error were large. For the reported mean and standard deviation, 21,843.73 ± 1.96 × 560.21 yields 20,745.72 to 22,941.74. Check the last three digits of the printed upper endpoint.
- **2300348**, p.9, removes a large Christmas miss, uses the relative difference of two means and changes the error rate between the table and final expression. Over- and underpredictions can cancel. Show performance on the complete period as well.
- **2307166**, p.14, identifies refits and endpoints, which makes the next question precise. Does a sampled future outcome include a new daily disturbance? **2318036**, p.11, takes plus or minus a mean absolute percentage error. The mean supplies no specific coverage guarantee.
- **2322645**, pp.16–18, separates a typical word from EERIE, and the central difficulty from the shape of the seven percentages. A useful display combines a historical example, predicted ranges and actual observations. Specify which observations were outside estimation.

**Then trace the decision to the letter.** In **2301192** a 95% range widens from 2,953 to 11,002 reports in the transition from p.9 to p.24. In **2318036** a 2,649 downward shift on p.20 follows a new finding about difficult words. The general prediction remains in the letter. Both answers could help if the letter tells the editor what is known when. **2307946** attaches March 1 on p.1 and March 31 on p.10 to the same pair. **2311717** puts three color-keyed outputs together, a useful design, but the target string changes in two adjacent lines on p.25. Generate dates, words, ranges and levels from one record.

## Rehearsal 1. Give a band a chance to fail

These are new calculations using [the catalogued attachment](../data/sources.csv), with no observation after December 31, 2022. They do not reproduce any team's code. Run `python examples/reports.py` after caching `attachment/2023C`. Inspect [125 dated trials per setting plus the prospective forecast](report_trials.csv) and [summaries and exclusions](report_scores.csv).

We predict **60 days ahead** from each day from June 30 through November 1. The targets run from August 29 through December 31. On log counts use either the median of the last 14 days, a fitted straight line over 56 days, or a slope connecting the medians of two adjacent 28-day blocks. For each forecast, the band radius is the 54th smallest of the last 60 absolute log errors **whose outcomes are already available**. This gives a nominal target of 90%. One procedure uses one-day errors and the other uses 60-day errors. Only the radius changes. Exponentiate the two endpoints.

| Forecast | Errors used | Hits / 125 | Mean log width | Mean interval score, lower is better |
|---|---:|---:|---:|---:|
| Recent level | 1 day | 4 | .239 | 3.296 |
| Recent level | 60 days | 123 | 1.401 | 1.759 |
| Log trend | 1 day | 28 | .196 | 2.450 |
| Log trend | 60 days | 120 | .887 | 1.229 |
| Trend through medians | 1 day | 42 | .229 | 2.258 |
| Trend through medians | 60 days | 121 | 1.038 | 1.346 |

The interval score charges log width plus 20 times log distance outside the band. Matching the horizon improved the score here despite the cost in width. The linear forecast with one-day calibration missed **all of the first 60** targets. A single unusual observation cannot explain the result. With 60-day calibration it covered 57 of the first 60 and 63 of the last 65. Removing contest 529 as a scored target gives 120/124. Consecutive forecasts overlap extensively, the series changes regime and these are exploratory comparisons. Neither 125 independent trials nor a future coverage guarantee follows.

The simple log trend from December 31 gives about **14,006 reports** and a 60-day-calibrated range near **11,541–16,998**. Keeping the same dates while replacing the single history point with a Hard Mode share above half by the median of the preceding seven log counts gives 13,907 and 11,588–16,691. The flag is our diagnostic. It uses information available on that day and leaves scored outcomes untouched. It first affects the issue history after the last historical forecast origin. That explains identical backtests.

## Rehearsal 2. A share can rise while its numerator falls

**2311035**, p.11, displays an individual p-value of .014 for an initial vowel alongside a joint p-value of .1519. Those questions can have different answers. **2307166**, pp.14–15, helpfully distinguishes small p-values from the small fraction of variance explained. **2311717**, p.12, reasons that players usually choose mode before seeing the answer. **2318036**, pp.20–21, follows selection into normal and hard reports separately. No one of these observations resolves the mechanism.

Use only the supplied file. It contains 359 dates numbered 202–560. We strip surrounding spaces, fold accents and set aside three wrong-length strings for the lexical comparisons. No guess at a replacement word enters the test. Contest 529 has 2,405 hard reports in 2,569 total, a 93.62% share. We show estimates retaining and omitting that row. A further exploratory indicator uses at least 20% of reports in the sixth or failed category. For this indicator only, omit contest 281, where the seven percentages sum to 126. Of 359 rows, 179 sum to exactly 100. The other 179 apart from that extreme case sum to 98–102, consistent with the rounding warning.

| Contrast, in Hard Mode percentage points | Pooled | Pooled without 529 | Within 7 days | Within 7 days without 529 |
|---|---:|---:|---:|---:|
| Initial vowel versus other initial | +.424 | +.715 | −.969 | +.037 |
| Any repeated letter versus none | +.058 | +.395 | −.514 | +.162 |
| Late or failed share ≥20% versus lower | −.462 | −.156 | +.317 | +.317 |

Contiguous weeks begin on January 7. Compute each within-block difference of means and average with weights $n_1 n_0/(n_1+n_0)$. Only blocks containing both groups contribute. This equals the slope from regressing the share on the indicator and a separate intercept per block. The [full breakdown](report_contrasts.csv) includes 28-day blocks, mixed block counts, log-count contrasts and the range when deleting a contributing block. The removal rule and grouping both matter, particularly for the first two rows. Deleting blocks is an influence diagnostic.

For repeated letters after removing 529, the within-week log difference is −.00594 for hard reports and −.03541 for normal reports. The difference between those contrasts, **+.02948**, is exactly the contrast in log odds up to rounding. The share can look favorable because normal reports decline more. We cannot identify switches by individuals or infer the effect of changing an answer. The last row even uses an outcome measured after play. It is a descriptive check, unavailable for an advance forecast without another model.

## Before sending an editor a confident number

Page 3 of the COMAP statement restricts the data to the supplied file. The primary download and the mirrored statement in the catalog have identical SHA-256 digests. Some winning copies mention external corpora, for instance **2300348**, p.11 and **2311035**, p.11. **2314151**, p.20, describes a 405-record validation period extending into February 2023. Copies, interpretations and contest-time clarifications may differ. These observations cannot establish a rule exception, a judge's view or misconduct. For a new contest, check the current prompt and official clarifications and keep a version using only explicitly allowed data.

An additional check takes less than a minute. On **2300348**, physical p.26, count 28 green matches out of 30. Cross-check the repeated words with the table beneath. The labels for *carry* and *flock* need a mapping before a reader can interpret the agreement as independent evidence. For a future difficulty task, decide the scoring outcome in advance, learn cut points on earlier dates only and reserve a later block of outcomes for evaluation.

**A possible technical-to-editor transition, using our experiment**

> March 1 is sixty days beyond the last report. Our simple trend points to about 14,000 public reports, with a working range of 11,500 to 17,000 before accounting for the chosen word. Bands calibrated at this lead time covered 120 of 125 overlapping historical targets. They were often wide. We cannot infer player losses from a fall in shared results alone.

This covers one part of the requested letter. Add the seven percentages, how much could shift between adjacent bins, the difficulty decision, and a policy for word selection conditional on the editor's objective. Tell the editor whether that selection changes the forecast above.
