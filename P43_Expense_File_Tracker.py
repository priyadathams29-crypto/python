"""P43: Write expenses to CSV and calculate totals by category."""
import csv
from collections import defaultdict
from pathlib import Path
path=Path(input("CSV filename (default expenses.csv): ").strip() or "expenses.csv")
try:
    count=int(input("Number of expenses to add: "))
    if count<0: raise ValueError("Count cannot be negative.")
    rows=[]
    for i in range(count):
        category=input(f"Expense {i+1} category: ").strip(); amount=float(input("Amount: "))
        if not category or amount<0: raise ValueError("Category required and amount must be non-negative.")
        rows.append((category,amount))
    exists=path.exists()
    with path.open("a",newline="",encoding="utf-8") as file:
        writer=csv.writer(file)
        if not exists: writer.writerow(["category","amount"])
        writer.writerows(rows)
    totals=defaultdict(float)
    with path.open(newline="",encoding="utf-8") as file:
        for row in csv.DictReader(file): totals[row["category"]]+=float(row["amount"])
    for category,total in sorted(totals.items()): print(category,f"{total:.2f}")
except (OSError,ValueError,KeyError) as error: print("Could not process expenses:",error)
