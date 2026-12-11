"""P05: Calculate daily water use by activity."""
activities = ["Drinking", "Cooking", "Bathing", "Washing clothes", "Cleaning"]
usage = {}
for activity in activities:
    while True:
        try:
            litres = float(input(f"{activity} (litres): "))
            if litres < 0: raise ValueError
            usage[activity] = litres
            break
        except ValueError:
            print("Enter a valid non-negative quantity.")
total = sum(usage.values())
highest = max(usage, key=usage.get)
print(f"Total daily water use: {total:.2f} litres")
print(f"Highest use: {highest} ({usage[highest]:.2f} litres)")
