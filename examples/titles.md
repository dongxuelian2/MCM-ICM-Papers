# When a car seat wins a pacifier contest

**Try the first row before improving the score.** [2020 C](../data/briefs/2020C.tsv) gives the consultant three files, restricts data to those files, names three products and even defines a pacifier on p.2. This creates two legitimate populations to describe. The provided file has a verifiable boundary. A set of competing products requires a rule for membership.

## A trace from the letter back to the data

In [team 2009116](../data/readings/2020C.tsv), p.2 lists brands for the client. Page 16 links named winners to the ranking on p.15. Page 9 treats the parent identifier as sufficient to retain product identity in analysis. That is sensible for grouping rows. It leaves a marketing question unresolved.

The copy's Table 5 has nine visible entries under a top-ten heading. I joined each printed product parent to the [public data copy](https://github.com/Ryan0v0/MCM2020_problemC/tree/9a92ac7ef15988b609130b674d2ee54d760c1403) used in the [sequence experiment](reviews.md). The first entry scores 0.713 and describes a car seat. The next two describe a mattress and a monitor. The rest describe a pillow, rocker, wrap, pump, jogging stroller and crib set. Eight parents have one review apiece in the source. The rocker has three. None of these nine titles identifies a competing pacifier. The printed rankings support a concrete objection even without access to the team's preprocessing code. We have no judge comment on this table.

A useful counterexample in the same paper appears on p.17. The specific parent picked for a time series, 246038397, has 833 reviews and a title clearly identifying a pacifier. The rank table and this series have different vulnerabilities. A data issue in one need not invalidate the other.

## Can the ambiguity change our own findings?

Run `python examples/title_check.py`. The script verifies the source hashes, checks the nine joins and computes [15 comparisons](title_check.csv) using the same follow-up rule as [reviews.py](reviews.py). There are two stages.

1. Match `dryer` or `microwave` as a substring in its corresponding file, or the singular or plural word `pacifier` in the third file. Ignore case. All rows within a parent agree on the flag even when titles vary. Major categories such as Baby are too broad to resolve the question.
2. I inspected the leading titles for all 471 matched parents. I set aside [59 parent IDs with reasons](title_exclusions.csv), including dryer holders, microwave paint, pacifier storage and specialized or mixed products such as bottle sets. I retained ordinary multipacks and plush pacifiers marketed as such. This is an editorial screen. Names can omit the product word, an accessory may contain a usable device, and titles can mislead. The remaining parents are plausible examples, without a verified ground truth. Both stages were designed after seeing the table.

| File | Parent groups, full → screened | Reviews retained | Five-star share, full → screened | Next review after high run, pooled gap | Same parent and year |
|---|---:|---:|---:|---:|---:|
| Dryer | 473 → 124 | 11,037 / 11,470 | 58.45% → 58.64% | +3.00 → +2.98 | −0.02 → +0.09 |
| Microwave | 55 → 38 | 1,455 / 1,615 | 41.30% → 38.08% | +7.92 → +7.32 | −1.76 → −1.19 |
| Pacifier | 5,432 → 250 | 9,880 / 18,939 | 66.85% → 72.19% | +5.89 → +3.51 | +0.44 → +0.08 |

The last two columns compare the chance of another review within 30 days after two consecutive active dates with only high ratings against other eligible end dates, in percentage points. The comparison is descriptive. The [shuffle intervals](review_null.csv) cover the original file populations only.

**A mechanism.** In the full pacifier file 4,013 of 5,432 parents have only one review. A lone rating can put a product high in a ranking by its mean but it cannot complete a two-date run. Review-weighted and parent-weighted scores answer different questions. Requiring ten reviews alone leaves 275 parents. Combining that rule with title screening leaves 199. Volume alone still permits a pocket for storing pacifiers, for instance. An after-the-fact volume cutoff also uses future popularity, making it a poor basis for a real-time launch rule.

**A result worth qualifying.** The high-run gap within products and years stays close to zero for the pacifier file. The corresponding low-run gap goes from +1.38 to −2.54 points, with just 46 screened parents contributing both kinds of dates in at least one year. Sample size, composition and weights all change. Do not sell either sign as a reliable effect.

## A stronger handoff

> We would use the full file to understand the range of review behavior. For product comparisons we screened the titles and set aside storage, cleaning and other ambiguous listings. Of 5,432 product groups in the baby file, 250 met this narrower rule. Their five-star share was 72%, versus 67% across the file. Before copying a feature from any leader, verify its product type and the number of distinct customers behind its score.

For the editor, the quickest check is to read the names of the first and last five items that a client might act on. A column useful only for this check still deserves to survive preprocessing.
