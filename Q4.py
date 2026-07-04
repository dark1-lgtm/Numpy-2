import numpy as np

# Create array from 1 to 24
arr = np.arange(1, 25)

# Different reshapes
a = arr.reshape(4, 6)
b = arr.reshape(3, 8)
c = arr.reshape(2, 3, 4)

print(a)
print("Shape:", a.shape)

print(b)
print("Shape:", b.shape)

print(c)
print("Shape:", c.shape)