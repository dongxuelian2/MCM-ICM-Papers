# Can the last page stand alone?

[2023 E](../data/briefs/2023E.tsv) moves from a common light pollution metric to four locations, three interventions, two local decisions and **one** flyer promoting a selected intervention. These shrinking counts are a useful outline. Each step narrows the audience. We inspected the rendered campaign page of [all eight Outstanding copies](../data/readings/2023E.tsv). We have no signed panel preferences on these flyers in the ledger.

[Structured observations](flyers.csv) · [Arithmetic checks](flyer_checks.csv) · [Recompute the counts](flyers.py)

**What survived on the page?** Three of eight name the intended place in visible text. We excluded inferred skylines and generic types of community. Two include a numerical operational setting, such as a percentage target, time window or shutoff rule. Two report a quantitative reduction attributed to action. These are different categories. Step numbers, general background statistics and team numbers count toward neither. Reader roles are our interpretations. The observations are page-specific. They cannot measure the impact on real readers.

| Team, PDF page | Design decision worth borrowing | Missing link to check |
|---|---|---|
| 2301428, 25 | Westminster, clock, 11 pm to 7 am, explicit exceptions | The operating rule is unusually specific. Make the small low-contrast conditions as easy to read as the slogan. |
| 2305598, 25 | Three pools of directed light make three reading areas | A skyline provides atmosphere. Name New York, identify the single most important action, and say why the city stays in the severe class. |
| 2307336, 23 | One horizon links a sequence of five skies. A diagonal separates problem from solution. | The city center makes a fifth view in a four-setting study. An illustration should be recognizable as such. Name the district. |
| 2308000, 23 | A 30% request for Chengdu gets its own band | Page 19 makes this an intensity change. Give the measuring point and preserve the distinction from changes in the risk index. |
| 2312411, 25 | Businesses and supervisors have separate messages | Site 28 on p.22 needs different strategies over three horizons. Lead with the first local decision and the review date. |
| 2314354, 25 | Four highlighted program names help an urban reader skim | Replace one description with an invitation to the lighting audit and the name of its city. |
| 2314817, 24 | Three action rows lead to a prominent 47.3% in Zhaotong | State baseline, horizon and what the index measures. The projected change cannot on its own quantify sleep or driving outcomes. |
| 2320131, 25 | Questions and a miniature light-path diagram introduce practical actions | Bring the first action above the background. Identify Saskatoon and give the strength of regulation behind 23.17%. |

## Three checks before promising an improvement

**Trace the denominator.** In 2314817, the 47.3% follows from .1678 to .0885 over twenty years in the second calculation on p.1. The first calculation and Figure 11 on p.13 give a site risk of .1778. That initial value would imply 50.2%. The value .1678 also appears as a class boundary. There could be two different starting conditions. Explain the choice before using a precise percentage in public.

**Trace the comparison.** In 2314354, pp.19–20, the original is .719712. The best and worst reductions are 11.65% and 4.80% for energy against 8.25% and 2.48% for planning. Comparing the best with the best and the worst with the worst favors energy. If uncertainty can vary independently by intervention, some planning outcomes beat some energy outcomes. Deciding how uncertainties co-vary matters. Calling one option robust requires a statement about which states might occur together.

**Trace an average across the page turn.** In 2312411, Table 12, the headings are on p.22 and values on p.23. Relative to the original, an equal average across all three strategies gives roughly +1.846% for crimes and −1.847% for accidents. Averaging just the first two gives +2.139% and −2.135%, close to the printed +2.140% and −2.135%. An alternative weighting may be intended. Neither comparison supplies measured effects. A reader needs the averaging rule and the simulated period, especially when a different strategy leads in each period.

## A new flyer for the same assignment

This contest illustration adapts the times and access exceptions of 2301428. The trial, manager audience and follow-up are our additions. The bar is a whole day beginning at 7 am. The two segments have a 2:1 length ratio. A building manager should be able to recover place, action, clock and exception even if separated from the technical paper. This example proposes a trial. It describes no existing law or field result.

![Westminster after eleven. A lighting trial proposal with an eight-hour curfew, access exceptions and evaluation instructions.](curfew.svg)

**Test the handoff.** Give the flyer alone to someone who did not build the model. Ask them to name the place, action, time and exception. Then give the author of the technical section only the proposed sentence of impact and ask for the exact comparison in the paper. If the action survives the first test and the number fails the second, keep the action and resolve the number before adding it back.
