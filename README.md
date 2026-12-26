# MCM-ICM-Papers

How does a team turn a mathematical result into a paper a judge can understand, question and remember? This study follows **512 manuscripts** from problem statement to argument, display and revision. It treats an award as evidence of selection. It attributes a judging preference only when a source actually expresses it.

**[Use the contest playbook](docs/playbook.md)** · [Read the findings](docs/findings.md) · [Browse worked experiments](examples/README.md) · [Reproduce the study](docs/methods.md)

## Start with a disagreement

- **A table can answer the stated question and still give bad advice.** [2001 A and 2013 A](examples/reversals.md) test the difference between winning more road and winning the race, then between a constant score and a best shape.
- **An award judge wanted a different abstract.** Compare [2012 B team 13955](data/readings/2012B.tsv), its [visual reading](data/views/2012.tsv), and the [signed commentary](data/commentary/2012.tsv). The schedule contains a useful threshold missing from the opening.
- **A panel wanted policy analysis even where the prompt left it implicit.** Read the [2022 F brief](data/briefs/2022F.tsv), [criticism](data/commentary/2022F.tsv) and [treaty experiment](examples/equity.md).
- **A count, a shortlist and a probability answer different questions.** Compare [18 medal forecasts](examples/medals.md) and [a coaching placebo](examples/coaches.md).

![A reconstruction of four separate intervals of contact. Adding their lengths obscures the gaps.](examples/contact.svg)

[Why 46 hours of contact can mean only 18 uninterrupted hours](examples/README.md#read-the-verb-before-choosing-the-chart)

## What is here

| Layer | Contents |
|---|---|
| [Papers](data/papers.csv) and [sources](data/sources.csv) | IDs, awards, public URLs, SHA-256, provenance and physical page references |
| [Briefs](data/briefs) | 103 prompts with reader, obligation, possible interpretation, trap, experiment and exhibit |
| [Readings](data/readings) and [views](data/views) | Two passes over 468 Outstanding and 44 comparison manuscripts. [Scoring](docs/codebook.md) and [page sampling](docs/visual-protocol.md) |
| [Commentary](data/commentary) | 251 attributed observations, including 99 critical and 32 mixed. [Unverified attributions](data/provisional) kept apart |
| [Additional versions](data/editions) | 23 journal articles and 10 summaries, linked separately to avoid duplicate counts |
| [Results](results) | [Case matrix](results/cases.csv), [frequencies](results/distribution.csv), [associations](results/contrasts.csv), [matched tasks](results/blocks.csv), [coverage](results/coverage.csv) and [gaps](results/gaps.csv) |

All 403 manuscripts from the [reference collection](https://github.com/Jackksonns/MCM-ICM-Outstanding-Papers) are included. One is a Finalist. Coverage is strongest in 2010–25 with **444 of 458** listed Outstanding teams. Earlier years are uneven. The 2026 roster has no analyzed manuscripts in this release. The comparison sample is selective, the two readings share one researcher, and the scores are local editorial judgments. No award probability or official rubric is estimated.

## Retrieve one problem

Python 3.11+, standard library. The first command emits one JSON object with prompt, papers, evidence, comments and source links. The second streams one line per matching problem. The last rebuilds the study tables offline.

```sh
python scripts/query.py 2022D
python scripts/query.py --family inference --negative
python scripts/study.py
```

Use author, judge, submission and researcher claims separately. Check surprising numbers on the identified page. The repository contains original notes, calculations and illustrations. Source PDFs, page images and extracted full texts remain outside version control.
