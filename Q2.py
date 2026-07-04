import numpy as np

# Generate 20 random integers
arr = np.random.randint(1, 51, 20)

print("Array:", arr)

# Display statistics
print("Minimum:", arr.min())
print("Minimum Index:", arr.argmin())

print("Maximum:", arr.max())
print("Maximum Index:", arr.argmax())

print("Sum:", arr.sum())
print("Mean:", arr.mean())
print("Standard Deviation:", arr.std())