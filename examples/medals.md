# When 94% accuracy misses every new winner

[2025 C, pp.1–3](https://contest.comap.com/undergraduate/contests/mcm/contests/2025/problems/2025_MCM_Problem_C.pdf) combines a forecast, a rare event and an attribution problem. It restricts the inputs to the supplied files. Other sources may inform context and interpretation. We read [all 18 available Outstanding papers](../data/readings/2025C.tsv) against each of those requirements. The [second reading of the first-medal and coach passages](firsts.tsv) records physical pages, candidate extracts, meanings of reported numbers and a separate question about identification. We also inspected the rendered pages carrying the first-medal answers. The experiments below use the [official archive](https://contest.comap.com/undergraduate/contests/mcm/contests/2025/problems/2025_Problem_C_Data.zip), identical in SHA-256 to the pinned repository copy. These are our analyses, independent of any judging panel.

## One repeated question, very different answers

The prompt asks how **many** will get a first medal and how likely that estimate is. Our classification of the focal exhibits distinguishes several different outputs. A list of three names can be useful even if the modal count is four.

| What can a reader recover? | Papers | Specific examples |
|---|---:|---|
| Distribution, interval or simulation display for a newcomer count, including a component of it | 5 | 2503389 p.14, 2505964 p.15, 2510006 pp.13–15, 2514461 p.18, 2521556 pp.13–14 |
| Explicit count or number asserted to win, without that display in the cited passage | 4 | 2501869 pp.12–13, 2516695 pp.1,12, 2517690 p.13, 2522820 p.11 |
| Selected countries, marginal estimates or a shortlist | 8 | 2510185 p.14 permits none of the leading group to win. 2515235 pp.11–14 shows a 0.3 decision rule and earlier misses. |
| A different target, first gold | 1 | 2500759 p.13 names two delegations that have already won other colors. |

This is a coding of what the selected results communicate. It is possible to find a second answer elsewhere in a paper. The table in [firsts.tsv](firsts.tsv) has two axes. `count_form` tracks how the number is conveyed. `probability` distinguishes a reported point mass (3), classifier quantities (2), a test p-value (1), a clipped mean (1), the complement of a structural-zero probability (1) and individual probabilities (10). Those are interpretations of the displayed quantities. They carry no endorsement of calibration.

The [70 candidates](medal_candidates.csv) are drawn from named examples and small result exhibits, with repeated countries across papers. They are not the full output spaces of the models. For example, 2510006 contributes two new-event cases, 2505964 its opening three and 2513314 the any-medal block. Five papers name Angola in these extracts, four El Salvador. Even for Angola, 2507817 prints 0.206 on p.16 and 2517690 prints 0.81 on p.13. A team can make this disagreement actionable by explaining which roster, prior participation measure and effective sample produce the estimate.

### Run the eligibility query before the classifier

We take the 2024 field from the athlete file, and mark every delegation that appears by 2024 in the national medal table. The choice is transparent and disputable. Keeping the 2024 roster fixed is a scenario supported by several papers, including 2522820 p.5. Actual 2028 participation is unknown in this task.

- Among the 206 athlete codes, the raw athlete-only rule gives **66** without an earlier or current medal. The national ledger also gives **66**. Four identities differ.
- The athlete-only set includes **LBN** and **SAM**. Lebanon appears under LIB with previous medals. The totals give Samoa a silver in 2008 despite a blank athlete medal history. These are the leading candidates in 2507817 p.16 and 2505964 pp.1,16 respectively. The choice of file matters even when the query is correct.
- The totals-only set includes **MON** and **AIN**. The athlete file contains a 1924 art competition record for Monaco and medal records for AIN in 2024. State whether special entries count. An exact string match also links Formosa to a 1900 US sailing team, despite the medal-table row being in 1960. Check year and code before accepting a name.
- Excluding the two first-gold examples, **18 of 68 mentions** fall outside our fixed-field eligibility rule. They concentrate in **five papers**. The two cases above depend on source reconciliation. All six bars of 2514362 p.12 have previous medals. In 2516178 p.16 seven printed codes have previous medals and two more do under our explicit interpretations of NGA as Nigeria and PRY as Paraguay. Neither literal code is present in the field. Saar in 2522820 p.11 appears only in 1952. Different definitions could recover a meaningful task such as a return after a blank edition.
- One further labeling hazard survives a membership check. In 2510862 p.14 the printed GBS is paired with Gambia. The file has GBS for Guinea-Bissau and GAM for Gambia. Both are eligible under this convention. A flag icon is no substitute for a verified key.

That last column in [medal_candidates.csv](medal_candidates.csv) keeps first gold distinct. The [key table](medal_keys.csv) uses trimmed national labels and athlete team strings where unambiguous, plus 14 explicit manual choices. Historical teams remain distinct in many cases. We treat ROC separately from Russia, map earlier Lebanon and Refugee entries to LBN and EOR, and retain shared country keys for some renamed delegations. This is a working reconciliation for a forecast made from the supplied data, with no claim to settle historical succession.

### Forecast with the information that would have been available

[medals.py](medals.py) rolls the deadline forward by one edition at a time. Edition labels follow the files. The athlete sheet includes 1906, which has no count table, so we omit it. We begin scoring calibration errors in 1988 and evaluation in 2000. Historical records come from the final contest archive. This is a retrospective test and cannot reconstruct the status of later record corrections at each deadline.

1. Take all delegations that appeared at the **previous** Games, even those that subsequently miss the target Games. Missing from the national results means zero. Eliminate delegations with any previous medal for the first-win forecast.
2. Predict no wins as a baseline. Compare a common historical rate to rates in three bands of prior athlete-event **rows**, 1–5, 6–15 and 16+. Add one hypothetical success and one failure per rate. Fit using only prior editions. Bands are illustrative, chosen during research.
3. Add the marginal probabilities for the expected count. For an illustrative distribution assume independent Bernoulli events. Multiply one factor `(1−p) + pz` per delegation, keeping all coefficients. The coefficient of `z³` gives the chance of exactly three. Neither the expectation nor each marginal requires independence. The joint distribution does.
4. Score earlier predictions, then add that edition to the training pool. Report a separate count of first wins **outside** the previous roster.

| Rule | Correct at 0.5 | First wins found | Mean squared probability error ↓ | Mean absolute error in expected count ↓ |
|---|---:|---:|---:|---:|
| Always zero | 516/548 | 0/32 | .05839 | 4.57 |
| Common rate | 516/548 | 0/32 | .05509 | 1.56 |
| Previous entry bands | 516/548 | 0/32 | .05391 | 1.39 |

The rates give genuine distinctions even though no probability reaches 0.5. For **2024** the band model expects 3.44 newcomers among 70, its mode is three with probability **.223**, and its central 90% count interval runs from one to seven. The data give five, including EOR alongside the four countries highlighted in the statement. Across seven tests another three wins sit outside the previous roster under these keys, SRB in 2008, KOS in 2016 and ROC in 2020. Excluding EOR, AIN, IOA and ROC from scoring and restricting retrospectively to returning participants leaves 31 hits in 544 opportunities. The always-zero rule still scores 94.3%. This is a sensitivity check, since the actual returning field would be unavailable at prediction time.

The two fitted count bands cover all seven observations. Seven Games offer little precision for a coverage claim. In the largest prior-entry group only 35 opportunities contribute, with 8 hits against 5.21 expected. Dependence from competing for a fixed podium, changed events and changing participation all warrant stress tests. The size model loses to the common rate on squared probability error in 2004, 2008 and 2020. A good summary can mention one losing year.

[Edition scores](medal_backtest.csv) · [Prospective risk sets](medal_risk.csv) · [Count distributions](medal_mass.csv) · [Population sensitivity](medal_sensitivity.csv)

## Now audit the top of the table

![Coverage and interval width by previous medal count](medals.svg)

Two statements in the papers motivate this separate test. 2501869 p.11 distinguishes coverage for all 192 countries from coverage for the 56 with at least three medals. 2516178 pp.14–15 also discusses lower coverage in the upper tail. We test the idea using new benchmarks and cohorts defined **before** the forecast. We do not reproduce either team's models.

Predict each prior participant's last total. Use earlier absolute prediction errors sorted in increasing order. For `n` errors, take rank `ceil(.90(n+1))` capped at `n` as the half-width. Round bounds inward to integers and clip the lower endpoint at zero. Contrast a common error sample with errors selected by prior medal band. There is no exchangeability or coverage guarantee in this changing panel.

- The common band covers **1,308/1,420**, including **89/170** among the previous double-digit winners. Coverage for these larger delegations ranges from 7/23 in 2008 to 15/24 in 2004. The problem recurs across editions.
- Conditioning the error distribution on past size raises coverage in this group to **162/170** but average width grows from 8.0 to **41.4** medals. Conversely, for the 835 prior zeros the mean width falls from four medals to one and coverage remains 96.8%.
- Using the previous **two** totals' average instead gives 91.4% overall and 51.8% in the largest group under common bands. Its absolute point error averages 1.48 versus 1.43 for repetition. These simple rules are lower bars to compete with, with substantial room for improvement.

[All 1,420 predictions under four specifications](medal_totals.csv) include realized values, endpoints and widths. Rows share countries and shocks. They do not constitute 1,420 independent experiments.

## Which advice can travel to a new problem?

Read the [second half of this case](coaches.md) for a coaching placebo, arithmetic checks and a draft summary paragraph. The key writing choice is to give each output its own target and its own way of being wrong. Forecast a total with a scored range, give a newcomer count with its mass, and tell a committee exactly what further evidence would change a hiring decision.
