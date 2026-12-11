"""P22: Menu-driven arithmetic calculator with safe division."""
while True:
    print("\n1.Add  2.Subtract  3.Multiply  4.Divide  5.Exit")
    choice = input("Choice: ").strip()
    if choice == "5": break
    if choice not in {"1", "2", "3", "4"}:
        print("Invalid choice."); continue
    try:
        a, b = float(input("First number: ")), float(input("Second number: "))
    except ValueError:
        print("Enter valid numbers."); continue
    if choice == "1": result = a + b
    elif choice == "2": result = a - b
    elif choice == "3": result = a * b
    else:
        if b == 0:
            print("Cannot divide by zero."); continue
        result = a / b
    print("Result:", result)
