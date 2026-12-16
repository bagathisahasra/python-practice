# 1. Create a dictionary
student = {
    "name": "sahasra",
    "age": 18,
    "branch": "CSC"
}

print("Original Dictionary:", student)

# 2. Add a new element
student["cgpa"] = 8.5
print("After Adding:", student)

# 3. get()
print("Student Name:", student.get("name"))

# 4. keys()
print("Keys:", list(student.keys()))

# 5. values()
print("Values:", list(student.values()))

# 6. items()
print("Items:", list(student.items()))

# 7. Loop with items()
print("Student Details:")
for key, value in student.items():
    print(key, ":", value)

# 8. update()
student.update({"age": 21, "city": "Hyderabad"})
print("After Update:", student)

# 9. pop()
student.pop("city")
print("After Pop:", student)

# 10. popitem()
removed = student.popitem()
print("Removed Item:", removed)

# 11. setdefault()
student.setdefault("college", "ANITS")
student.setdefault("name", "Priya")
print("After Setdefault:", student)

# 12. fromkeys()
keys = ["Python", "Java", "C"]
new_dict = dict.fromkeys(keys, 0)
print("New Dictionary:", new_dict)

# 13. copy()
copy_dict = student.copy()
copy_dict["grade"] = "A"

print("Original:", student)
print("Copied:", copy_dict)

# 14. del
del student["age"]
print("After Delete:", student)

# 15. Dictionary comprehension
squares = {x: x*x for x in range(1, 5)}
print("Squares Dictionary:", squares)

# 16. clear()
student.clear()
print("After Clear:", student)
