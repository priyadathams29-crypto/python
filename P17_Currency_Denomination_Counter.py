"""P17: Greedy denomination counter; assumes unlimited notes and canonical denominations."""
amount = int(input("Amount (whole currency units): "))
raw = input("Denominations, largest first (default 500 200 100 50 20 10 5 2 1): ").strip()
denoms = [int(x) for x in raw.split()] if raw else [500, 200, 100, 50, 20, 10, 5, 2, 1]
if amount < 0 or not denoms or any(d <= 0 for d in denoms):
    raise ValueError("Amount must be non-negative and denominations positive.")
if len(set(denoms)) != len(denoms):
    raise ValueError("Denominations must be unique.")
remaining = amount
for d in sorted(denoms, reverse=True):
    count, remaining = divmod(remaining, d)
    if count: print(f"{d}: {count}")
if remaining:
    print(f"Cannot make exact amount; remainder: {remaining}")
print("Note: Greedy gives a minimum only for suitable denomination systems.")
