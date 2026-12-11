"""P30: Demonstrate a repaired loop/conditional and record tests.
The supplied faulty program was not included with this task sheet, so this
self-contained example demonstrates a common off-by-one loop correction.
"""
def sum_to_n(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    total = 0
    # Corrected range includes n; range(1, n) would omit the final value.
    for value in range(1, n + 1):
        total += value
    return total

for test in (0, 1, 5):
    print(f"sum_to_n({test}) = {sum_to_n(test)}")
print("Defect: loop upper bound excluded n.")
print("Fix: use range(1, n + 1).")
print("Tests: n=0 -> 0; n=1 -> 1; n=5 -> 15.")
