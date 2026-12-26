# A community can ask who pays

[2024 E](../data/briefs/2024E.tsv) changes clients three times. Pricing a risk can discourage construction. A community might still defend its landmark. The reader's final task is to authorize a plan. Four useful things to look for on the last page are the site decision, the consequences of the insurance model, a timetable and a price with a payer.

Read the [six independent cases](../data/readings/2024E.tsv) and [letter audit](letters.csv) together. The audit uses the addressed page itself. A numerical output here means a site valuation, modeled loss, score or estimated profitability frequency, excluding budgets, dates, input parameters and unscaled charts. These are our coding rules.

| Letter | What a resident can recover | Next question |
|---|---|---|
| 2400860, p.25, Tokyo Tower | A traditional letter with headings for the plan, schedule and budget. Five years at $320,000 a year would give $1.6 million before discounting. | Which weather exposure justifies that outlay? The body on p.22 emphasizes earthquakes. What did the local insurance analysis find? |
| 2401102, p.25, Temple of Literature | A table gives jobs, seasons, rates and reasons. It distinguishes volunteer planting at zero cash cost from strengthening at an unknown price. The preceding analysis on p.22 connects a likely insurance refusal to the project. | How many months and square meters? Three people for two days give six worker-days. At 1.4 million dong for the six, the implied monthly rate is 7 million on a 30-day basis. Check the printed 700 and the missing time base. |
| 2407414, p.25, Faneuil Hall | A four-date sequence and a broad price range sit over a background image. The timeline gives the reader an entry point. Five codes on the radar chart require the technical file. | Page 21 includes relocation for class A. Why do the site recommendations favor works at the existing location? What funds the first phase within a range spanning millions to tens of millions? |
| 2410578, pp.23–24, Huizhou | Four compared amounts, a value in two currencies and a proposed ten-year schedule. The box spills onto a second page partway through a sentence. | Are a loss fraction, cash expense and discounted total being used interchangeably? See below. |
| 2410889, p.24, Forbidden City | A 61% simulated profit frequency and a 0.618 preservation score have different meanings and both appear in the letter. Short, medium and long periods are explicit. | An allocation of at least 60% of annual net profit is a funding rule. What amount does the first phase need in a lean year? |
| 2413552, p.25, Statue of Liberty | The blue illustrated panels preserve the opening's annual $2.5 million and name an annual inspection. | At what date does the first funded action finish? Check the two scenario plots on p.17 before relying on the prose. In the Asian example on p.18, both interventions grow by 125 units across the prose endpoints. A lower final level and slower growth are different claims. |

All six letters make a cost statement. Only two carry numerical site outputs under this rule, and one of those breaks across pages. Five give more timing information than an annual recurrence alone. A clear letter can be visually spare. The Hanoi table makes omissions obvious in a way the headline totals cannot. These observations say nothing about judging weights.

## Reconstruct the Huizhou vote

[Arithmetic](letters.py), pp.20–24 of 2410578. The reported ordering in dollars is maintenance 270,234, restoration 294,765, relocation about 300,000 and no protection 389,762. The unit on p.22 is ten thousand dollars. The letter prints **27.0 million** for maintenance, about 100 times the table amount. Its own valuation implies about 7.197 RMB per dollar. The paired RMB 1,943,200 corresponds to about $270,006, supporting the smaller interpretation without importing a current exchange rate.

Fixing the label would restore the order. It would leave a deeper issue. Page 20's equation 34 sums ten discounted annual costs and losses. Page 22 describes a project as 0.85% of $1.055 million, or $8,967.50, and a loss rate of 27.60%, or $291,180. Page 23 calls about $291,000 an annual maintenance cost. Discount just that annual amount at the stated 8% for ten end-of-year payments and it totals about $1.95 million. Under the illustrative reading of *both* rates as annual, maintenance and loss together reach $2.01 million. The latter reading would make the paper's roughly $300,000 relocation option attractive, conditional on its assumption of negligible future loss. The schedule of losses and frequency of projects need clarification before declaring a switch.

**A replacement for the decision paragraph**

> Our ten-year table places on-site maintenance about $24,500 below restoration. We have not yet reconciled the annual loss line with that total. We request a first-stage inspection and a year-by-year quote before committing to ten years of work. Publish cash costs, uncovered damage and the insurance offer separately. Reopen the choice if the revised maintenance total exceeds the nearest alternative.

This paragraph is an editorial exercise. Even a persuasive vote to preserve a landmark need not imply an unconditional vote to fund a particular method. For a complete contest letter, follow the paragraph with three dated rows. Give each action an owner, cost basis, funding source and condition for proceeding.
