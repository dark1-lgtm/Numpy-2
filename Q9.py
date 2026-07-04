import numpy as np

matrix = np.random.randn(6,6)

print(matrix)

print("Shape:", matrix.shape)
print("Size:", matrix.size)
print("Data Type:", matrix.dtype)

print("Maximum Index:", matrix.argmax())
print("Minimum Index:", matrix.argmin())

# Top-left 3x3 matrix
print(matrix[:3,:3])

# Replace negative values with absolute values
matrix = np.abs(matrix)

print("Modified Matrix:")
print(matrix)

print("Mean:", matrix.mean())