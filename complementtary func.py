import sympy as sp

x = sp.symbols('x')
y = sp.Function('y')

# Define the differential equation
eq1 = sp.Eq(sp.diff(y(x), x, 2) - 6*sp.diff(y(x), x) + 9*y(x), 0)

# Solve the differential equation
solution = sp.dsolve(eq1, y(x))

# Display the Complementary Function
print("Complementary Function:")
print(solution)
