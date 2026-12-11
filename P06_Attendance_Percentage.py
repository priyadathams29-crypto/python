"""P06: Calculate attendance and check a configurable eligibility threshold."""
attended = int(input("Classes attended: "))
total = int(input("Total classes held: "))
threshold = float(input("Required attendance percentage (default 75): ") or 75)
if total <= 0 or attended < 0 or attended > total:
    raise ValueError("Require total > 0 and 0 <= attended <= total.")
if not 0 <= threshold <= 100:
    raise ValueError("Threshold must be between 0 and 100.")
percentage = attended / total * 100
print(f"Attendance: {percentage:.2f}%")
print("Eligible" if percentage >= threshold else "Not eligible")
