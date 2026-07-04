import numpy as np

# Generate marks for 10 students and 5 subjects
marks = np.random.randint(30,101,(10,5))

print("Student Marks:")
print(marks)

# Calculate total marks
total = marks.sum(axis=1)

# Calculate average marks
average = marks.mean(axis=1)

print("Total Marks:")
print(total)

print("Average Marks:")
print(average)

# Find highest and lowest scorer
highest = total.argmax()
lowest = total.argmin()

print("Highest Scorer Index:", highest)
print("Lowest Scorer Index:", lowest)

# Overall statistics
print("Class Mean:", marks.mean())
print("Class Standard Deviation:", marks.std())

# Sort students based on total marks
sorted_index = np.argsort(total)[::-1]

print("Top 3 Students Marks:")
print(marks[sorted_index[:3]])
