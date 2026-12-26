# What happens to a goal after success?

The [2023 D prompt](../data/briefs/2023D.tsv) asks for a network of 17 UN goals, priorities, the next decade, success, shocks and transfer. A single decision about **what remains true after achievement** changes the answer to most of those requests. The [signed panel article, physical pp.19–29](https://www.shumo.com/nudtdb/2024MCM/ICM2023D.pdf#page=19) makes this an unusually useful case for studying how a question is graded. The problem statement and published summaries precede it. We use the signed English text for [the ledger](../data/commentary/2023D.tsv).

## How three teams read one verb

| Outstanding paper | Action after success, physical pages | What the panel valued, commentary pages | An editorial question of ours |
|---|---|---|---|
| 2303967 | 16–17. Cut the links to and from a completed goal. After ending poverty, water rises to second. | 28. Clear data preparation, an evolving model and a thoughtful discussion of new goals | A zero-variance series has no defined Pearson correlation. Which substantive reason justifies setting an edge to zero? |
| 2304962 | 16–18. A completed goal keeps influencing the others. After education succeeds, growth takes priority. | 26–27. Readers could follow the names in the discussion without the prompt. The judges missed preprocessing detail and a link threshold. | How much of the visual change comes from the layout? Pin the nodes and show the removed arrows. |
| 2300229 | 17–19. Move the goal to a maintenance queue. It can fall back. The example of a farmer facing bad weather explains why. | 27–28. The country comparisons, dynamics and shock analysis were strong. Assumptions and the conclusion needed work. | What maintenance cost makes protecting an achievement more urgent than reaching the next one? |

The papers change many things at once, including the worked country or goal. Read [the three records together](../data/readings/2023D.tsv). The following comparison isolates one difference.

## One identical starting situation

Run `python examples/goals.py`. This is a **new one-step thought experiment** to choose a model before investing in a decade forecast. It gives no estimate of UN program effects. At the next review, scores for health, jobs and water start at 89, 74 and 100. One budget can add eight to health, six to jobs or maintain water. Cap each at 100. Maximize the sum of next scores. When water has a continuing effect, it gives nine health points and one jobs point if it stays at 100.

| Treatment of water | Buy health | Buy jobs | Maintain water | First action |
|---|---:|---:|---:|---|
| Permanently solved and retired | +8 | +6 | — | Health |
| Permanent, continuing effects | +12 | +16 | — | Jobs |
| Falls 15 points without upkeep and loses those effects | −7 | −9 | +10 | Water |

Entries are total changes. See [each resulting state](goals.csv). In row two, the health investment adds only two points after the water benefit. Jobs keeps the full six. If instead water contributes $r$ health points, with $0 \le r \le 11$, health's marginal return is $\min(8,11-r)$. The next action switches at **five**. The high-value empirical question is whether the continuing benefit exceeds five, and whether it endures without investment.

### A distinction to carry into a summary

In 2300229, Tables 5 and 6 on pp.19 and 21, averages over the seventeen printed scores are 69.47 at the start, 81.94 under the new plan and 78.35 under a shock. These are consistent with the rounded totals. The corresponding numbers reaching 100 are zero, five and three. Goals 7, 11 and 12 decline under the new plan relative to the start. The unmodified policy comparator in the prose is also about 78. It plays a different role from the shock.

> Indonesia's modeled average rises to 82 under the proposed priorities, against 78 on its current path. Five goals reach full completion. Scores for clean energy, cities and responsible consumption fall from their starting values. Under the shock scenario, only three goals reach completion and the average returns to about 78.

A conclusion can now tell readers which sacrificed objective deserves a guardrail, and which parameter to measure next. An unqualified statement of 82% achievement conceals both issues.

## What the panel actually said about structure

On pp.24 and 26, the judges describe disconnected responses and an unexplained network picture as barriers to reaching final judging. Page 29 expressly favors organizing the material by theme. It is important to locate that preference in this particular panel. It is also important to read the submissions. **2304962** uses explicit problem numbers in its opening. In its contents the major sections explain network construction, choice and the effect of achieving a goal. In the body the network returns in a changed form. The evidence distinguishes a preference about the reading experience from a ban on labels.

Three figures on p.25 offer a further control. We looked up their identifiers in the [official results](https://contest.comap.com/undergraduate/contests/mcm/contests/2023/results/2023_ICM_Problem_D_Results.pdf). The network in Figure 1 came from 2303196, a Finalist (p.2). The country clusters in Figure 2 came from 2303913, Honorable Mention (p.17). The three thresholds in Figure 3 came from 2311146, a Finalist (p.5). These are illustrations selected by judges. We have no basis to call them winning templates or to infer scores for diagrams. Page 23 also names Finalists whose modeling impressed the panel. A useful move can come from any tier.

## Outline the scientific dependencies

1. **Which relationship can transmit progress?** Show a small subset of the data, sign, missing value treatment and the implied arrow. Include one plausible excluded edge.
2. **Where should the next budget go?** Compare one unit of effort at two goals on the same scale. State the time step and constraints. A drawing of who is connected cannot answer this alone.
3. **Will success last?** Apply the completion rule. Keep the layout fixed, show the changed priority and test an adverse event on the same quantity. Carry the revision through the ten-year forecast, including losses.
4. **What survives outside this setting?** Instantiate a second decision with different indicators. Identify the parts that must be re-estimated. A compact table mapping requirements to sections can close any remaining navigation gap.
