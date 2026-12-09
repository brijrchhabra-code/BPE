"""Solve the annual yield to maturity of a fixed-coupon bond."""

import math

import assumptions as assump
import valuation as value


def getRate(face, coupon, price, term):
    """Return the yield whose present value matches ``price``.

    Rates below zero and above 100% are supported. Inputs must describe a
    positive-price bond with a positive face value and nonnegative coupon.
    """
    if (
        not math.isfinite(face)
        or face <= 0
        or not math.isfinite(coupon)
        or coupon < 0
        or not math.isfinite(price)
        or price <= 0
        or isinstance(term, bool)
        or not isinstance(term, int)
        or term < 1
    ):
        raise ValueError("face and price must be positive, coupon nonnegative, and term a positive integer")

    # Bond price falls as yield rises. Expand the appropriate side until the
    # requested price is bracketed, including negative yields when necessary.
    lower = 0.0
    upper = 1.0
    if value.getValue(face, coupon, lower, term) < price:
        while value.getValue(face, coupon, lower, term) < price:
            lower = (lower - 1.0) / 2.0
            if lower == -1.0:
                raise ValueError("price requires a yield too close to -100% to represent")
    else:
        while value.getValue(face, coupon, upper, term) > price:
            upper *= 2.0
            if not math.isfinite(upper):
                raise ValueError("price requires a yield too large to represent")

    for _ in range(200):
        mid = (lower + upper) / 2.0
        if mid == lower or mid == upper:
            return mid
        bond_value = value.getValue(face, coupon, mid, term)
        if math.isclose(bond_value, price, rel_tol=1e-12, abs_tol=1e-12):
            return mid
        if bond_value > price:
            lower = mid
        else:
            upper = mid

    raise RuntimeError("yield calculation did not converge")


if __name__ == "__main__":
    print(getRate(assump.faceValue, assump.coupon, assump.bondPrice, assump.term))
