"""P26: Check whether a non-negative integer is an Armstrong number."""
n = int(input("Enter a non-negative integer: "))
if n < 0: raise ValueError("Number cannot be negative.")
digits = [int(ch) for ch in str(n)]
power = len(digits)
total = sum(d ** power for d in digits)
print(f"Sum of powered digits: {total}")
print("Armstrong number" if total == n else "Not an Armstrong number")
