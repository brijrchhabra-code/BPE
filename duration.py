import assumptions as assump
import valuation as value

def getDuration(face, coupon, marketRate, term):
    price = value.getValue(face, coupon, marketRate, term)
    duration = 0
    numerator = 0
    for i in range(1, term):
        numerator += (face*coupon)/((1 + marketRate)**i)*i
        print(numerator)
    numerator += (face * (1 + coupon))/((1+marketRate)**term)*term
    duration = numerator / price
    return duration
print(getDuration(assump.faceValue, assump.coupon, assump.marketRate, assump.term))