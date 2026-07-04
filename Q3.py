import numpy as np

# Create a 4x5 matrix
matrix = np.random.randint(20, 81, (4, 5))

print(matrix)

print("Minimum:", matrix.min())
print("Maximum:", matrix.max())
print("Sum:", matrix.sum())
print("Mean:", matrix.mean())
print("Standard Deviation:", matrix.std())

# Sum of rows
print("Row Sum:", matrix.sum(axis=1))

# Sum of columns
print("Column Sum:", matrix.sum(axis=0))