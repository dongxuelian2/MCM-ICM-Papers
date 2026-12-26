"""Audit how much of a conclusion survives a local change of interpretation.

Inputs transcribed from rendered contest PDFs. The normal approximation and
hypothetical margins below are editorial exercises with no field calibration.
"""

from math import exp, sqrt
from statistics import NormalDist


def matrix():
    # 2016A-48649, pp.27–30. Use the value on p.27, also used in (5.14).
    targets = [.0524, 10.6021, 1, 1]
    values = [[.0735, 10.6021, 1, 10], [.0524, 1.67757, .01064, 1]]
    weights = [.30, .15, .15, .40]
    printed = [[.0021, 0, 0, .9045], [0, .8364, .0994, 0]]
    ranges = [max(col) - min(col) for col in zip(*values)]
    normalized = [[abs(x - u) / r for x, u, r in zip(row, targets, ranges)]
                  for row in values]
    for name, rows in (("printed", printed), ("range", normalized)):
        scores = [sum(a * b for a, b in zip(row, weights)) for row in rows]
        print(name, "continuous, intermittent", *(round(x, 6) for x in scores))
        assert scores[0] > scores[1]


def cooling():
    # 2016A-54164 p.11. Approximate initial excess from lower plot, degrees C.
    print("Excess remaining at minute 60")
    for per_minute in (.00448, .00448 / 60):
        print(per_minute, round(16 * exp(-60 * per_minute), 3))


def service():
    # 2016F-46634 p.1. These bounds assume one counted transfer per arrival.
    arrivals = sum([311000, 221000, 45000, 32000, 18000, 10000])
    print("Annual arrivals, upper bound on transfers, gap at equality",
          arrivals, 12 * 50187, arrivals - 12 * 50187)


def toll():
    # 2017B-70545 p.13 Table 1. Report the loss, so smaller is better.
    # Use unrounded standard errors reconstructed from printed SDs.
    gap = 477.830 - 477.422
    se = sqrt((4.054**2 + 5.843**2) / 1000)
    low, high = gap - 1.96 * se, gap + 1.96 * se
    p = 2 * NormalDist().cdf(-abs(gap / se))
    print("Mean loss, SE, two-sided p, approximate 95% CI",
          *(round(x, 4) for x in (gap, se, p, low, high)))
    for margin in (.5, 1.0):
        print("Upper CI bound within", margin, high < margin)
    print("Waiting area gains over original and controlled",
          round(479.081 - 477.830, 3), round(479.081 - 477.422, 3))
    assert low < 0 < .5 < high < 1


if __name__ == "__main__":
    cooling()
    matrix()
    service()
    toll()
