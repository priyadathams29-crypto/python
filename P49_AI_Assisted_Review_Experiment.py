"""P49: Compare a solution with review feedback and verify it using tests.
This is a worksheet-style program; it does not connect to an AI service.
"""
def calculate_total(values):
    if any(not isinstance(value,(int,float)) for value in values):
        raise TypeError("All entries must be numeric.")
    return sum(values)
tests=[("normal",[10,20,5],35),("empty list",[],0),("refund",[10,-3],7)]
print("AI-assisted review experiment")
print("Review suggestion to verify: validate input types before summing.")
for label,values,expected in tests:
    actual=calculate_total(values)
    print(f"{label}: expected={expected}, actual={actual}, pass={actual==expected}")
print("Reflection: independently run tests before accepting any suggested change.")
