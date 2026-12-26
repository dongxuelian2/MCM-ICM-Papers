# When a good table would give the wrong advice

Read the final verb in [2001 A](https://contest.comap.com/undergraduate/contests/mcm/contests/2001/problems/mcm.php). The team director wants thresholds for choosing a rear wheel, an application on a time trial, **and a judgment of adequacy**. The last instruction makes the table itself a candidate for rejection.

**The author's test.** Kelly Black, both author and judge, reports that many submissions handled the table. Applying it and evaluating it separated papers. Comparing total times under a plausible riding assumption helped some teams answer the real question. The same account says wheel aerodynamics could consume effort needed elsewhere. See [the issue, physical pp.73–76](https://faculty.salisbury.edu/~tvbanks/2001mcmsolutions.pdf#page=73) and the [evidence ledger](../data/commentary/2001.tsv). This is direct evidence for this problem. It does not identify the mark awarded for any particular calculation.

## Change the course until the advice breaks

[Stellenbosch, 2001A-23413, Tables 5 and 6](https://faculty.salisbury.edu/~tvbanks/2001mcmsolutions.pdf#page=40) gives both the locally preferred wheel and times for four segments. In the two-wheel choice, the disc wins two segments and the standard wheel wins two. The disc wins over a greater distance, 57.5 versus 33.7 km. Summing the times separately confirms it by 48.1 seconds. The article also considers a third wheel. We retain the pair in the assignment.

**Our counterexample.** Hold the printed pace per kilometre on each segment fixed. Move $x$ km of route from AB, a slight descent, to BC, a climb. The distance margin in favour of the disc is $23.8-2x$ km. The first segment saves 97.9 seconds over 40.8 km for the disc, while the second costs it 36.2 seconds over 17.5 km. The total time advantage in seconds is

$$
48.1 - x(97.9/40.8 + 36.2/17.5).
$$

| Distance moved | Net kilometres won by disc | Seconds saved by disc | Decision by time |
|---:|---:|---:|---|
| 0 km | 23.8 | 48.10 | Disc |
| 8 km | 7.8 | 12.36 | Disc |
| 11 km | 1.8 | −1.05 | Standard |
| 11.5 km | 0.8 | −3.28 | Standard |
| 15 km | −6.2 | −18.92 | Standard |

The rules disagree between about 10.765 and 11.9 km. At 11.5 km the rounding uncertainty from the printed times alone is at most 0.44 seconds, too small to remove the reversal. This bound assumes the listed distances are exact and each leg time was rounded to a tenth of a second. Pacing, route geometry and wind can vary much more. The construction changes the mix of sectors on an abstract course. It makes no claim about what would happen if a real hill were extended.

The crucial sentence costs one line in a report.

> The disc wins more road, but the climb costs it more seconds per kilometre than those wins can now repay in total.

Two other [journal versions](../data/editions/2001.tsv) illustrate different moves. Team 297 delivers a table, then on p.57 recommends re-running the full course under alternative winds. Team 496 on pp.66–70 walks through a particular climb and distinguishes its aerodynamic result from the director's handling decision. Each answers the last question in a different way.

## Change the preference until the winner switches

The [2013 A prompt](https://contest.comap.com/undergraduate/contests/mcm/contests/2013/problems/) combines integer pan count with even heating at the edge. The [four recovered previews](../data/editions/summaries.tsv) add a useful contrast to the [two longer Outstanding copies](../data/readings/2013A.tsv). Each of the four mentions rounded rectangles, yet the evidence varies from threshold advice to analytic endpoint calculations to a physical size comparison. Consult the [image index](https://www.hanlin.com/archives/85826) for the public summaries. Two of the four images have no visible control number. The page labels supply the attribution for those.

Team 19178 reports a shape that scores the same at different weights. That statement can be interesting on its own. **How much confidence in the purchase does it warrant?** With normalized benefits $n$ and $h$, the score is $h+p(n-h)$. A fixed design has zero slope exactly when $n=h$. Nothing here compares it with another pan.

Consider our invented normalized scores. All three alternatives are Pareto efficient. Each gives up something relative to each other design.

| Design | Count benefit | Evenness benefit | Score when count weight is 0.5 |
|---|---:|---:|---:|
| Round | .30 | 1.00 | .65 |
| Strip | 1.00 | .30 | .65 |
| Middle | .60 | .60 | .60 |

The middle design never wins a weighted sum. Its score is fixed at .60. The better of the two others always reaches at least .65. Yet the middle design minimizes **worst regret among the three fixed choices** over all weights. Its largest shortfall is .40, against .70 for either specialist. These maxima occur at endpoints because regret is the maximum of affine functions of the weight. No randomized choice or mixing of pans is allowed here.

That yields three distinct claims a team could make in a magazine insert. One design is insensitive on its own scale. Another is best for a stated preference. A third claim concerns the smallest worst loss when a customer cannot name a preference. Each requires a different calculation. The hypothetical numbers neither describe nor refute team 19178's actual product.

**Two more checks from the previews.** In 18439 the order of the two measures and the endpoint advice invite opposite readings of $p$. Write both endpoint winners beside the formula. In 22550 a 20 by 40 cm pill is set against a 23 by 33 cm pan. Under semicircular ends and a plain rectangular comparator, areas would be 714.16 and 759 square cm. A 20 cm wide pill of the latter area is about 42.24 cm long. Rounded sizes, different radii or a different reference shape could explain the discrepancy. Print the actual area and show whether the correction costs a whole pan.

Run `python examples/reversals.py` for [the timing experiment](wheels.csv), [the weight sweep](pan_weights.csv) and the area calculation. To borrow the argument, name the proxy the client requested, identify the outcome they ultimately care about and design the smallest change that can separate them.
