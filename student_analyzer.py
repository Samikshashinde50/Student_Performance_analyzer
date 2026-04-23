import numpy as np
import matplotlib.pyplot as plt

students = []

n = int(input("Enter number of students: "))

# Input student data
for i in range(n):
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))
    
    students.append({"name": name, "marks": marks})

# Extract marks
marks_list = [s["marks"] for s in students]

# Calculations
average = np.mean(marks_list)
highest = max(marks_list)
lowest = min(marks_list)

# Find topper
topper = max(students, key=lambda x: x["marks"])

# Grade function
def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"

# Display results
print("\n--- Student Report ---")
for s in students:
    grade = get_grade(s["marks"])
    print(f"{s['name']} - Marks: {s['marks']} - Grade: {grade}")

print("\nAverage Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Topper:", topper["name"])

# 📊 Visualization
names = [s["name"] for s in students]
marks = [s["marks"] for s in students]

plt.bar(names, marks)
plt.title("Student Performance")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()