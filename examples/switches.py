"""Break-even comparisons in three 2019 E papers. All amounts are printed dollars."""
from fractions import Fraction as F


def crossing(start, slope):
    """Solve start + slope*x = 0. Inputs here are cents or score thousandths."""
    return F(-start, slope)


def main():
    private = 291429 + 2571429 + 714286 + 257143
    environmental = 4121472 + 69900
    benefits = 7757645
    from_rows = 7651260 + 106185
    assert private + environmental == 8025659 and benefits - from_rows == 200
    tie = crossing(private - benefits, environmental)
    print("1916129, pp.16–17")
    print(f"Ratios {private/benefits:.4f}, {(private+environmental)/benefits:.4f}")
    print(f"Environmental allowance ${(benefits-private)/100:,.2f}")
    print(f"Break-even multiplier {float(tie):.6f}, cut {float(1-tie):.3%}")
    print(f"Required reduction ${(private+environmental-benefits)/100:,.2f}")
    print(f"Reduction using benefit rows {float(1-crossing(private-from_rows, environmental)):.3%}")
    for period in (5, 60):
        print(f"{period} annual payments discounted at 3%: {(1-1.03**(-period))/.03:.3f}")
    print(f"Maintenance factor {5222857.13/1142857.14:.3f}")
    print(f"Service income factor {2253581612.85/81428571.43:.3f}")
    print("1924813, p.19")
    tax = crossing(200000 - 220000, 50000 - 20000)
    print(f"Charge share at tie {tax}")
    assert 2000 + tax*500 == 2200 + tax*200
    print("1902917, p.18")
    for initial, slope in ((4705, 295), (4142, 858)):
        assert initial + slope == 5000
        print(f"Weight needed to reach 9 is {float(crossing(initial-9000, slope)):.3f}")


if __name__ == "__main__":
    main()
