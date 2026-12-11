"""P19: Classify marks using editable example thresholds."""
marks = float(input("Marks (0-100): "))
if not 0 <= marks <= 100:
    raise ValueError("Marks must be between 0 and 100.")
# Assumed thresholds; replace with the thresholds supplied by faculty.
grade = "A" if marks >= 90 else "B" if marks >= 80 else "C" if marks >= 70 else "D" if marks >= 60 else "F"
print(f"Grade: {grade}")
