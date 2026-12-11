"""P24: Test a positive integer for prime or composite status."""
n = int(input("Enter a positive integer: "))
if n <= 0: raise ValueError("Enter a positive integer.")
if n == 1:
    print("1 is neither prime nor composite.")
else:
    prime = True
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            prime = False
            break
    print("Prime" if prime else "Composite")
