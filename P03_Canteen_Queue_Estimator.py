"""P03: Estimate waiting time for a simple first-in, first-out queue."""
def nonnegative_int(prompt):
    while True:
        try:
            n = int(input(prompt))
            if n >= 0: return n
        except ValueError: pass
        print("Enter a non-negative whole number.")

people_ahead = nonnegative_int("Number of people ahead: ")
service = float(input("Average service time per person (minutes): "))
servers = nonnegative_int("Number of serving counters: ")
if service < 0 or servers < 1:
    raise ValueError("Service time must be >= 0 and counters must be >= 1.")
wait = (people_ahead // servers) * service
print(f"Estimated wait: {wait:.1f} minutes")
