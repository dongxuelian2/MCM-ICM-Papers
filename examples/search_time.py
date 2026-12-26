"""Accounting exercise from 2015B-38720, PDF pages 45–48. No trial-level data."""
from math import isclose, sqrt

# (label, finds in 24 hours, mean among finds, SD among finds, printed SE)
bayes = ("Bayesian update", 475, 6.21463, 5.37383, 0.246568)
stripe = ("Spiral stripes", 399, 4.76078, 3.24672, 0.162539)
N = 500


def cost(method, miss_charge):
    _, finds, hours, _, _ = method
    return (finds * hours + (N - finds) * miss_charge) / N


def main():
    for method in (bayes, stripe):
        name, finds, hours, sd, se = method
        # The denominator implied by the printed standard error supports our reading.
        assert isclose(sd / sqrt(finds), se, rel_tol=1e-5)
        print(name, f"{finds/N:.1%} found, {hours:.2f} h per find, {cost(method, 24):.2f} h per trial capped at 24")
    threshold = (bayes[1] * bayes[2] - stripe[1] * stripe[2]) / (bayes[1] - stripe[1])
    assert isclose(cost(bayes, threshold), cost(stripe, threshold))
    print(f"Equal cost for a charge of {threshold:.2f} per unresolved case")
    print(f"Difference at 24 hours = {cost(bayes, 24) - cost(stripe, 24):.2f} h per trial")


if __name__ == "__main__":
    main()
