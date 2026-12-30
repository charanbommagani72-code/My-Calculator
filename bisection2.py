import numpy as np
import math
# define function
def f(x):
    return x**3 -4*x - 9
# enter input
a = float(input("Enter lower limit: "))
b = float(input("Enter upper limit: "))
tol = float(input("Enter tolerance: "))
# check if root exists
if f(a) * f(b) > 0:
    print("Bisection method cannot be applied.")
else:
    while abs(b - a) > tol:
        c = (a + b) / 2

        if f(c) == 0:
            break
        elif f(a) * f(c) < 0:
            b = c
        else:
            a = c
        print("Current root:", round(c, 3))
    print("Final root:", round(c, 3))