import numpy as np

# Create a 5x6 array with random integers from 10 to 100
arr = np.random.randint(10, 101, (5, 6))

print("Array:\n", arr)

# Print array properties
print("Shape:", arr.shape)
print("Size:", arr.size)
print("Data Type:", arr.dtype)