# The county that appears more than once

## A prompt, a workbook and six interpretations

The [COMAP copy of 2019 C, pp.1–2](https://comap.org/component/zoo/?element=71992483-3d3b-47dc-a146-3c901bdea04f&format=raw&item_id=3363&method=download&task=callelement) names Tennessee among five states and limits model data to the supplied files. The public mirror of `MCM_NFLIS_Data.xlsx` names Pennsylvania in its notes. Its 24,062 data rows split into OH 6,354, VA 6,218, KY 5,429, PA 4,362 and WV 1,699. No row has TN. See `comparison/2019C`, `problems/2019C` and `attachment/2019C` in the [source catalog](../data/sources.csv). The mirror places the workbook in a directory labeled 2018 within its 2019 materials. These facts concern the available versions. We have no verified ruling about versions or clarifications during the contest.

All [six Outstanding teams](../data/readings/2019C.tsv) mention Pennsylvania. Five do so on p.1. The sixth, 1906204, repeats Tennessee on p.5 and reports Pennsylvania counties on p.14. This is evidence about scope in the submissions. It cannot establish what an unidentified judge would have ruled.

**A sentence to place before the first map**

> Our model covers the five states in the supplied laboratory data. The statement lists Tennessee, but the workbook contains Pennsylvania in its place. We use Pennsylvania throughout, make no forecast for Tennessee and treat an absent record as unknown until we can establish what an absence means.

## Can the team reproduce the target column?

Run `python examples/counts.py path/to/MCM_NFLIS_Data.xlsx` to rebuild [all eight years](counts.csv). The script checks the file digest and the constancy of totals within each key. For 2017 there are 3,853 rows and 429 distinct combined county codes in the sheet. The dictionary on the third sheet distinguishes identifications of a listed substance from totals covering all drugs.

| Operation for 2017 | Result | What it counts |
|---|---:|---|
| Sum H | 95,454 | Reports across listed substance rows. A person or case can contribute multiple identifications. |
| Sum I down the sheet | 4,872,816 | The same all-drug county total once for every listed row in the county. |
| Count I once per county | 257,427 | All-drug totals for county keys present in the sheet. |
| Count J once per state | 257,636 | All-drug totals for states present. |

The last two numbers differ in every year. The sheet alone does not allocate the difference. Keep it visible alongside any missing-key rule. Team 1922154, p.20, prints 257,496 for observed 2017 opioid incidents. None of these four operations reproduces that figure. A different data version, inclusion rule or adjustment could matter. Request a one-line reconciliation before comparing a simulated intervention against it.

## Two other ways to make the number accountable

- **Change the comparator.** Team 1900577, p.15, prints residual totals 47,408, 45,539 and 41,631. The last saves 12.19% relative to the first, consistent with the summary. The saving over the middle figure is 8.58%. The printed 3.9% needs another denominator or a correction. A caption with the loss, benchmark, forecast date and evaluation rows would allow a reader to distinguish a new predictor's contribution from the total gain.
- **Change the cost of a miss.** Team 1901213, p.13, explicitly challenges a classifier with 87.98% accuracy. The authors report about 12% positives. Predicting all negatives would score about 88% at that prevalence. Equal weight on the two class recalls gives (3.57% + 99.51%)/2 = 51.54%. These percentages may be averaged over different sets, so they cannot recover an exact confusion matrix. A stronger memo could report missed alerts and false alerts per period under an explicit capacity limit.

The claims above concern reporting and evaluation in a historical modeling exercise. Counts of laboratory identifications do not establish numbers of individuals, individual risks or causal effects of policies.
