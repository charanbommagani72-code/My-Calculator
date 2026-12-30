import math

# Read input values
N0 = float(input("Enter initial amount N0: "))
N1 = float(input("Enter amount after known time: "))
t1 = float(input("Enter known time t1: "))
t2 = float(input("Enter required time t2: "))

# Check whether it is growth or decay
if N1 > N0:
    print("\nThe process is GROWTH.")

    # Calculate growth constant
    k = math.log(N1 / N0) / t1

    # Calculate amount at required time
    N2 = N0 * math.exp(k * t2)

else:
    print("\nThe process is DECAY.")

    # Calculate decay constant
    k = math.log(N0 / N1) / t1

    # Calculate amount at required time
    N2 = N0 * math.exp(-k * t2)

# Display results
print("Constant k =", k)
print("Amount after", t2, "units of time =", N2)
print("Approximate amount =", round(N2)) 