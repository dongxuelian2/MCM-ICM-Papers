"""Static accounting bounds for a conditional reading of 2015 C, PDF p.3."""
from decimal import Decimal as D

# Counts of posts. Cost per post per year in units of median salary.
RATES = ((10, ".5"), (20, ".6"), (25, ".2"), (25, ".3"), (110, ".1"), (150, ".3"), (30, ".05"))


def annual_bounds(occupied):
    costs = sorted(D(s) for posts, s in RATES for _ in range(posts))
    if not 0 <= occupied <= len(costs):
        raise ValueError(occupied)
    return sum(costs[:occupied], D(0)), sum(costs[len(costs) - occupied :], D(0))


if __name__ == "__main__":
    total = sum(n for n, _ in RATES)
    target = total * 4 // 5
    full, _ = annual_bounds(total)
    low, high = annual_bounds(target)
    print("Posts", total, "annual full cost", full)
    print("Two years with exactly", target, "filled each month and annual rates prorated")
    print("Minimum", 2 * low, "proportional", 2 * full * target / total, "maximum", 2 * high)
    print("Concurrent vacancies manageable at 2/3 active", D(total) * D(".10") * 3 / 2)
    for churn, hiring in [(25, 22), (35, 31)]:
        for months in (3, 6):
            print(f"At {churn}% churn and {hiring}% new hires per year, "
                  f"{months} months per search needs {hiring * months / 12:.2f}% slots on average")
