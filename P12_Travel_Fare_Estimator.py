"""P12: Calculate travel fare using distance, rate, and fixed surcharge."""
distance = float(input("Distance (km): "))
rate = float(input("Base rate per km: "))
surcharge = float(input("Fixed surcharge: "))
if min(distance, rate, surcharge) < 0:
    raise ValueError("Inputs cannot be negative.")
print(f"Total fare: {distance * rate + surcharge:.2f}")
