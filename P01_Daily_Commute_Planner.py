"""P01: Estimate commute time and cost."""
def number(prompt, minimum=0):
    while True:
        try:
            value = float(input(prompt))
            if value < minimum: raise ValueError
            return value
        except ValueError:
            print(f"Enter a number >= {minimum}.")

distance = number("Distance (km): ")
speed = number("Average speed (km/h): ", 0.001)
rate = number("Cost per km: ")
stops = number("Extra stop/wait time (minutes): ")
hours = distance / speed + stops / 60
print(f"Estimated travel time: {hours * 60:.1f} minutes")
print(f"Estimated travel cost: {distance * rate:.2f}")
