import assumptions as assump

def getValue(face, coupon, marketRate, term): #gets bond price based on change in market prices
    total = 0
    for i in range(1, term):
        total += (face*coupon)/((1 + marketRate)**i)
        print(total)
    total += (face * (1 + coupon))/((1+marketRate)**term)
    return total
print(getValue(assump.faceValue, assump.coupon, assump.marketRate, assump.term))

