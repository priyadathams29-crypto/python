"""P40: Generate an identity matrix and test input square matrix properties."""
n=int(input("Order of identity matrix: "))
if n<=0: raise ValueError("Order must be positive.")
identity=[[1 if i==j else 0 for j in range(n)] for i in range(n)]
print("Generated identity matrix:")
for row in identity: print(row)
size=int(input("Order of square matrix to test: "))
if size<=0: raise ValueError("Order must be positive.")
matrix=[]
for i in range(size):
    row=[int(x) for x in input(f"Row {i+1}: ").split()]
    if len(row)!=size: raise ValueError("Each row must contain exactly n values.")
    matrix.append(row)
diagonal=all(matrix[i][j]==0 for i in range(size) for j in range(size) if i!=j)
identity_test=diagonal and all(matrix[i][i]==1 for i in range(size))
print("Diagonal matrix" if diagonal else "Not diagonal")
print("Identity matrix" if identity_test else "Not identity")
