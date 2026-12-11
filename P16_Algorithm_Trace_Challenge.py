"""P16: Evaluate an arithmetic expression and show a simple trace."""
a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))
print("Expression: (a + b) * c")
step1 = a + b
print(f"Step 1: a + b = {a} + {b} = {step1}")
result = step1 * c
print(f"Step 2: ({step1}) * {c} = {result}")
print(f"Final result: {result}")
