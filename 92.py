import math
N0 = float(input("enter initial amount"))
N1 = float(input("enter the amount after time know"))
T1 = float(input("enter the known time"))
T2 = float(input("enter the required time"))
if N1>N0:
    print("GROWTH")
    k = math.log(N1/N0)/T1
    N2 = N0*math.exp(k*T2)
else :
     print("DECAY")
     k = math.log(N0/N1)/T1
     N2 = N0*math.exp(-k*T2)
print("the constanat is :",k)
print("after time ",T2,"amount is",N2)
print("the approximate amount is :",round(N2))