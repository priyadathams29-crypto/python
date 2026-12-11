"""P09: Validate a withdrawal against balance and a simple ATM rule."""
balance = float(input("Account balance: "))
amount = float(input("Withdrawal amount: "))
minimum = float(input("Minimum withdrawal amount: ") or 100)
if balance < 0 or amount < 0 or minimum <= 0:
    raise ValueError("Balance/amount cannot be negative; minimum must be positive.")
if amount == 0:
    print("Enter a positive withdrawal amount.")
elif amount < minimum:
    print(f"Minimum withdrawal is {minimum:.2f}.")
elif amount > balance:
    print("Insufficient balance.")
elif amount % 100 != 0:
    print("Amount must be in multiples of 100 (assumed ATM denomination rule).")
else:
    print("Withdrawal approved.")
    print(f"Remaining balance: {balance - amount:.2f}")
