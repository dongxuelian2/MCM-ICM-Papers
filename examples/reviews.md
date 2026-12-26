# Do two good ratings bring another reviewer?

The [2020 C prompt, pp.1–2](https://comap.org/component/zoo/?element=71992483-3d3b-47dc-a146-3c901bdea04f&format=raw&item_id=3350&method=download&task=callelement) asks whether certain ratings prompt more reviews and then asks about the *type* of review. The marketing director wants a recommendation the team can defend. This is an opportunity to specify what would count as persuasion.

## Six distinct readings of one clause

The [six Outstanding papers](../data/readings/2020C.tsv) report different comparisons. A reader cannot vote among their conclusions as though all six had tested the same hypothesis.

| Team and PDF page | What the authors actually compare | A question for the editor |
|---|---|---|
| 2002116, 19 | A waiting-time measure after five or ten extreme ratings, depending on category | The smaller number means faster posting. Does the baseline include slow products that never reach such a run? |
| 2003717, 17–18 | Monthly share of one-star ratings and subsequent average length, testing two lags | Is there information beyond product age, seasonal effects and lagged length? |
| 2004647, 17–18 | Positive, neutral and negative labels on the next review after runs of two to five | How many runs have a next review at all? The authors expand coverage and still doubt the low-rating evidence. |
| 2007707, 1,21,24 | Quarterly indicators and sentiment, plus a check on training annotation effort | Can a small change in aggregate sentiment still change a quarterly alarm? |
| 2009116, 19–21 | Future review counts and sentiment discounted by time, plus comparisons of emotional language and stars | Are two reviews on the same date actually ordered? |
| 2010638, 8–10,16 | Helpfulness, stars, review length and reputation series | Do the claimed curve shapes agree with the scale and the fitted coefficients? |

## A new comparison with the supplied data

The category names below denote **files**. Some titles in the pacifier file describe other baby products. The [product audit](titles.md) checks a winning paper's named examples and repeats our two-date comparison under a narrower screen.

This experiment tests a related, deliberately narrower question. We use the [three public files](https://github.com/Ryan0v0/MCM2020_problemC/tree/9a92ac7ef15988b609130b674d2ee54d760c1403) pinned as `attachment/2020C/*` in the [catalog](../data/sources.csv). No review text or customer identifiers are distributed here. Run `python examples/reviews.py` and then `python examples/review_null.py`. The latter requires NumPy. Both accept a directory containing the three original TSVs as their single argument.

| Category | Reviews | Distinct product parents | Active product dates | Dates with multiple reviews of that product |
|---|---:|---:|---:|---:|
| Hair dryers | 11,470 | 473 | 10,408 | 904 |
| Microwaves | 1,615 | 55 | 1,435 | 128 |
| Pacifiers | 18,939 | 5,432 | 17,889 | 874 |

**Observation rule.** Collapse each product parent's reviews on the same calendar day. Each active date after the first can end a two-date run. A high run has only four- or five-star reviews on both active dates. A low run has only ones or twos. Consecutive *active* dates may be weeks apart. Runs can overlap. For each definition compare a qualifying end date with every other eligible end date, including mixed ratings. The other group changes with the definition. Reserve 30 full days after the index date through the file end of August 31, 2015.

**Primary outcome.** Did the same product receive another review in the next 30 days? Code absence as zero, even if the listing ceased to be available. A 30-day window is a managerial choice. It is independent of any claim that the paper authors used this window.

**Two secondary outcomes.** Among positive follow-ups, measure the fraction with four or five stars on the next active day and the mean natural log of one plus the word count that day. Here positive follow-up means at least one new review. Strip markup after decoding HTML entities and split on whitespace. The first proxy is a rating, so a review praising one feature while assigning three stars need not be counted as favorable. Neither measure identifies emotion without error.

### Where the story changes

All gaps in this table are **percentage points** on the primary outcome. The comparison column gives eligible run dates versus other eligible dates. Products counts distinct parents contributing both types within at least one year.

| Category | Run | Comparison | Pooled gap | Same product and year | Products | Also match prior pace | Same-product shuffle interval |
|---|---|---:|---:|---:|---:|---:|---:|
| Hair dryers | High | 5,476 / 4,150 | +3.00 | −0.02 | 120 | +0.36 | −1.40 to +1.17 |
| Microwaves | High | 505 / 814 | +7.92 | −1.76 | 28 | −1.59 | −4.51 to +4.84 |
| Pacifiers | High | 8,115 / 3,861 | +5.89 | +0.44 | 339 | +0.58 | −1.34 to +1.77 |
| Hair dryers | Low | 287 / 9,339 | −17.75 | +0.85 | 69 | −0.06 | −6.08 to +5.21 |
| Microwaves | Low | 240 / 1,079 | −16.27 | +1.74 | 27 | +4.64 | −8.70 to +8.73 |
| Pacifiers | Low | 207 / 11,769 | −17.64 | +1.38 | 79 | +1.11 | −7.41 to +6.71 |

**What changed?** In the microwave file, 357 of 505 high-run dates and 511 of 814 other dates were followed by another review. This gives 70.69% versus 62.78%. Now compare only within product and year, retaining 417 and 437 dates in 64 strata. For a stratum with $a$ run and $b$ comparison dates, weight each mean by $ab/(a+b)$, then normalize by the sum of weights. This puts both groups on the same mixture of strata and gives zero weight to cells lacking either side. The results become 78.76% versus 80.52%. Both the population and weighting changed. Giving each contributing product equal weight gives a gap of −3.32 points. The additional pace column matches the preceding inter-review-day gap in three bands, 1–7, 8–30 and over 30 days.

**A control that can surprise the author.** Keep every active date and its number of reviews fixed. Exchange the whole day's ratings and lengths with another day of equal size within the same product and year by uniform random permutation. Rebuild the runs, comparison groups and contrasts each time. Among 999 shuffled microwave histories the pooled high-run gap has median +8.75 points and a central 95% range of +5.55 to +12.01. An association this large is compatible with a record where the order of daily content within these blocks was randomized. Group composition and posting schedules alone can carry a signal.

For **all six** primary comparisons both the pooled and matched observations fall inside their respective central 95% shuffle ranges. This reference requires exchangeability within blocks. It preserves features such as seasonally busy dates and product-year rating composition, but can erase drift in satisfaction or changes in the mix of customers inside a year. Only 11,945 of 17,889 pacifier dates even have an exchange partner. The result cannot establish that influence is absent. It does remove the need to invoke influence to explain these particular contrasts.

### An exception and a second trap

- Out of 18 outcome-by-category-by-run cells, the share of high ratings following a low run for dryers is the sole cell outside its shuffle range under both schemes. The matched gap is −0.81 points versus +1.22 to +15.79 under shuffling. The reference can be positive because arranging a fixed, scarce set of low days into a run changes what remains available for the next draw. The whole-product bootstrap interval for the gap itself is −7.41 to +6.07. This isolated exploratory departure merits a new time window or independent sample. We made multiple comparisons without an adjusted rejection rule.
- For dryers after high runs, the matched gap in subsequent high-star share is −5.63 points. A product bootstrap gives −7.51 to −3.90. Yet the shuffled range is −6.31 to −2.49. A consistently negative descriptive contrast can be typical of reshuffled histories. Resampling whole products describes variation in the observed comparison. Randomizing order asks whether that comparison needs the observed sequence.
- Requiring five consecutive days of exclusively one-star reviews leaves just four eligible run dates for dryers, 38 for microwaves and none for pacifiers. This helps explain why a transparent refusal to generalize from long low runs can be informative. These counts depend on our tie rule and eligibility definition.

Read [324 alternative comparisons](reviews.csv) including runs of two, three and five and stricter single-star endpoints. Blank cells have no contrast. Read the [18 order checks](review_null.csv) for the two-date definitions. Intervals are empirical 2.5th and 97.5th percentiles of 999 permutations or 999 resamples of contributing products with replacement. The scripts use separate seeded streams by category and verify the original contrasts through two implementations. Repeated dates from the same product never become independent samples in the bootstrap. The convenience files and unknown review-selection process limit broader inference.

## A letter paragraph we could defend

> Track recent runs as a reason to read the comments, especially complaints about the same feature. For microwaves, another review arrived within a month after 71% of two-date favorable runs, versus 63% of other eligible dates. That advantage disappeared when we compared like products in the same year. We would spend the first month checking recurring complaints against returns before buying promotion on the strength of a rating streak.

Returns are proposed follow-up data. They do not enter the historical analysis. The letter makes one choice and states what would change it. The available files do not show who viewed a review, how many people bought the product, how many could have posted or which exposure was assigned at random.
