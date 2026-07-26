import assumptions as assump
import valuation as value

#assume bond price is given

def getRate(face, coupon, price, term):
    upper = 1
    lower = 0
    tolerance = .0001
    while True:
        mid = (upper + lower) / 2
        bondValue = value.getValue(face, coupon, mid, term)

        if abs(price - bondValue) <= tolerance:
            return mid

        elif bondValue > price:
            lower = mid

        else:
            upper = mid
        



print(getRate(assump.faceValue, assump.coupon, assump.bondPrice, assump.term))

