"""P20: Check scholarship conditions; thresholds are sample assumptions."""
marks = float(input("Marks percentage: "))
income = float(input("Annual family income: "))
attendance = float(input("Attendance percentage: "))
# Assumed rules; change these to the official scholarship criteria.
if not 0 <= marks <= 100 or not 0 <= attendance <= 100 or income < 0:
    raise ValueError("Enter valid percentages and non-negative income.")
eligible = marks >= 80 and income <= 250000 and attendance >= 75
print("Eligible" if eligible else "Not eligible")
print("Assumed criteria: marks >= 80%, income <= 250000, attendance >= 75%.")
