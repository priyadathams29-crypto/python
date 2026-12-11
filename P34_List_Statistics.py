"""P34: Read n marks and compute min, max, sum, and mean without NumPy."""
n=int(input("How many marks? "))
if n<=0: raise ValueError("Enter at least one mark.")
marks=[]
for i in range(n):
    value=float(input(f"Mark {i+1}: "))
    if not 0<=value<=100: raise ValueError("Marks must be between 0 and 100.")
    marks.append(value)
print("Minimum:",min(marks))
print("Maximum:",max(marks))
print("Sum:",sum(marks))
print("Mean:",sum(marks)/len(marks))
