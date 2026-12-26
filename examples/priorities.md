# What would make the farmer change course?

The [2025 E statement, p.2](https://contest.comap.com/undergraduate/contests/mcm/contests/2025/problems/2025_ICM_Problem_E.pdf#page=2) asks for advice about economic trade-offs, sustainability and incentives. We reviewed the **rendered letters** of [all five available teams](../data/readings/2025E.tsv), including one Finalist. Cover the technical pages. What could a recipient still learn about the cost of changing course?

| Paper and physical page | Useful choice | What gets lost |
|---|---|---|
| 2502355 p.26 | Numbered actions, then the two-part recommendation from p.23 and a tax or subsidy route | No break-even labor cost. The supplied copy places the letter after 25 other pages. |
| 2508861 p.25 | A pilot, expansion, a cooperative, dates on a broad arrow | The small italic instructions are harder to read than the repeated list of options. What evidence should delay expansion? |
| 2515136 p.25 | A cost comparison travels with the letter. Short-run income risk is explicit. | Tiny axes and orange prose over an illustrated field make the initial loss hard to recover. |
| 2515324 p.25, Finalist | A plain page with four bullets, generous whitespace and a return to the accounting idea | The promised cost savings have no magnitude. A policy request is hard to find. |
| 2517273 pp.24–25 | Joint equipment purchase and concessional finance make policy concrete | The letter starts below the sensitivity plot and continues on the references page. The wide spread of possible returns on p.22 disappears. |

Page counts alone can mislead. The copies of 2508861 and 2517273 end in AI reports, explicitly outside the 25-page budget. The copy of 2502355 ends in the letter. We can observe the layout, not the history of the submitted file or a penalty.

## A coefficient cannot establish whose interest wins

2508861 pp.1,20–21 uses $F=\lambda F_1+(1-\lambda)F_2$. Table 3 gives a dimensionless $F_1$ of 243.58, $F_2$ of 13,484.36 USD per month and $\lambda=.57$. The authors interpret the coefficient as evidence of a preference for ecology. The terms in the displayed units are 138.84 and 5,798.27. Even this comparison cannot settle the issue. A constant added to either objective would change its share of the total while leaving the optimizer unchanged. **Compare differences between feasible options.**

Suppose another plan B loses ten ecological points and earns an extra $100 a month relative to the printed A. B is our hypothetical example. Its feasibility is unknown. For money expressed in units of $u$ dollars the difference A minus B at a fixed coefficient is $5.7 - 43/u$. It changes sign at $u=7.54$. With dollars B wins by 37.3. With thousands of dollars A wins by 5.657. Nothing on the farm changed.

To preserve preferences use a rate in dollars per ecological point, or convert the coefficient to $\lambda/(\lambda+u(1-\lambda))$ when dividing dollars by $u$. Recompute with `python examples/priorities.py`. [All eight comparisons](priorities.csv) show that converting the coefficient consistently keeps B ahead. The actual exchange rate that would justify A in this example is above $10 per point. Ask who pays that difference and whether it arrives before a payment is due.

## A proof can create an extra burden

The appendix on p.24 invokes concavity of $-\ln x$. Its second derivative is $1/x^2>0$. Even if a variance is convex, substituting it in $-\ln(1+v)$ does not generally yield a concave function. For $v=x^2$ the value at 3 lies .08126 **below** the mean at 2 and 4. Equation 23 also subtracts a weighted term that the appendix treats as concave. A positive weighted-sum rule cannot settle that sign. The proof must use the actual decision variables and feasible region. These observations expose a gap in the argument. A different argument or a restricted domain might still certify the result.

## A more useful letter in three sentences

Here is an illustrative handoff for the **hypothetical** pair above. In a submission replace the conditions with measured values and identify the local program.

> Plan B brings in $100 more each month. Choose A only if protecting the extra ten points is worth more to you and your buyers, and you can cover the monthly gap. Before expanding, ask the cooperative for a signed premium or shared-cost agreement and check the first season's cash balance.

The committee needs to know how the index is calibrated. The farmer needs to know what the point difference buys and who bears the loss. Each document should make the same conditional choice easy to find.
