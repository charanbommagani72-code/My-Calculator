import math as ma
theta_0 = 20
theta_1 = 70
theta_2 = 50
t1 = 20
A = (theta_2-theta_0)/(theta_1-theta_0)
k = -1/t1*(ma.log(A))
print("cooling parameters :",round(k,3))
t = float(input("enteer time : "))
theta = theta_0 + (theta_1-theta_0)*ma.exp(-k*t)
print("the temparatur after ",t,"min is",theta)
theta_3 = float(input("enter the temparature : "))
b = (theta_3-theta_0)/(theta_1-theta_0)
t = -1/k*(ma.log(b))
print(" time is :",round(t,3))

