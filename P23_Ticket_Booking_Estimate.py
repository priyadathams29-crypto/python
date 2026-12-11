"""P23: Estimate ticket cost by age category and quantity."""
age = int(input("Passenger age: "))
quantity = int(input("Number of tickets: "))
adult_price = float(input("Adult ticket price: "))
if age < 0 or quantity <= 0 or adult_price < 0:
    raise ValueError("Age/price cannot be negative and quantity must be positive.")
# Assumption: child (<12) pays half; senior (60+) gets 20% off.
if age < 12: unit = adult_price * 0.5
elif age >= 60: unit = adult_price * 0.8
else: unit = adult_price
print(f"Category: {'Child' if age < 12 else 'Senior' if age >= 60 else 'Adult'}")
print(f"Total: {unit * quantity:.2f}")
