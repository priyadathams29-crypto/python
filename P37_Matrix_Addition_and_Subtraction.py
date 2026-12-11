"""P37: Validate equal dimensions and perform matrix addition/subtraction."""
def read_matrix(label):
    r,c=map(int,input(f"{label} rows and columns: ").split())
    if r<=0 or c<=0: raise ValueError("Dimensions must be positive.")
    data=[]
    for i in range(r):
        row=[float(x) for x in input(f"{label} row {i+1}: ").split()]
        if len(row)!=c: raise ValueError("Incorrect number of row values.")
        data.append(row)
    return data
a,b=read_matrix("A"),read_matrix("B")
if len(a)!=len(b) or len(a[0])!=len(b[0]): raise ValueError("Matrices must have equal dimensions.")
for label,sign in (("Addition",1),("Subtraction",-1)):
    print(label)
    for i in range(len(a)): print([a[i][j]+sign*b[i][j] for j in range(len(a[0]))])
