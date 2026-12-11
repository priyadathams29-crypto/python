"""P38: Validate dimensions and multiply matrices using three nested loops."""
def read_matrix(label):
    rows,cols=map(int,input(f"{label} rows columns: ").split())
    if rows<=0 or cols<=0: raise ValueError("Dimensions must be positive.")
    result=[]
    for i in range(rows):
        row=[float(v) for v in input(f"{label} row {i+1}: ").split()]
        if len(row)!=cols: raise ValueError("Incorrect row length.")
        result.append(row)
    return result
a,b=read_matrix("A"),read_matrix("B")
if len(a[0])!=len(b): raise ValueError("A columns must equal B rows.")
product=[[0 for _ in range(len(b[0]))] for _ in range(len(a))]
for i in range(len(a)):
    for j in range(len(b[0])):
        for k in range(len(b)): product[i][j]+=a[i][k]*b[k][j]
print("Product:")
for row in product: print(row)
