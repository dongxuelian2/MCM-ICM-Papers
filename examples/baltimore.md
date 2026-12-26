# The field name that could move every shelter

[2025 D, pp.2–4](https://contest.comap.com/undergraduate/contests/mcm/contests/2025/problems/2025_ICM_Problem_D.pdf) explicitly treats decisions about messy data as part of modeling. It asks who benefits, whose life is disrupted and how two projects affect safety. This makes data preparation a potential lead story. Two neighboring problems offer different rules. Unlike [2025 C](medals.md), this statement permits additional data.

We examined the [four Outstanding submissions](../data/readings/2025D.tsv), all four rendered mayoral memos and selected model pages. [baltimore.py](baltimore.py) reads the [official archive](https://contest.comap.com/undergraduate/contests/mcm/contests/2025/problems/2025_Problem_D_Data.zip). [shelters.py](shelters.py) draws the figure. The exercises reconstruct printed decisions and vary their assumptions. We do not have the teams' programs.

## 1. Follow a single rider from column to decision

![Reversing a rank-like field changes the entire shortlist for 25 shelters](shelters.svg)

Team **2507692** gives a tangible goal, protecting passengers waiting in bad weather. Pages 13–14 min-max scale `Stop_Rider` and assign 60% weight to ridership and 40% to the lack of a shelter. For new construction among unsheltered sites this orders stops by the chosen ridership column. Page 16 considers location too.

The dictionary in the ZIP is tentative about `Stop_Rider`. Its rank correlation with `Rider_Tota` across **2,654** stops is **−.9798**. The three largest recorded totals are 2,527, 2,488 and 2,484 with `Stop_Rider` values 1, 2 and 3. The column behaves very much like a ranking, with exceptions. We cannot infer its exact administrative definition. The sum of boardings and exits agrees with `Rider_Tota` at 2,017 stops and differs by just one at all the others.

For a hypothetical budget of 25 equal-cost shelters, pick the highest scores among 2,295 unsheltered stops. Resolve ties by ascending numeric stop ID. These are sums of recorded movements during the source period. Passengers can be counted more than once. The figures measure exposure to a proposed intervention, without estimating the intervention's causal effect.

| Ridership field | Eq. 12 boardings | Eq. 12 total movements | With location, boardings | Eq. 12 after trimming, boardings |
|---|---:|---:|---:|---:|
| Stop_Rider | 0 | 10 | 22 | 0 |
| Rider_Tota | 17,768 | 32,276 | 16,817 | 3,691 |
| Rider_On | 18,636 | 31,418 | 17,241 | 3,788 |

The total-movement and boarding lists share 21 of 25 stops under the untrimmed rule. Neither overlaps the first list. At budgets 10, 25, 50 and 100 the first and second lists share **zero** stops under each of four specifications. The result concerns the priority screen. Later cluster and construction decisions can change it. We cannot identify the final stop list from the dots on p.18.

- For the location version we use p.16's 60/20/20 and the center on p.15. Each proximity is one minus the absolute distance in that coordinate divided by the maximum such distance, a stated reconstruction choice.
- For trimming we apply p.13's interquartile rule to the chosen field before scaling it. The cutoff is 1.5 interquartile ranges beyond each inclusive quartile. This removes 131 of the unsheltered sites on total movements, including precisely the busiest candidates. Verify exceptional demand before treating it as bad data.
- For a waiting shelter, boardings are a closer exposure measure than all movements. A council concerned with equity could reserve part of the budget for sites with long waits or limited alternatives. Publish the resulting displacement and the expected benefit to each group.

[All 48 selections, IDs and overlaps](baltimore_shelters.csv)

## 2. Can a five-stop map be reconstructed?

Team **2504188**, pp.15–18, publishes a service radius, triangular area bounds and five coordinate pairs. This is enough detail for an independent check. We integrate the union of spherical caps using longitude slices, clip to the printed latitude limits and oblique boundary, and sum disjoint latitude intervals with spherical area weights. The sphere has radius 6,371 km. The coordinates are those printed, including different numbers of decimal places.

| Radius | Before | After | Gain in percentage points |
|---:|---:|---:|---:|
| 200 m | 44.86% | 57.68% | 12.82 |
| 250 m | 57.15% | 75.46% | 18.31 |
| **300 m** | 67.99% | 88.74% | 20.76 |
| 350 m | 77.29% | 95.74% | 18.44 |
| 500 m | 92.99% | 99.93% | 6.94 |

The printed 300 m result is **61.37% to 78.13%**, a gain of 16.76 points. Our level and gain differ. Expanding the original 41 in-area stops to 61 in a surrounding box leaves the 300 m result unchanged. Refining 1,024 to 4,096 slices changes the gain by less than .002 percentage points. An independent haversine simulation with 199,809 accepted points gives 68.09% to 88.84%. These checks support the reconstruction under its stated mask. Another city polygon, eligibility filter, coordinate rounding, or sampling scheme could produce a different value. The exact mask and original sample are needed to resolve the discrepancy.

The direction survives all [radii tested](baltimore_area.csv). The mayor still needs to know which residents can walk to a stop. Area can include parcels without residents, and a circle can cross a highway. Compare a resident-weighted path measure with the simple area metric. The authors themselves warn on p.18 against comparing stakeholder polygons built from different destinations.

## 3. Does a raw row count certify a repair?

Team **2519935**, pp.1,5–6, puts imputation in the opening. In **565,495** directed `edges_all` rows we independently count **354,420** missing names and **9,953** rows with at least three numeric OSM identifiers. These agree with the described volumes. Of the latter, 6,698 have blank names. Removing them before counting changes the denominator.

A lookup using the complete ordered tuple of identifiers and a unique nonblank name elsewhere in this same sheet recovers **zero** missing names. Even allowing any constituent identifier to match any component of a named row supplies a candidate for only **2,164** blanks. Some matches may be ambiguous. This test does not include another street file, external records, continuity at a junction or a naming convention for unnamed paths. The raw count by itself cannot establish successful completion. Publish the lookup table, join keys, and proportion filled by each source, then retest the graph with unresolved links retained.

[Road counts](baltimore_edges.csv) · [Paper and prompt keys](../data/readings/2025D.tsv)

## 4. What did the mayor get?

| Team | What the page makes easy | What deserves the saved space |
|---|---|---|
| 2504188 p.25 | A bridge photo, two project images and app screens make safety a visible thread. Both projects share a construction warning. | Replace one image with the coverage result, area definition and a project-specific hazard. |
| 2507692 p.24 | Repeated project, benefits and drawbacks labels are easy to scan. Rail and shelter works have different costs. | Quantify the protected passenger population and separate construction risk from waiting comfort. |
| 2516219 p.25 | Side-by-side panels preserve estimates for two projects. | The bottom strip describes model limitations. The mayor also needs the disruption to drivers beyond the lane threshold on p.23 and an explicit safety comparison like the conflicts on p.18. |
| 2519935 p.24 | A simple sketch and parallel paragraphs distinguish recurring bus costs from construction delays. | Bring one travel-time estimate, a safety measure and the unresolved link issue into the decision. |

Only **2516219** brings numerical outcome changes onto the memo. Even here the claim shifts. On p.18 the bus share rises from 12.7% to 18.3%, a gain of 5.6 percentage points or 44.1% relative. Page 25 describes an increase in ridership. This holds as stated when total trips stay fixed. If trips decline by one third, bus trips change by a factor of `(2/3) × .183/.127 ≈ .961`. Ask for the base before promising more riders.

A strong assignment-specific test is to mark each project with five separate colors for the affected group, gain, harm, safety mechanism and monitoring decision. If all negative markings sit in the section about limitations of the model, the mayor's question is still open.
