"""P07: Convert temperature, distance, and weight."""
print("1. Celsius to Fahrenheit  2. Fahrenheit to Celsius")
print("3. Kilometres to miles    4. Miles to kilometres")
print("5. Kilograms to pounds    6. Pounds to kilograms")
choice = input("Choose conversion (1-6): ").strip()
value = float(input("Enter value: "))
conversions = {
    "1": ("Fahrenheit", lambda x: x * 9 / 5 + 32),
    "2": ("Celsius", lambda x: (x - 32) * 5 / 9),
    "3": ("Miles", lambda x: x * 0.621371),
    "4": ("Kilometres", lambda x: x / 0.621371),
    "5": ("Pounds", lambda x: x * 2.20462),
    "6": ("Kilograms", lambda x: x / 2.20462),
}
if choice not in conversions: raise ValueError("Choose a number from 1 to 6.")
unit, convert = conversions[choice]
print(f"Converted value: {convert(value):.2f} {unit}")
