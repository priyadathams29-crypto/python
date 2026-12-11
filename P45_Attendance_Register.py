"""P45: Save and load student attendance records with input validation."""
import csv
from pathlib import Path
FILE=Path("attendance.csv")
def load_records():
    if not FILE.exists(): return {}
    with FILE.open(newline="",encoding="utf-8") as f:
        return {row["student"]:row["status"] for row in csv.DictReader(f)}
def save_records(records):
    with FILE.open("w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f); writer.writerow(["student","status"]); writer.writerows(sorted(records.items()))
records=load_records()
while True:
    print("\n1.Mark/update 2.View 3.Exit"); choice=input("Choice: ").strip()
    if choice=="1":
        student=input("Student name/ID: ").strip(); status=input("Status (Present/Absent): ").strip().title()
        if not student or status not in {"Present","Absent"}: print("Invalid student or status.")
        else:
            records[student]=status
            try: save_records(records); print("Saved.")
            except OSError as error: print("Save error:",error)
    elif choice=="2":
        for student,status in sorted(records.items()): print(student,status)
    elif choice=="3": break
    else: print("Invalid choice.")
