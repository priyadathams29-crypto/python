"""P18: Calculate and display numerical BMI only."""
mass = float(input("Mass (kg): "))
height = float(input("Height (metres): "))
if mass <= 0 or height <= 0:
    raise ValueError("Mass and height must be positive.")
bmi = mass / (height * height)
print(f"BMI: {bmi:.2f}")
