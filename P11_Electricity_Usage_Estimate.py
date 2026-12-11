"""P11: Compute electricity units from meter readings and a flat tariff."""
previous = float(input("Previous meter reading: "))
current = float(input("Current meter reading: "))
tariff = float(input("Flat tariff per unit: "))
if previous < 0 or current < previous or tariff < 0:
    raise ValueError("Readings/tariff must be non-negative and current >= previous.")
units = current - previous
print(f"Units consumed: {units:.2f}")
print(f"Estimated bill: {units * tariff:.2f}")
