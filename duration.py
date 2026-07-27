import assumptions as assump
import valuation as value

def getMacDuration(face, coupon, marketRate, term): #Weighted Avg. when you receive money from bond
    price = value.getValue(face, coupon, marketRate, term) 
    duration = 0 
    numerator = 0
    for i in range(1, term):
        numerator += (face*coupon)/((1 + marketRate)**i)*i
        print(numerator)
    numerator += (face * (1 + coupon))/((1+marketRate)**term)*term #you do Sum(value* time)/ Sum(value): weighted avg. formula
    duration = numerator / price
    return duration
print(getMacDuration(assump.faceValue, assump.coupon, assump.marketRate, assump.term))

def getModDuration(macDur, marketRate): #how sensitive bond price is to a change in market rate, think longer duration is more time to recieve money, which means opp. cost of how it could of compounded is higher, thus longer duration means more suseptive to market rate change
    return macDur/(1 + marketRate) # Approximate percentage price sensitivity to a change in market yield