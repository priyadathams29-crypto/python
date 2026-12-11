"""P02: Calculate free study time from daily commitments."""
def read_minutes(label):
    while True:
        try:
            n = int(input(label))
            if 0 <= n <= 1440: return n
        except ValueError: pass
        print("Enter whole minutes from 0 to 1440.")

wake = read_minutes("Minutes available while awake today: ")
commitments = read_minutes("Minutes spent on classes/work: ")
travel = read_minutes("Minutes spent travelling: ")
meals = read_minutes("Minutes spent on meals/personal tasks: ")
sleep = read_minutes("Minutes reserved for sleep: ")
used = commitments + travel + meals + sleep
if used > 1440:
    print("Invalid schedule: total commitments exceed 24 hours.")
else:
    free = min(wake, 1440 - used)
    sessions = int(input("Preferred study session length (minutes): "))
    if sessions <= 0: raise ValueError("Session length must be positive.")
    print(f"Available study time: {free} minutes")
    print(f"Complete study slots: {free // sessions}")
    print(f"Remaining minutes: {free % sessions}")
