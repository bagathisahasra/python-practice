class Person:
    def __init__(self, name):
        self.name = name
    def role(self):
        return "Person"
class Student(Person):
    def __init__(self, name, marks):
        super().__init__(name)
        self.marks = marks
    def role(self):
        return "Student"
    def grade(self):
        avg = sum(self.marks) / len(self.marks)
        return "A" if avg >= 80 else "B"
    def __str__(self):
        return f"{self.name}: {self.grade()}"
people = [Person("Sir"), Student("sahasra", [90, 80, 85])]
for p in people:
    print(p.role())
print(people[1])
