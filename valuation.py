import assumptions as assump


def getValue(face, coupon, marketRate, term):
    """Return the present value of an annual-coupon bond."""
    total = 0
    for year in range(1, term):
        total += face * coupon / (1 + marketRate) ** year
    total += face * (1 + coupon) / (1 + marketRate) ** term
    return total


if __name__ == "__main__":
    print(getValue(assump.faceValue, assump.coupon, assump.marketRate, assump.term))
