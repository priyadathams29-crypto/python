"""P29: Simulate monthly savings with a repeated deposit."""
deposit = float(input("Monthly deposit: "))
months = int(input("Number of months: "))
balance = float(input("Opening balance (default 0): ") or 0)
if min(deposit, balance) < 0 or months < 0:
    raise ValueError("Amounts and months cannot be negative.")
for month in range(1, months + 1):
    balance += deposit
    print(f"Month {month}: {balance:.2f}")
print(f"Final balance: {balance:.2f}")
