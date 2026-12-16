# 1. Create a set
subjects = {"Python", "Java", "C", "Python"}
print("Original Set:", sorted(subjects))

# 2. add()
subjects.add("Cyber Security")
print("After Add:", sorted(subjects))

# 3. update()
subjects.update(["HTML", "CSS"])
print("After Update:", sorted(subjects))

# 4. remove()
subjects.remove("C")
print("After Remove:", sorted(subjects))

# 5. discard()
subjects.discard("Java")
subjects.discard("PHP")
print("After Discard:", sorted(subjects))

# 6. pop()
temp = {7}
removed = temp.pop()
print("Popped Element:", removed)
print("After Pop:", temp)

# 7. Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# Union
print("Union:", sorted(a.union(b)))

# Intersection
print("Intersection:", sorted(a.intersection(b)))

# Difference
print("Difference:", sorted(a.difference(b)))

# Symmetric Difference
print("Symmetric Difference:",
      sorted(a.symmetric_difference(b)))

# 8. Subset
print("Subset:", {1, 2}.issubset(a))

# 9. Superset
print("Superset:", a.issuperset({1, 2}))

# 10. Disjoint
print("Disjoint:", {1, 2}.isdisjoint({5, 6}))

# 11. Copy
new_set = a.copy()
new_set.add(10)

print("Original Set:", sorted(a))
print("Copied Set:", sorted(new_set))

# 12. Clear
subjects.clear()
print("After Clear:", subjects)
