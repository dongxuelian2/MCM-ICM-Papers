# What changes when a judge pushes back?

Use `python examples/claims.py` for the four recalculations below. The page numbers refer to the archived copies. The local contradictions, proposed revisions and numerical extensions are our readings unless a judge is explicitly credited. None of these exercises reconstructs an entire submission.

## A dispute the panel could not resolve

[Kathleen Shannon, 2016 A, pp.3–4](https://faculty.winthrop.edu/abernathyz/MathComps/2016_MCM_A-Com.pdf) tells a remarkably useful story. Measuring cooling in a tub and extrapolating beyond a beaker impressed the panel. A form of the cooling law that predicted the wrong limit and a later correction split it. After considerable debate the panel awarded Outstanding by majority vote. One side credited the recovery. The other expected a team using a standard equation to get it right.

A strong candidate is [54164](https://raw.githubusercontent.com/Jackksonns/MCM-ICM-Outstanding-Papers/75746d23a76b10e6e2a7c37eaafddc00bb96ccd5/2016/A/54164.pdf), pp.8–11. The match is **inferred** from the distinctive combination of beaker data, bathtub measurement, dimensional extrapolation and correction of the limiting temperature. Shannon gives no control number. We keep the case unlinked in the [comment ledger](../data/commentary/2016.tsv).

The manuscript deserves a careful defense. Its symbol list defines $T$ as excess above room temperature. For this choice the displayed differential equation $dT/dt=-kT$ is sensible. But the list describes $T_0$ as initial bath temperature, the prose changes language and the first solution uses $T_0$ as the initial excess. The regression subsequently shifts by ambient temperature. A reader using absolute readings in degrees Celsius gets an entirely different limit.

**Repair the equation where it appears.** Use $B$ for the thermometer reading, $A$ for constant room temperature and $k$ in inverse minutes. For the no-inflow baseline, write

$$B(t)=A+(B(0)-A)e^{-kt}.$$

Substitute zero, a long time and $B(0)=A$ on the same page. Changing the origin of the temperature scale by ten degrees must change both thermometer readings by ten while leaving the cooling rate unchanged.

A second check comes from the lower plot on p.11. Starting near 16 degrees excess, its last point is near 12 after 60 minutes. With $k=.00448$ per minute one gets 12.23. Dividing that coefficient by 60 and still calling it a per-minute rate gives 15.93. Dividing by 60 would be appropriate **per second** with time then measured in seconds. Also, $k$ being constant leaves it with units. A dimensionless shape factor can adjust a rate but needs a reference rate to set the clock. These are our observations about the printed units. The judge did not make this second allegation.

## When a correction preserves the decision

[48649, pp.27–30](../data/readings/2016A.tsv) computes the distance from an ideal on four criteria. The continuous comfort entry differs between p.27 and Table 7. Use 10.6021 from p.27, which also matches the ideal in equation 5.14. With two unequal entries and an ideal at one endpoint, absolute distance divided by range must yield 0 and 1. Several entries in equation 5.16 lie strictly between them.

| Reconstruction, lower wins | Continuous | Intermittent |
|---|---:|---:|
| Printed matrix with displayed weights | .36243 | .14037 |
| Range rule with consistent endpoints | .70 | .30 |

The weighted totals in the paper agree with the printed matrix to rounding. The local issue is one stage earlier. The winner survives both reconstructions. Under the range rule each criterion gives its entire weight to one disadvantage however small the raw difference. The verdict switches when the sum of weights on water use and operative difficulty drops below half, assuming the paper's preferred directions and weights summing to one. This is an informative sensitivity analysis to give the reader while asking how the normalization was actually implemented.

## When feasibility depends on the noun

The [2016 F submission 46634](../data/readings/2016F.tsv), p.1, projects 637,000 annual arrivals across six routes. It also proposes fewer than 50,187 transfers per month. The routes do sum to 637,000. If one transfer is needed for each arrival in that same year, even equality yields 602,244 transfers. At least 34,756 people would need another arrangement. With a strict integer cap the gap is larger.

Do these rates count the same people? A transfer might be a different stage of travel. Define each flow, opening queue and exit before declaring an inconsistency. A one-row conservation check would turn the numerical tension into a question about waiting and support. The [other two accounts](../data/readings/2016F.tsv) illustrate unresolved overflow and rerouting.

## When the practical question is a margin

[70545, pp.12–13,20](../data/readings/2017B.tsv) compares the means of 1,000 simulations per design. The controlled design loses .408 in reported hourly throughput units. Using the paper's independent-samples assumption and its printed standard deviations, the estimated standard error is .225. The paper compares a one-tail area to .025. The corresponding two-sided normal approximation gives about .070. Both conventions leave equality unrejected at 5%.

A manager asking how much throughput can be lost needs a different sentence. The approximate two-sided 95% interval for the loss is **−.033 to .849**. Its upper bound clears an illustrative tolerance of 1 but fails a tighter threshold of .5. Agree on an operational margin before seeing the estimate. The two-sided interval uses a one-sided upper tail of 2.5%. For paired traffic realizations one would need the differences within pairs. None of this tests whether the simulator counts at the [required end of the plaza](https://contest.comap.com/undergraduate/contests/mcm/contests/2017/problems/2017_MCM_Problem_B.pdf).

The waiting-area design gains 1.251 over existing flow and 1.659 over controlled flow. Saying the gain is about 1.6 without naming the comparator invites the wrong subtraction. An editor can fix this before attempting a more advanced test.

## Moving a paragraph to the front

[55583, 2017 C, pp.1,17,23](../data/readings/2017C.tsv) promises an answer about lane dedication. Its conclusion has the material for a stronger opening. Here is a fresh rewrite of that claim, using the authors' numbers.

> In our simulation of busy road sections, performance improved most sharply near 45% cooperative vehicles. Reserving two lanes helped later, from about 68% adoption. At 95% or more the reserved lanes themselves became crowded. These estimates assume synchronized vehicles need no safety interval. We would retest the cutoffs with positive gaps and traffic carried between road sections before changing lane rules.

The second team [55278, p.20](../data/readings/2017C.tsv) finds a superficially similar trigger around 70%. Its curves are close together there. Compare the **gain**, lane count, road segment, driver affected and resolution of the adoption grid before arguing that two independent models confirm a universal 70% rule.
