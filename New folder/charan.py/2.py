import math as ma
n0 =float(input("enter n0"))
n1 =float(input("enter n1"))
t1 =float(input("enter t1"))
t2 =float(input("enter t2"))
if n1>n0:
    print("growth")
    k=ma.log(n1/n0)/t1
    n2= n0*ma.exp(k*t2)
else:
    print("decay")
    k=ma.log(n0/n1)/t1
    n2= n0*ma.exp(k*t2)
print("constant ",k)
print("after time",t2,"amount is",n2)
print("the app is : ",round(n2))