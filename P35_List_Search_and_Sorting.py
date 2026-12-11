"""P35: Implement linear search and selection sort; compare with built-ins."""
values=[int(x) for x in input("Enter integers separated by spaces: ").split()]
if not values: raise ValueError("Enter at least one integer.")
target=int(input("Search value: "))
position=-1
for i,value in enumerate(values):
    if value==target: position=i; break
print("Found at index:" if position>=0 else "Not found",position if position>=0 else "")
selection=values.copy()
for i in range(len(selection)):
    smallest=i
    for j in range(i+1,len(selection)):
        if selection[j]<selection[smallest]: smallest=j
    selection[i],selection[smallest]=selection[smallest],selection[i]
print("Selection sort:",selection)
print("Built-in sorted():",sorted(values))
