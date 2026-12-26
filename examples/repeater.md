# A lower bound, a map and one missed point

**2011 B.** An awards judge praised the summary and the testing in 9440. A point inside the required disk is outside all eleven service circles in the printed solution. An independent layout with eleven circles passes both geometric tests. All three statements can hold at once.

![A point near the north rim falls between two service circles. The same gap is hard to see on the full map.](rim.svg)

## Why a judge might remember this paper

The [prompt](https://contest.comap.com/undergraduate/contests/mcm/contests/2011/problems/) asks for the fewest repeaters for two loads. Which users count? [Kathleen Shannon, pp.60–61](https://faculty.salisbury.edu/~tvbanks/2011mcmsolutions.pdf#page=60) reports disagreement over accepting population-based designs without stated location requirements. Compare [four papers](../data/readings/2011B.tsv). One varies the size of the pool from which the lucky users are chosen. Another explicitly contrasts a large transmission gain with the coverage offered by a simpler scheme. The unit of service is part of the solution.

**9440, physical p.1.** A narrow sidebar defines parameters. Two small plans give 104 and 108. In the main text the authors also distinguish an 11-versus-12 comparison, the chance of successful communication and a guarantee for every possible pair. [Marie Vanisko, pp.67–68](https://faculty.salisbury.edu/~tvbanks/2011mcmsolutions.pdf#page=67) singled out the scope and clarity of the one-page account despite the small type. She noted lower bounds, capacity checks and tests across region sizes, as well as the uniform population and weak local citation detail. She did not report the following discrepancy. This is our audit.

## Test the claim with the quantifier in it

[The paper, pp.11–13 and 24–25](https://raw.githubusercontent.com/Zhangxzhang20/MCM-ICM2025/4304c3d11e9fce3d226eab511d6c2bebc8510280/2011%E7%BE%8E%E8%B5%9B%E7%89%B9%E7%AD%89%E5%A5%96/B-9440-Outstanding.pdf#page=24) sets the user range at 15.28 miles. Under the uniform continuous approximation every point of a disk of radius 40 must be within range of at least one repeater. In the 1,000-user case the area of each nearest-site region times the density must be at most 119. Page 14 also uses 118. We check both. The longer repeater range exceeds the diameter in this case.

1. Draw the point $(6,39.5)$. Its squared distance from the center is 1,596.25, below 1,600.
2. Compare the eleven squared distances in Table 5. The closest site is number 8 at $(14.5012,26.5499)$. The distance is 15.49114 miles. Even rounding both coordinates at the fourth decimal moves a site by less than .000071 miles.
3. Do not stop at the counterexample. It challenges **this layout**. It says nothing conclusive about how many sites are necessary.

| Check from [the code](repeater.py) | Printed Table 5 | Our alternative |
|---|---:|---:|
| Uncovered area in square miles, outward rounded | .52490 to .53190 | 0 |
| Radius needed to cover all points, miles | 15.541 to 15.542 | 15.232 to 15.234 |
| Largest nearest-site cell in square miles | 551.76 to 554.24 | 554.75 to 557.37 |
| Highest load under continuous uniform use | 109.77 to 110.27 | 110.36 to 110.89 |

Page 24 reports 560.56 square miles for the largest cell. We clipped at the service boundary and used the printed coordinates. Its reported load and our bounds agree on feasibility of the **capacity** condition. Only around one hundredth of one percent of the disk is uncovered, enough to fail **universal** reach. The discrepancy might be invisible in both a small picture and a short random test.

### Repair the demonstration

We used a local search as a source of candidate locations. Starting at the printed coordinates, vary centers to reduce the largest nearest distance among interior Voronoi vertices and intersections of Voronoi edges with the rim. The exploratory optimizer stopped without a certificate of convergence. We imposed horizontal reflection symmetry and rounded the candidate by hand. Reproduction starts with the resulting coordinates, available in [repeater.csv](repeater.csv) and in independent integer units in the script. No property of the optimizer is needed to trust this example.

A compact version of the new layout has three sites on the horizontal diameter at −35.7, −10.9 and 5.9. Put four more at $(−24.6,23.9)$, $(−3.8,27.8)$, $(14.2,26.9)$ and $(30.6,11.9)$, and reflect those four below the diameter.

Run `python examples/repeater.py`. The script checks the entire disk with integer box bounds.

- Start with the 80-mile square. For a box with center $(x,y)$ and half-width $h$, the least horizontal distance from a site at $a$ is $\max(|x-a|-h,0)$ and the greatest is $|x-a|+h$. Sum squared component distances for exact lower and upper bounds. Discard squares entirely outside the region or entirely covered by one site. Count squares entirely inside and missed by all sites. Split every undecided square four ways.
- At the final resolution charge undecided squares only to the upper bound on missed area. For the new layout at the paper's radius, **all boxes resolve after 1,053 checks**, by depth 10. Requiring a whole box to be covered by one disk is conservative. A zero upper bound here certifies the absence of even a missed boundary point.
- For the load check, exclude a center from a box if its minimum squared distance exceeds another center's maximum. Add the whole remaining box to each possible owner's upper bound. A sole owner with the entire box in the region also gets the area in its lower bound. Multiply by $1000/(1600\pi)$. The upper bound still passes with 3.14 substituted for $\pi$.
- For each radius interval the small endpoint fails at an explicit point. The large endpoint covers the entire disk by subdivision. [The zoom drawing](rim.py) uses smooth curves sampled for display only.

**Limits.** The paper invokes a ten-circle covering result on p.25. Accepting that lower bound and its channel assumptions, the repaired construction supports eleven for the stated geometric and continuous capacity requirements. This exercise does not independently establish the covering theorem, the engineering model, a reliability guarantee for discrete moving users or optimality at 10,000 users.

## What to copy into a contest draft

Present the cheapest excluded option, the feasible alternative and a feasibility certificate in that order. Give a picture the larger job of explaining *where the tight constraint is*. For a guarantee, use the filter the reader is most likely to overlook. Test boundary points, late deadlines, small districts or the least served subgroup. If the evidence establishes almost all rather than all, quantify the difference and change the promise.
