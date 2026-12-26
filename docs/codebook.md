# How to read a case

Each record is an editorial reading of one available copy. The unit is a contest, problem and control number. Reused numbers in different years are distinct. Page numbers count **physical PDF pages from one**, including cover sheets. Use the hash and URL in [papers.csv](../data/papers.csv). The typeset page number in the footer may differ by several pages, or even restart.

## Keep four voices separate

| Field | Whose claim? | What the field can establish |
|---|---|---|
| `assignment`, `audience`, `locator` | Prompt, compressed | A checkable task, audience or constraint in the statement. When the recipient is implicit, audience gives the reader we use for design. |
| `reading`, `evidence`, `pages` | Our interpretation and an observation about a particular submission | How a passage works, what the authors report, which comparison a reader can inspect. Reported results can be wrong. |
| Signed commentary | Identified author, judge or organizer | What that speaker said for a given contest, round or example. Praise and criticism can refer to different parts of the same submission. |
| `interpretation`, `trap`, `test`, `exhibit`, `challenge` | Research suggestions | A hypothesis about emphasis, a possible error, an experiment, a visual to make, or a question for revision. A proposed check does not assert that the team omitted it everywhere. |

The two TSVs sharing a stem are the compact unit for retrieval. `data/briefs` has one row per problem. `data/readings` has one row per paper. Tables are UTF-8. The page list includes the opening, evidence and any other passages singled out in the note. Labels describe **dominant** functions. A single paper can do several things. A coded frequency describes the selected move, never the prevalence of every occurrence of the word.

## Three local scores

Read `scores` as a three-character string, including zeros. Do not sum it. The dimensions answer different questions, on different parts of the paper. This rubric measures what a reader can recover from the selected passages. No COMAP weights or thresholds are implied.

| Position | 0 | 1 | 2 |
|---|---|---|---|
| O, opening payoff | Names a problem, plan or method without an answer | Gives a direction, diagnosis, relative result or general recommendation | Gives a recoverable answer such as a computed quantity, named choice or operational rule |
| W, warrant | Assertion or description without an inspectable worked instance | Instance, derivation, trace or illustration | Discriminating comparison against an alternative, data, changed input, bound or benchmark |
| B, boundary | No consequence of a limit visible in the cited evidence | Names an exposure, directional cost or scope restriction | Shows how much, when or for whom a conclusion changes or survives, including a concrete trade-off |

O refers to the first physical page in this copy. A cover, index, opening of the paper without a separate summary or other unavailable summary can receive `-` in the first position. A method name, input count or contest parameter by itself earns no numerical credit. Evaluate W and B at the focal argument, drawing on the page list. A flawed comparison can still be visible and score 2 for W. The specific problem with it belongs in `challenge`. A low score describes a passage in a copy and says little about the rest of the work.

For instance, 2012B-13955 earns `022`. Its abstract promises a schedule and a sensitivity study. Its table makes the first late trips visible and its memo changes the recommended mix. The same submitter can thus be a strong model for testing and a cautionary example for the opening. The award commentary provides an external check on precisely this distinction.

## Coding decisions

Choose one primary value per field. Where the title and prose diverge, classify the strongest framing move in the opening, including a distinctive title when it does real work.

- **Lead**. `task` starts from the ask. `context` describes the world or stakes. `gap` challenges an accepted approach. `question` opens an inquiry. `scene` puts a reader in a specific situation. `analogy` borrows an explanatory image. `method` foregrounds the technique. `answer` leads with a choice or result. `cover` indicates an uninformative front page such as contents.
- **Story**. `mechanism` builds behavior from parts. `construction` turns requirements into a feasible object or process. `inference` recovers an unseen state, ranking or forecast from traces. `alternatives` compares rival designs, assumptions or policies. `boundary` centers on a threshold, regime or trade-off. `audit` tests a claim or uncovers failure. `portfolio` joins several models or tasks. `translation` carries calculations into an audience's decision or implementation.
- **Check**. `illustration` shows an example. `derivation` makes a relationship traceable. `bound` checks a limit or invariant. `case` applies an approach in a concrete setting. `measurement` compares against independently described observations. `fit` compares with the calibration data or an unspecified split. `holdout` withholds observations or labels. `comparison` pits alternatives against each other. `scenario` changes circumstances. `sweep` varies a parameter across levels. `ablation` removes or adds a component. `replication` shows variability across runs. These labels capture the reported demonstration. A holdout label does not certify independence.
- **Risk**. Choose the main revision target. `units` covers arithmetic, scales and denominators. `calibration` covers parameter choice or error magnitudes. `identification` concerns competing explanations, circular reasoning or proxies. `stability` concerns sensitivity of the decision. `transfer` concerns use outside the case. `objective` concerns values, aggregation and who benefits. `feasibility` concerns real constraints, time or resources. `communication` concerns navigating, reconciling or acting on the text. A risk is a selected question, never a count of proven errors.
- **Problem family**. Use the main intellectual burden, independent of letter. `mechanism` explains a process, `design` creates a physical or procedural solution, `allocation` schedules or distributes scarce resources, `inference` estimates a latent state or predicts an outcome, `evaluation` constructs a standard or ranking, and `policy` defends action under conflicting interests. A classification is an analytical choice. Use the exact problem as the finer comparison unit.

When extending the corpus, keep the primary observation and a possible objection in separate fields. Code the same passage twice if an interpretation is uncertain, retain the alternative in a review log, and check whether the substantive conclusion changes. Always record the page of a surprising number or discrepancy. Do not turn a missing page into a zero.
