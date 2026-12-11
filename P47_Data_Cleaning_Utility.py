"""P47: Strip blank lines, normalize whitespace, and save cleaned text."""
from pathlib import Path
source=Path(input("Input text filename: "))
destination=Path(input("Output filename (default cleaned.txt): ").strip() or "cleaned.txt")
try:
    lines=source.read_text(encoding="utf-8").splitlines()
    cleaned=[" ".join(line.split()) for line in lines]
    cleaned=[line for line in cleaned if line]
    destination.write_text("\n".join(cleaned)+("\n" if cleaned else ""),encoding="utf-8")
    print(f"Cleaned {len(lines)} lines; retained {len(cleaned)} non-empty lines.")
except OSError as error: print("File error:",error)
