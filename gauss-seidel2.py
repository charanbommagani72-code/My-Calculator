import math
def Seidal(x, y, z):
    x1 = (20 -3*y -2*z) / 8
    y1 = (33 - 4 * x1 - z) / 11
    z1 = (35 - 6 * x1 - 3 * y1) / 12

    return x1, y1, z1

x = 0
y = 0
z = 0
tol = 0.0001
i = 0

print("iteration ", "\t x ", "\t y", "\t z")
while True:
    x1, y1, z1 = Seidal(x, y, z)

    if (abs(x1 - x) < tol and abs(y1 - y) < tol and abs(z1 - z) < tol):
        break

    x, y, z = x1, y1, z1
    i = i + 1
    print(i, "\t\t", round(x1, 4), "\t\t", round(y1, 4), "\t\t", round(z1, 4))

print("Approx. solution of given system of ")
print("          equations are = ")
print("x:", round(x, 4))
print("y:", round(y, 4))
print("z:", round(z, 4))