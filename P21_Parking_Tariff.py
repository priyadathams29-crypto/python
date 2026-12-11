"""P21: Calculate parking fee with sample hourly slabs."""
hours = float(input("Parking duration in hours: "))
if hours < 0: raise ValueError("Duration cannot be negative.")
# Assumed tariff: first hour 20; each additional started hour 10.
if hours == 0:
    fee = 0
else:
    import math
    charged_hours = math.ceil(hours)
    fee = 20 + max(0, charged_hours - 1) * 10
print(f"Parking fee: {fee:.2f}")
