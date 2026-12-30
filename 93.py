import numpy as np
def f(x):
    return x**3+x-3
def df(x):
    return 3*x**2+1
    
x =float(input("enter initial guess"))
tol = float(input("enter tolarance"))

while True:
    x_new = x-(f(x)/df(x))
    if(abs(x_new-x)<tol):
        break
    x=x_new
print("root:",round(x_new,3))