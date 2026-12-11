"""P48: Menu-driven expense tracker using functions and JSON file storage."""
import json
from pathlib import Path
FILE=Path("mini_expenses.json")
def load():
    try: return json.loads(FILE.read_text(encoding="utf-8"))
    except FileNotFoundError: return []
    except json.JSONDecodeError: raise ValueError("Expense file contains invalid JSON.")
def save(items): FILE.write_text(json.dumps(items,indent=2),encoding="utf-8")
def add(items):
    category=input("Category: ").strip(); amount=float(input("Amount: ")); note=input("Note: ").strip()
    if not category or amount<0: raise ValueError("Category required; amount must be non-negative.")
    items.append({"category":category,"amount":amount,"note":note})
def report(items):
    totals={}
    for item in items: totals[item["category"]]=totals.get(item["category"],0)+item["amount"]
    for category,total in sorted(totals.items()): print(category,f"{total:.2f}")
def main():
    items=load()
    while True:
        print("\n1.Add expense 2.List expenses 3.Category totals 4.Exit")
        choice=input("Choice: ").strip()
        if choice=="1": add(items); save(items); print("Saved.")
        elif choice=="2":
            for item in items: print(item)
        elif choice=="3": report(items)
        elif choice=="4": break
        else: print("Invalid choice.")
if __name__=="__main__":
    try: main()
    except (OSError,ValueError,TypeError) as error: print("Application error:",error)
