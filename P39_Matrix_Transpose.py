"""P39: Transpose a rectangular matrix using nested lists."""
rows,cols=map(int,input("Rows and columns: ").split())
if rows<=0 or cols<=0: raise ValueError("Dimensions must be positive.")
matrix=[]
for i in range(rows):
    row=[float(x) for x in input(f"Row {i+1}: ").split()]
    if len(row)!=cols: raise ValueError("Incorrect row length.")
    matrix.append(row)
transposed=[[matrix[i][j] for i in range(rows)] for j in range(cols)]
print("Transpose:")
for row in transposed: print(row)
