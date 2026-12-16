# 1. Create a tuple
student = ("Ravi", 20, "CSE", 8.5)

print("Student Details:", student)

# 2. Access tuple elements
print("Name:", student[0])
print("Last Element:", student[-1])

# 3. Tuple unpacking
name, age, branch, cgpa = student

print("Name:", name)
print("Age:", age)
print("Branch:", branch)
print("CGPA:", cgpa)

# 4. Tuple count()
numbers = (10, 20, 30, 20, 40)
print("Count of 20:", numbers.count(20))

# 5. Tuple index()
print("Index of 30:", numbers.index(30))

# 6. Tuple concatenation
a = (1, 2)
b = (3, 4)

print("Combined Tuple:", a + b)

# 7. Tuple repetition
print("Repeated Tuple:", a * 2)

# 8. Immutability demonstration
try:
    student[0] = "Priya"
except TypeError:
    print("Tuple cannot be modified")
