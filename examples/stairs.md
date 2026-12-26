# Two paths, how many people at once?

[2025 A, pp.1–2](https://contest.comap.com/undergraduate/contests/mcm/contests/2025/problems/2025_MCM_Problem_A.pdf) asks which conclusions survive from wear alone. Then it permits extra historical information. That change of information can supply the middle of the story. The [six readings](../data/readings/2025A.tsv) span five Outstanding papers and one Finalist. No judge's opinion is implied here.

![Two simultaneous and two alternating streams leave exactly the same transverse profile](stairs.svg)

## An experiment worth doing before fitting

Run [stairs.py](stairs.py) to reproduce the figure and [eight scenarios](stairs.csv). Simulate 400 left and 400 right footprints with the same positions in every history. Each contributes a small hill of wear with integer weights. In the first history two people cross at once, in the second they alternate. Stretch the gap between crossing opportunities by another factor of ten. Every **additive** map is identical. A post-processing transform, finer fit, third moment, fourth moment or different optimizer cannot separate identical inputs.

For any additive model `W(x,y) = sum_i K(x,y,foot_i)`, the time labels never enter the sum. A paired history and a solo history yield the same observation. An estimator given that observation alone must return the same answer for both. One of the answers must be wrong if it always chooses a history. If both histories are equally likely and measurement noise follows the same law in both, even a randomized binary rule can do no better than chance on this pair. Two paths remain identifiable in the example. The number of concurrent users does not.

**Where the proof stops.** A constraint on how solo walkers choose lanes can make the images informative. So can a calibrated physical mechanism that remembers time. To show the price of such an assumption we give each paired step 25% extra wear. The total rises from 1,411,200 to 1,764,000 arbitrary units. Exactly the same increase could come from a 25% larger unknown wear coefficient. Uniform stretching of time is still invisible. The multiplier is invented. It illustrates a burden of proof, without refuting nonlinear or behaviorally constrained models in general.

## Read six papers with the result in hand

| Paper and physical page | Strong move to borrow | Test before believing the next sentence |
|---|---|---|
| 2500836, 10, 17 | A Pisa tread connects a modern visitor comparison to a question about repair. | In (3), the daily rate is inversely proportional to exposure. Holding the integral fixed, 1,175 over a 654-year history becomes **2,459** for a 312.5-year effective exposure. The comparison with roughly 1,370 visitors per day changes sign. This is a conditional calculation. A renovation need not reset wear completely. |
| 2501567, 17, 22–23 | A physical argument asks whether the same 1,000 passages concentrated in one hour cause more damage than over ten. | Page 22 doubles the stress. Holding strain increment fixed in the displayed formula gives a fifth power of stress and a factor of 32. The totals give about 48. Supply the missing history dependence, then vary duration while holding stress fixed. |
| 2501909, 1, 12, 15, 17 | A field table and worked answer send the opening reader to a specific place to check the interpretation. | Three transverse peaks do not establish three simultaneous walkers in the counterexample extended to three lanes. The reliability statement also changes meaning across pages. |
| 2504218, 1, 19–21 | A table sets truth beside recovered parameters and intervals. The generator's age is 257, inside the 240–280 prior. | Say on p.1 that this is a synthetic trial. Make a second generator with lanes used at different times and test interval coverage across repeated trials. |
| 2511565, 7, 16–17, 23 | Field advice places a scale in the photograph. The team distinguishes separated and mixed two-way use. | Equation 41 subtracts 3, then the prose compares the result to 3. A distribution with ordinary kurtosis 4 has excess 1. The readings would give opposite answers. A calibrated threshold could be used, with labeled examples. |
| 2524491, Finalist, 18–19 | The illustrated cross-section turns the failure of one observable into a search for a second. | Are all downward jumps repairs? Include a naturally layered material as a negative control. Show which depth differences low-cost equipment can distinguish. |

**Two checks with different implications.** In 2501567, p.22, `(34,300 Pa)² / (2 × 30 GPa)` gives about `1.96 × 10⁻⁸ MPa`. Even taking the printed `1.96 × 10⁻³` as given, substituting the displayed numbers in the next line yields `1.318 × 10⁻⁷`, against `2.3 × 10⁻⁹` printed there. This is a discrepancy in the worked arithmetic. It leaves open the possibility of a different implementation.

In 2501909 the body actually supplies information needed to fix the summary. Of six ages, five estimates fall within 5% of the reference. That is 83.3%. Assuming independent comparable trials, the two-sided exact 95% binomial interval is approximately **35.9% to 99.6%**, as on p.17. That interval includes probabilities above 95% and many far below. Even a perfect sample would require 72 independent successes for its lower limit to exceed 95% under this convention. The six steps may share a history, in which case even independence needs defense.

## Compress it into a field recommendation

> Two wear bands support two preferred routes. Our 800-crossing simulation reproduces them with both paired and alternating users. Treat simultaneous use as unresolved unless the site supplies an independent constraint. Compare dated records of opening hours and passage counts with a measured upper bound on single-file capacity. If even the low count exceeds that capacity over the available time, single-file use alone cannot explain the evidence.

This is an original illustrative passage. In a real submission name the assumption behind the capacity bound. For example, with at least 800 crossings during at most 600 seconds and a defensible solo headway of at least one second, at most 601 slots are possible even allowing both endpoints. If the count falls to 600 or the bound on headway is relaxed to 0.75 seconds, the exclusion fails. Timing modern comparable traffic can test plausibility. Treat transfer to the historical site as a separate assumption. A ruler and repeat photographs can check registration error cheaply. They cannot recover time labels absent from the model.
