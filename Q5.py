import numpy as np

arr = np.array([
    [10,20,30,40],
    [50,60,70,80],
    [90,100,110,120]
])

# First row
print(arr[0])

# Last column
print(arr[:, -1])

# Center 2x2 submatrix
print(arr[1:3,1:3])

# Even numbers using boolean indexing
print(arr[arr % 2 == 0])