"""P36: Read an m x n matrix as nested lists and print aligned rows."""
rows=int(input("Rows: ")); cols=int(input("Columns: "))
if rows<=0 or cols<=0: raise ValueError("Dimensions must be positive.")
matrix=[]
for i in range(rows):
    row=[float(x) for x in input(f"Row {i+1}, enter {cols} values: ").split()]
    if len(row)!=cols: raise ValueError(f"Enter exactly {cols} values.")
    matrix.append(row)
width=max(len(f"{x:g}") for row in matrix for x in row)
for row in matrix: print(" ".join(f"{x:>{width}.2f}" for x in row))
