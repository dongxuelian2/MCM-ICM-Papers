# A number a broker should decline to quote

[Spring 2023 Y](../data/briefs/2023Y.tsv) is unusually clear about which data may travel. Use the supplied listings, add documented features if useful, and **find comparable Hong Kong listings**. The same year's winter [C](../data/briefs/2023C.tsv) constrains analysis to supplied data. Check the exact permission before sending a teammate to collect a second sample.

## Two ways to lose a good argument on the way to a client

[2330646](../data/readings/2023Y.tsv), pp.15–16, supplies a particularly helpful anchor. Find a named 2010 monohull in the workbook. For Jeanneau Sun Odyssey **45 DS**, the single Washington, UK and French listings and the mean of three Spanish listings recover all four non-Hong Kong entries of Table 6 to the displayed precision. The team supplies the Hong Kong figure. Both it and Washington show USD 249,000. The underlying sheet uses the DS suffix. Document the variant crosswalk and listing dates before treating these as like for like. A row count becomes a sales volume in the caption on p.21. Even flawless price matching would leave that inference untested.

An app can hide incompatible units. Page 15 calls 145,057 and 166,592 mean squared errors. Page 23 prints the square root of a **sum** of squared differences for Hong Kong. If those are the displayed losses and the 9 and 11 offers in Table 5 constitute the two samples, the corresponding root mean square errors are USD 48,352 and 50,229. These are conditional conversions. The exact split, arrays and run that produced the printed values are unknown. Put an error in dollars and the number of comparable offers beside the app output.

[2332142](../data/readings/2023Y.tsv), pp.18–19, holds some boat attributes still and substitutes regional predictors. An appealing question becomes hard to verify. Table 8 pairs a catamaran t statistic of −3.103 with p = 0.0003. For a conventional central Student t test even the one-sided **normal** tail at 3.1035 is about 0.000956. Finite positive degrees of freedom give heavier tails. Rounding alone cannot reconcile that pair under this interpretation. Ask for a labeled contrast, pairing, degrees of freedom and calculation. The two t statistics have opposite signs. Neither individual p-value tests whether the two hulls receive different discounts. Page 25 shrinks a figure about uncertainty to a fraction of a column and proposes a larger discount for monohulls.

## A competing display from the same workbook

[Run the check](boats.py) with the [hashed attachment](../data/sources.csv), then inspect [48 comparisons](boats.csv). The two tabs contain 2,346 and 1,145 offers. Region, hull and money are present. An actual sale, seller concession and time to sale are unobserved. The sheet supplies no Hong Kong group. This exercise tests one domestic part of the argument. A contest answer would still need the requested local sample.

| Asking price relative to Europe | All offers | Match make, variant and build year | Offers represented | Variants at least 10% above / at least 10% below | Omit one variant, range |
|---|---:|---:|---:|---:|---:|
| USA, monohulls | +13.5% | +24.2% | 520 / 2,168 | 47 / 2 of 64 | +23.4 to +25.1% |
| USA, catamarans | +5.4% | +4.1% | 248 / 843 | 9 / 5 of 20 | +1.5 to +5.9% |
| Caribbean, monohulls | −9.7% | +0.7% | 378 / 1,961 | 15 / 11 of 47 | −0.5 to +1.7% |
| Caribbean, catamarans | −9.3% | −3.7% | 573 / 1,037 | 6 / 11 of 30 | −5.0 to −2.6% |

The first column compares geometric means of all listings. For the second, subtract mean log asking prices within exact shared cells, average differences equally over shared years for each make and variant, then equally across those variants. Exponentiate and subtract one. Both mix and weighting change. Region-specific condition, taxes and seller selection remain open explanations. The 10% threshold is an illustrative tolerance. The last column describes influence, with no sampling guarantee. The file also shows coarser matching, stricter matching on reported length and an alternative that keeps only distinct seven-field tuples after trimming whitespace. Identical offers could be distinct boats.

**Rewrite for a reader about to use the figure**

> In these 2020 listings the Caribbean monohull gap nearly disappears when we match model and year. Just 378 of 1,961 offers have that comparison. Among 47 shared models, 15 go at least 10% above Europe and 11 at least 10% below. Use a model-specific comparison when available. Flag the rest for inspection. We need recent local offers before quoting a Hong Kong adjustment and completed deals before claiming a sales effect.

This structure gives the reader a number, the population it describes, an exception that matters and a concrete reason to stop. The most useful additional graphic would show actual and predicted prices against a common axis with a dollar tolerance band, listing count and a flag for unsupported variants. An unkeyed line joining unrelated variants suggests a sequence the data do not contain.
