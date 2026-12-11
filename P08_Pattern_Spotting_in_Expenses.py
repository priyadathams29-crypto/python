"""P08: Find repeated expense values and simple trends."""
expenses = [float(x) for x in input("Enter expenses separated by spaces: ").split()]
if not expenses or any(x < 0 for x in expenses):
    raise ValueError("Enter at least one non-negative expense.")
from collections import Counter
counts = Counter(expenses)
repeated = {value: count for value, count in counts.items() if count > 1}
print("Repeated values:", repeated if repeated else "None")
if len(expenses) > 1:
    changes = [b - a for a, b in zip(expenses, expenses[1:])]
    trend = "increasing" if all(x >= 0 for x in changes) else "decreasing" if all(x <= 0 for x in changes) else "mixed"
    print("Sequence trend:", trend)
print(f"Average expense: {sum(expenses) / len(expenses):.2f}")
