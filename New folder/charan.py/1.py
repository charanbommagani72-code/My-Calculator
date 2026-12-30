import numpy as np
def f(x):
    return x**3-3*x-3
def df(x):
    return 3*x**2-3
x = float(input("enter initial guess"))
tol = float(input("enter tolerance"))
while True:
    x_new = x-f(x)/df(x)
    if abs(x_new-x)<tol:
        x = x_new
        break
    
    print("root :",round(x_new,3))