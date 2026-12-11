"""P27: Generate a multiplication table up to a selected limit."""
number = int(input("Number: "))
limit = int(input("Table limit: "))
if limit < 1: raise ValueError("Limit must be at least 1.")
for i in range(1, limit + 1):
    print(f"{number} x {i} = {number * i}")
