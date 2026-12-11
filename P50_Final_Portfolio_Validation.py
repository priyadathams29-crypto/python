"""P50: Run regression tests and generate a portfolio index."""
from pathlib import Path
import json
def is_prime(n):
    if n<2: return False
    for divisor in range(2,int(n**0.5)+1):
        if n%divisor==0: return False
    return True
def digit_sum(n): return sum(int(ch) for ch in str(abs(n)))
tests=[("prime 2",is_prime(2),True),("prime 9",is_prime(9),False),
       ("digit sum 123",digit_sum(123),6),("digit sum 0",digit_sum(0),0)]
results=[]
for name,actual,expected in tests:
    passed=actual==expected; results.append({"test":name,"passed":passed})
    print(f"{name}: {'PASS' if passed else 'FAIL'} (actual={actual}, expected={expected})")
files=sorted(p.name for p in Path(".").glob("P*.py"))
index={"title":"Python Experiential Learning Portfolio","program_files":files,
       "regression_tests":results,
       "reflection":"Selected programs were checked with normal and boundary test cases."}
Path("portfolio_index.json").write_text(json.dumps(index,indent=2),encoding="utf-8")
print(f"Portfolio index generated with {len(files)} Python files.")
