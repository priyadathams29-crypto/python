"""P04: Categorize income and expenses and calculate the balance."""
def amount(prompt):
    value = float(input(prompt))
    if value < 0: raise ValueError("Amount cannot be negative.")
    return value

income = amount("Monthly income: ")
categories = ["Food", "Travel", "Rent", "Utilities", "Other"]
expenses = {}
for category in categories:
    expenses[category] = amount(f"{category} expense: ")
total = sum(expenses.values())
print("\nEXPENSE SUMMARY")
for category, value in expenses.items():
    print(f"{category}: {value:.2f}")
print(f"Total expenses: {total:.2f}")
print(f"Remaining balance: {income - total:.2f}")
