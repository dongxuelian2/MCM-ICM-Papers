# Experiments for the writing team

Choose a case by problem. Some studies also compare related years. The shorter exercises below cover budgets, switches, forecasts, continuity, traffic, search and staffing.

| Starting problem | Experiment or reading |
|---|---|
| 2001A | [When a good table would give the wrong advice](reversals.md) |
| 2002B | [What the CEO can still see](overbooking.md) |
| 2011B | [A lower bound, a map and one missed point](repeater.md) |
| 2015B | [What happened to the misses?](misses.md) |
| 2016A | [What changes when a judge pushes back?](claims.md) |
| 2019C | [The county that appears more than once](counts.md) |
| 2020A | [Which port gains most?](ports.md) |
| 2020B | [Five winning foundations, two traps in “best”](sand.md) |
| 2020C | [Do two good ratings bring another reviewer?](reviews.md) |
| 2020C | [When a car seat wins a pacifier contest](titles.md) |
| 2020D | [A recommendation from 38 matches](season.md) |
| 2022A | [What survives the handover?](handovers.md) |
| 2022C | [The four exhibits a head judge selected](ceiling.md) |
| 2022E | [Two good answers to an uncomfortable value judgment](forest.md) |
| 2022F | [A treaty clause should change something in the model](equity.md) |
| 2023A | [What does “minimum” mean when the response is a curve?](richness.md) |
| 2023C | [A forecast for one day, a forecast for one word](reports.md) |
| 2023D | [What happens to a goal after success?](goals.md) |
| 2023E | [Can the last page stand alone?](flyers.md) |
| 2023Y | [A number a broker should decline to quote](boats.md) |
| 2024A | [One adjective, five different comparisons](stability.md) |
| 2024C | [The coach can be right about one question and wrong about another](tennis.md) |
| 2024D | [The year the client would check first](lakes.md) |
| 2024E | [A community can ask who pays](letters.md) |
| 2024F | [A prompt that tells us how it will be read](client.md) |
| 2025A | [Two paths, how many people at once?](stairs.md) |
| 2025B | [Can the council spend the money in the memo?](juneau.md) |
| 2025C | [A hiring story can be true by construction](coaches.md) |
| 2025C | [When 94% accuracy misses every new winner](medals.md) |
| 2025D | [The field name that could move every shelter](baltimore.md) |
| 2025E | [What would make the farmer change course?](priorities.md) |
| 2025F | [A change in what gets counted can be the story](reporting.md) |

## When is an 800-dollar gap worth fixing?

Run `python examples/budget.py` for [14 checks](budget.csv) on all [five 2021 B requests](../data/readings/2021B.tsv). The [problem](../data/briefs/2021B.tsv) gives an approximate equipped unit price, asks for a constant-price projection and requires an annotated budget. These are checks on printed accounts from a contest. The scopes of the purchases differ.

| Team | What to preserve | What to check before signing |
|---|---|---|
| 2116496, p.25 | Separate infrastructure, equipment, maintenance and accessories | The components total 2,499,200. The stated approximate 2,500,000 is sensible rounding. Label the year and separate future scenarios. |
| 2105363, p.23 | The text explains why 134 + 62 + 4 units enter one line | The two extended amounts sum to 2,400,230 against a header of 2,401,030. This second 800 gap can be localized. Multiplying 200 by the printed 10,390 supplies the missing 800. Repricing both rows leaves 1.712 difference from the header. Check unrounded inputs. |
| 2127300, pp.1,18,24 | The initial and enlarged inventories expose a 21-unit change | The increase is 210,000. Its parts should be 30,000 and 180,000 at the stated price. One printed component is 18,000. The last pages also need a header check. |
| 2104673, pp.22–23 | Use a short letter and attach an expenditure form | Summing every row gives 156,000. Identify which components, if any, are already included in the first row. Explain the unit-price basis. |
| 2102199, pp.20,22–23 | A geographic breakdown separates ordinary and extreme needs | Diagonal lines in two cells leave differences of 820,000 and 560,000 unexplained within the table. Repeat the service condition behind the price, including unsuccessful trials. |

An **annotation** should link the quantity to its scenario and state what the price already buys. Check units × price, sum of extended lines, headline request and current versus future commitments separately. The same numerical discrepancy can reflect deliberate rounding or an unexplained line. A correct total can coexist with a large component error.

## Three different reasons for a switch

The [2019 E prompt](../data/briefs/2019E.tsv) asks what happens to a cost-benefit analysis when we count ecological services. Run `python examples/switches.py` for three independent calculations using [the papers](../data/readings/2019E.tsv). These thresholds are our extensions.

**How wrong could the estimate be?** Team 1916129, pp.16–17, gives a house private costs of $38,342.87, pollution and degradation costs of $41,913.72 together and benefits of $77,576.45. Its traditional cost/benefit ratio of .49 becomes 1.03. The environmental allowance is just $39,233.58. Reducing those two environmental entries by $2,680.14 in total, about 6.39%, would bring the project to break-even. Table 16 explores individual 1% changes in upstream inputs. Those perturbations have a different meaning from a common error in the two final valuations. Compare the latter tolerance with evidence on uncertain prices before deciding the case is secure.

The printed house benefits exceed the sum of their displayed components by $2. The cut using the components changes from 6.394% to 6.399%. This is a low-priority discrepancy. A more consequential question concerns the subway on p.17. Dividing present value by annual amount gives 4.570 for maintenance and 27.676 for service income. At the stated 3% rate the factors for five and sixty end-of-year payments are 4.580 and 27.676. Ask when each cost starts and stops and where maintenance during operation is booked. The ratios alone cannot establish the cash-flow schedule.

**How much of a cost must the developer pay?** Team 1924813, p.19, gives a miniature example. Two options cost $2,000 and $2,200 before charges, and impose $500 and $200 damage respectively. If a fraction of damage is charged, the more expensive option becomes strictly cheaper to the developer above 200/300, or two thirds. Here a value judgment and a policy instrument enter after valuation. Neither supplies an error bar for the damage.

**Can this test ever overturn the decision?** Team 1902917, p.18, compares a benefit score of 9 with costs of 4.705 + .295a after adjustment and 4.142 + .858a before. For a weight a in [0, 1], both cost scores top out at 5. The choice would survive the entire weight range even if one line were much steeper. This is an exact result conditional on the component scores. Direct the next experiment toward the conversion from money to scores and the uncertainty of benefits.

For a decision memo, lead with the option, name the rival, give the gap in their common unit, and identify the smallest plausible change that matters. A graph of two smooth curves can hide the fact that the relevant threshold lies outside its frame.

Use these as rehearsal material. Each starts with a claim in a report, then asks which calculation would change the sentence. Most scripts use the Python standard library. The [second set](claims.md) covers a divided judging panel, a decision matrix, a capacity check, an equivalence claim and a summary rewrite.

## Is the number a forecast or a promise?

[2018 C](../data/briefs/2018C.tsv) explicitly separates no-policy forecasts from proposed renewable consumption targets. [72969](../data/readings/2018C.tsv) prints the same eight numbers as goals on pp.1 and 24. On p.20, Table 7 also prints eight targets, with the increase over the forecast in parentheses. Run `python examples/compact.py` to reconstruct the [full diagnostic](compact.csv).

| State and year | Memo, billion Btu | Table target, billion Btu | Table increase | Increase if memo was the baseline |
|---|---:|---:|---:|---:|
| CA 2050 | 1,227,217 | 1,473,000 | 20% | 20.03% |
| AZ 2050 | 175,154 | 210,000 | 58% | 19.89% |

The table is printed to .01 in units of $10^{14}$ Btu. Allow ±500 billion Btu for rounding and half a percentage point for the reported increase. None of the eight summary numbers fits the corresponding target. Six are compatible with a **baseline** obtained by dividing a possible target by one plus a possible rate. Both Arizona rows fail even that explanation. This finding cannot identify which calculation or revision the team intended.

**Repair for the governors.** Give each state a row with current use, no-change projection, proposed target, incremental requirement, and the action that would cover it. Generate both documents from those rows. Check the implied increment independently before shipping. An automated check that the memo and summary agree would pass this example.

## Read the verb before choosing the chart

![A journey with four disjoint windows of 4.87, 9.43, 13.70 and 18.19 hours, separated by three gaps above 54 hours.](contact.svg)

The [2018 A prompt](../data/briefs/2018A.tsv) asks how long communication can last on the same path. [Team 77845](../data/readings/2018A.tsv) gives a striking 46.20 hours on p.1. The endpoints in Table 6 on p.18 sum to 1,925 km of coverage. The arithmetic works. The word *continuous* needs a different calculation. If a ship moves outward along the stated distance coordinate, crossing all four intervals at 41.67 km/h, the largest uninterrupted window spans only 758 km. Contact elsewhere or on a different route would require new evidence.

The chart above is an original reconstruction. Run `python examples/contact.py`. Every gap occupies its share of the axis. Compare [88255, p.16](../data/readings/2018A.tsv) for the same idea under different assumptions. That team's line diagram makes the holes explicit but two endpoint labels differ from its prose. One can borrow the visual idea while generating the labels from the underlying table.

**A magazine lead for this scenario**

> The ship can hear the station for about 46 hours over the trip, yet the longest single contact lasts just over 18 hours. The first gap lasts nearly 63 hours. A crew relying on a continuous weather report would need another way to stay in touch between windows.

## 1. Can we recommend a passing rule?

The [2014 A statement](https://contest.comap.com/undergraduate/contests/mcm/contests/2014/problems/) asks about light and heavy traffic and then changes orientation and control. The [eight papers](../data/readings/2014A.tsv) include a useful disagreement. These are reports of the authors' own models.

| Outstanding team | Where the result turns | What a rival team could ask |
|---|---|---|
| 25142, pp.21–22 | Switch at 1.5 vehicles/s. Both reaction time and speed rules change for automation. | Does a switch still pay after holding the controller fixed? |
| 26333, p.52 | Slower traffic can make it easier to reach a ramp. | Can the fastest policy strand people short of their exits? |
| 29282, p.28 | In heavy traffic, intelligent control improves flow while average speed drops. | Which outcome defines improvement? |
| 29911, pp.22,26 | Keep-right wins overall in the authors' comparison. Energy costs converge in jams. | Are these three criteria independent at fixed density? |
| 30532, pp.20,25 | Lane choice wins the aggregate evaluation. Random braking moves safety and flow in different directions. | What happens to the verdict when a value judgment changes? |
| 31333, pp.1,14–15 | Unrestricted passing can win on flow. The implementation cannot fill the grid and a lane comparison also varies density. | Isolate the number of lanes from the number of cars per lane. |

### One tractable disagreement

For a rehearsal, take the last question. Can a visually large advantage of one rule disappear merely by changing how we define comparable traffic? Run `python examples/traffic.py`. Inspect the [480 matched runs](traffic_trials.csv) and [paired differences](traffic_contrasts.csv). This is an original toy experiment. It neither reproduces those submissions nor estimates real road effects.

**Design.** Each lane is a ring of 100 cells. One in three cars can move at most three cells per tick, the rest five. At rest initially, they ask to accelerate by one up to this cap. A car is blocked if another car occupies the requested distance ahead, including its end cell. In the return rule a blocked car tries moving left, a clear car right. In the free rule only blocked cars change lanes and try either side in random order. Both require the target strip from two cells behind through the desired distance ahead to be empty. Simultaneous claims to one cell cancel. All cars then move up to the remaining forward gap, with probability 0.16 of losing one unit of speed. A second experiment sets that probability to zero.

The same initial cells, driver types, tie breaks and slowdown draws are used for paired runs within each condition. The code discards 60 ticks, measures 180 and starts again from each of 24 seeds. Flow is total distance divided by length and observation time. Speed is distance divided by cars and time. Hence at fixed load the two contain **exactly the same ranking information**. Lane changes and drops of at least two speed units are per 100 car-ticks. No crash data enter this model.

### Put the comparison before the recommendation

| Lanes | Cars | Fraction of cells occupied | Return speed | Free speed | Paired difference ± one Monte Carlo SE | Pairs favoring return |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 60 | .30 | 1.719 | 1.734 | −.015 ± .008 | 6/24 |
| 3 | 60 | .20 | 2.759 | 2.757 | +.002 ± .010 | 11/24 |
| 4 | 60 | .15 | 3.189 | 3.048 | +.140 ± .024 | 21/24 |
| 2 | 40 | .20 | 2.745 | 2.732 | +.013 ± .010 | 14/24 |
| 4 | 80 | .20 | 2.752 | 2.762 | −.010 ± .011 | 10/24 |

Read down the first three rows to see what happens if the same traffic gets more road. Then compare the last two rows with the middle row to see what happens at fixed occupancy. The four-lane result changes substantially. An apparent advantage of .140 cells per tick at 60 cars is absent at 80. Both questions are reasonable. They describe different interventions.

**A possible summary passage**

> On the four-lane ring, returning right gained .14 cells per tick with 60 cars. At the same occupancy as the three-lane case, the gain disappeared. At that load returning right required 4.10 changes per 100 car-ticks versus 2.01 under free choice. If extra maneuvers are costly, we would retain free choice at this load and test exit access next.

**What limits the sentence.** The estimate of simulation noise is the sample standard deviation of paired differences divided by √24. It says nothing about omitted behavior, settling time or plausible parameter ranges. Zero slowdown gives tied flows for all 24 heavy three-lane pairs. Calling this idealization a safety benefit of automation would outrun the experiment. Mirroring the lanes and tie preference preserves all totals by construction. A ramp on only one side would break the symmetry. The code also checks unique occupancy, one unimpeded slow car and a full grid. Test the two features driving the desired recommendation before adding more apparatus.

## 2. Can we trust one printed number?

Run `python examples/consistency.py` to reproduce [eight comparisons](consistency.csv). These were deliberately selected after reading the papers. Inputs come from rendered pages and the plot reading is approximate. A mismatch flags a question about the **printed account**. It does not demonstrate that the underlying computation failed. These examples cannot estimate an error rate.

| Case | What a skeptical editor can do in a minute |
|---|---|
| [2006 A, 783](../data/readings/2006A.tsv), pp.2,7,10 | Convert .01 m/h on the graph to 1 cm/h. The prose scales both peak and cap by ten on p.7. Their ratio still gives the stated 45 minutes per hour. Correct the units without inventing a different schedule. |
| [2011 A, 11199](../data/readings/2011A.tsv), pp.11–12 | Multiply the stated 18 m radius by π. The printed 28.274 m arc would match an 18 m diameter, consistent with the following width column. |
| [2011 C, 8882](../data/readings/2011C.tsv), p.19 | Read the 10^12 multiplier on the liters axis. At 2055 the curves are roughly 4.6 and 2.1. The text reports the gap in billions. A 10% allowance for reading the graph cannot close that discrepancy. |
| [2011 C, 11422](../data/readings/2011C.tsv), pp.18–19 | At .10 and α = 200,000 the total is smaller than the seed cost. On the next page a different panel with the same two costs has a plausible total. Recompute from unrounded inputs before choosing the cheapest row. |
| [2013 B, 22362](../data/readings/2013B.tsv), p.26 | Sum all four zones. The shortfall in the printed total is exactly zone G's 161.6 in units of 100 million yuan. Check whether the range of the formula excluded its last row. |

**At the deadline.** Have a teammate start with the recommendation, locate its display, then reconstruct one cell using only the preceding definition and units. Check direction, scale, denominator, horizon and the closest competing option. Export the summary, figure annotations, letter and totals from one results file when possible. A coherent unit error can preserve a ratio. An incorrect exponent can change the decision. Prioritize the latter first.

## 3. Which search finds the plane faster?

Read [2015B-38720](../data/readings/2015B.tsv) on physical pp.1,45–48. This Outstanding paper has a strong opening device. It removes a comforting assumption in stages and asks what imperfect sensors cost. Page 1 associates a 4.7-hour mean with finding 95% in a day. The closest match to the time belongs to a different row in the body. We could not establish whether another run produced the opening pair.

| Plan | Found within 24 hours | Still missing | Mean hours among finds | Mean hours per trial capped at 24 |
|---|---:|---:|---:|---:|
| Bayesian update | 475/500 (95.0%) | 25 | 6.21 | 7.10 |
| Spiral stripes | 399/500 (79.8%) | 101 | 4.76 | 8.65 |

**Evidence and reconstruction.** The counts and times among finds come from the paper. The printed standard errors equal the standard deviations divided by the square roots of 475 and 399 to rounding precision. That supports the conditional interpretation. The last column is our own calculation. For a row with $k$ finds at mean time $t$, charge the full 24 hours to each unresolved trial and compute $(kt+(500-k)24)/500$. Run `python examples/search_time.py` with the unrounded entries from the tables.

The rows change order. The second policy can have a lower time among finds because its successes may be easier. With a common unresolved charge of 24, the first policy costs about 1.54 fewer hours per trial. If the team defines a score that prices unresolved searches separately, the two rows tie at a charge of 13.85. This artificial break-even price is **not** a shorter search deadline. Estimating discovery rates at other times would require event times. The aggregate rows cannot establish which individual cases the methods share or yield paired uncertainty.

**A replacement summary passage**

> In 500 simulated searches per plan, updating after missed sightings found 95% of targets within a day, compared with 79.8% for spiral stripes. The update took longer among successes, 6.21 versus 4.76 hours. It still saved 1.54 hours per trial when we counted each unresolved search as a full day. We would choose it for a one-day search.

**An airline version**

> A first pass can miss debris. We will update the search map after every pass. In our simulation, this plan left 25 searches unresolved after a day, compared with 101 for the alternative in 500 trials each. Conditions at sea may change those odds.

This is an illustration of reporting a historical contest simulation. The endpoint is locating a target. Survivor outcomes and operational performance are unmeasured.

## 4. How many people does this budget train?

The [2015 C problem, pp.2–4](https://contest.comap.com/undergraduate/contests/mcm/contests/2015/problems/2015_ICM_Problem_C.pdf) gives seven job categories with annual training costs in units of median salary σ. Four [Outstanding papers](../data/readings/2015C.tsv) report the following figures on their first pages.

| Team | Recruitment over two years | Training over two years | Can 80% occupancy survive both higher churn rates? |
|---|---:|---:|---|
| 33572 | 32.8σ | 141.79σ | No |
| 33900 | 19.14σ | 10.87σ | No |
| 35778 | 26.22σ | 140.15σ | No |
| 37284 | 38.2σ | 127.08σ | Yes, with specified recruitment rates |

**Start with a bound.** Each filled position incurs its listed rate throughout the year in this illustration. Multiply the seven staff counts by the seven rates in Table 1 and sum. A fully occupied firm costs 87σ per year for training. For two years at exactly 296 of 370 positions filled every month, the cheapest 296 positions cost 113.6σ and the dearest cost 162.2σ over the period. Occupying 80% of each category in expectation gives 139.2σ. Run `python examples/staffing.py`.

This fixed-fill calculation is a benchmark. The task asks for a forecast, and simulated headcounts can vary. We cannot deduce an error from distance to 139.2 alone. For team 33900, the monthly plot on p.15 and definition on p.11 make a useful follow-up possible. Show how many worker-months accrue cost at each level and where the factor of twelve enters. If only selected employees train, name the eligibility rule. Run a zero-turnover, fully occupied case before introducing the network.

**Then test the decision.** Team 39160, a Finalist, points to a simultaneous limit of 37 open searches on p.13. Processing two thirds of vacancies is incompatible with that limit from 56 vacancies onward. This is a useful argument even if another team proposes hiring 31% of positions per year. A flow and a concurrent stock can coexist. If that annual rate is interpreted as completed hires per post, a smooth steady pipeline with one search per hire uses 7.75% of posts at three months per search and 15.5% at six. Only the former fits under 10%. Burst arrivals can still exceed the limit.

**A writing move worth keeping.** Put the fixed-office answer before the expansion scenario. Break the budget out by who receives training. A manager can then see whether the recommended staffing level needs a larger office, quicker searches, or a different definition of service.
