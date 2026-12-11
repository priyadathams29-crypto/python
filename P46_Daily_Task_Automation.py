"""P46: Read tasks and report overdue/pending tasks for a supplied date.
CSV columns: task,due_date,status ; date format: YYYY-MM-DD.
"""
import csv
from datetime import date
from pathlib import Path
path=Path(input("Task CSV filename: "))
today=date.fromisoformat(input("Today's date (YYYY-MM-DD): "))
try:
    with path.open(newline="",encoding="utf-8") as f: tasks=list(csv.DictReader(f))
    overdue=[]; pending=[]
    for task in tasks:
        due=date.fromisoformat(task["due_date"]); status=task["status"].strip().lower()
        if status!="done":
            pending.append(task["task"])
            if due<today: overdue.append(task["task"])
    print("Overdue:",overdue or "None")
    print("Pending:",pending or "None")
except (OSError,ValueError,KeyError) as error: print("Task summary error:",error)
