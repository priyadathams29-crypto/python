"""P44: Read marks from CSV and write a student summary report.
Input CSV requires columns: name,marks.
"""
import csv
from pathlib import Path
source=Path(input("Input CSV filename: "))
destination=Path(input("Output report (default marks_report.txt): ").strip() or "marks_report.txt")
try:
    records=[]
    with source.open(newline="",encoding="utf-8") as file:
        for row in csv.DictReader(file):
            name=row["name"].strip(); mark=float(row["marks"])
            if not name or not 0<=mark<=100: raise ValueError("Invalid student name or marks.")
            records.append((name,mark))
    if not records: raise ValueError("No student records found.")
    average=sum(mark for _,mark in records)/len(records); highest=max(records,key=lambda item:item[1])
    report=[f"Students: {len(records)}",f"Average: {average:.2f}",f"Highest: {highest[0]} ({highest[1]:.2f})"]
    report += [f"{name}: {mark:.2f}" for name,mark in records]
    destination.write_text("\n".join(report)+"\n",encoding="utf-8")
    print("\n".join(report))
except (OSError,ValueError,KeyError) as error: print("Report error:",error)
