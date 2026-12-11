"""P13: Compare simple and annual compound interest."""
p = float(input("Principal: "))
r = float(input("Annual rate (%): "))
t = float(input("Time (years): "))
if p < 0 or r < 0 or t < 0:
    raise ValueError("Inputs cannot be negative.")
simple = p * r * t / 100
compound_amount = p * (1 + r / 100) ** t
compound = compound_amount - p
print(f"Simple interest: {simple:.2f}; amount: {p + simple:.2f}")
print(f"Compound interest (annual): {compound:.2f}; amount: {compound_amount:.2f}")
