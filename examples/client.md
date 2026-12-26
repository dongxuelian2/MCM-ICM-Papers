# A prompt that tells us how it will be read

[2024 F, pp.1–2](https://contest.comap.com/undergraduate/contests/mcm/contests/2024/problems/2024_ICM_Problem_F.pdf) is unusually explicit. The following four requests are **in the prompt**. The tests in the right column are **our translations into writing practice**. No scoring weights are supplied.

| Expressed interest | A test for the draft |
|---|---|
| Creativity in choosing the client | Replace the client's name with its closest rival. Underline the decisions that now make no sense. |
| Creative, justified selection of modeling processes | Give one reason a familiar alternative cannot represent this client's decision. Show what changes under it. |
| A strong connection between project and client | Put a resource and a missing power on the same line as the task they constrain. Identify the partner and commitment required. |
| A direct connection between data analysis and design | State which project choice changed because of a particular comparison. Say what would have been proposed had the result gone the other way. |

A five-year, measurable reduction is central. A wider complex system is an **option**. Choosing it adds an obligation to defend both the benefit and cost of the extra complexity.

## Five readings of creativity

We examined all [five available Outstanding submissions](../data/readings/2024F.tsv), including their rendered client pages. Their results are claims in contest models.

| Client page | How the choice changes the story | Where the argument remains exposed |
|---|---|---|
| 2409949, p.21, WWF | Knowledge about a particular species and region motivates the project. A limit on the client's powers prompts a partnership with Interpol. | The memo's large title panel occupies space that could carry p.19's projected gap with and without the program. Explain what happens to the measured count when reporting improves. |
| 2413565, p.24, LVMH | Substitute materials and reputation give a firm a reason to act. The memo names a potential government partner and a modeled $128.06 million annual upside. | What is under the firm's direct control? Distinguish that revenue mechanism from the assumed change in worldwide activity. |
| 2417340, p.23, an international conservation nonprofit | A three-by-five table assigns a year to each stage and distinguishes staffing and participation. | A category of organizations still leaves authority uncertain. The tiny table packs more detail than the reader needs to approve the first step. Bring the total impact and uncertainty into view. |
| 2422054, p.2, Tanzania's president | An early memo couples conservation to employment and the government's short horizon. The long-run result is separately framed. | Tie each growth number to a start and end period. Preserve subgroup effects. |
| 2426941, p.24, WWF | Four rows of chevrons separate objectives and actions. The prose explicitly relates resources, reach and mission to the choice. | The same organization appears in the first row of this table. State why it is the best fit for these different tasks and where partner authority enters. |

An unusual company is one answer to an explicit creativity request. Two teams still selected WWF. This small sample contradicts a strict rule against familiar clients. It cannot estimate a premium for novelty. An economical way to show originality is to make an ordinary client's constraint change the architecture of the project.

## Which percentage should survive to the memo?

Run [client.py](client.py). Four examples concern the **meaning** of quantities before any judgment of external realism.

### Probability of doing all the work

2417340, pp.20–22, defines success by all three strategies clearing a 95% implementation threshold. A separate sentence gives an expected reduction of about 23.5%. One is a delivery event and one a modeled outcome. For probabilities of delivery `a, b, c`, the intersection lies between `max(0,a+b+c−2)` and `min(a,b,c)`. The lower bound follows by bounding the probability of any failure by the sum of the three failure probabilities.

| Reading | Inputs | If independent | Range without independence |
|---|---|---:|---:|
| Three probabilities printed on p.21 | .8286, .9185, .9960 | .7580 | .7431–.8286 |
| Integer events implied by (33) and the stated distributions | .7456, .5905, .9960 | .4385 | .3321–.5905 |
| Use (34) instead for the second cutoff | .7456, .9185, .9960 | .6822 | .6602–.7456 |
| Stress case on p.22, replacing the second printed probability | .8286, .7373, .9960 | .6085 | .5619–.7373 |

The reported .651 lies **outside the first row's bounds**. Dependence alone cannot explain the gap. The middle inequality in (33) simplifies to `1 − 0.16k ≥ .95`, hence `k ≤ .3125`. For an integer that means zero. The printed `1.25` in (34) permits one. We used 166 trials at .1536, five trials at .10 and a Poisson mean of 30 from pp.20–22, rounding cutoffs downward. Several readings are possible. None establishes the intended inputs. The stress percentage around 60.8% is independently recoverable to rounding from the displayed components.

### Score or chance?

2413565, pp.20–21, uses a normalized weighted sum of component probabilities. This can be the expected fraction of weighted objectives achieved. For five equally important activities each with probability .872, that score is .872. Under independence the probability of completing all five is only .504. With arbitrary dependence it can range from .36 to .872. This is an illustration of a distinction, with invented equal inputs. Clearing a financial threshold is yet another event. Moving to 17.54 from the 25.6 billion on p.21 gives a 31.48% drop. Starting with the 26.5 billion upper estimate in the statement recovers 33.81%. Declare the reference and its status as an estimate.

### Annual quantity or annual change?

2422054, pp.2,18,23. A modeled annual count falls from 46,650.64 in period one to 33,555.44 in period five. That is 28.07% across four transitions, about 7.91% per transition if constant. Repeating a 28.1% reduction four times would imply 73.28%. The 47.5% salary claim on p.2 can be compared with about 29.6% and 57.9% in the two wage series. It would require roughly 63% weight on the larger growth rate for a fixed weighted average of those changes. Explain why those weights represent the client.

### Down to or down by?

2426941, pp.1,20,24. On a baseline of 100, a fall **to** 52.4 means 47.6 lost. A fall **by** 52.4 leaves 47.6. Both readings appear on p.20. The population result also moves from 9.3% in the opening to 6.1% in the memo. Different settings or a goal versus a projection could account for this. Label the series and state both levels in one table before choosing the verb.

## A one-paragraph client test

> We seek authorization for the first year of a five-year program. Our organization can deliver the public engagement work. The second activity depends on a partner's authority, so the first milestone is a signed commitment. Report participation and an independently assessed outcome separately. If records increase as reporting improves, compare the new detection rate with the baseline before declaring a rise in underlying activity.

This is a partial rewrite illustrating dependencies. An actual submission must fill in the client's identity, evidence behind that design choice, amount requested, year-five difference from a named counterfactual, and a probability tied to **that** event. Reading only the assignment headings would miss how insistently this problem asks the team to explain why the data led to the proposal.
