students = ["Krishna", "Anju", "Karunya", "Sahasra"]

attendance = [
    ["P", "P", "P"],
    ["P", "A", "P"],
    ["L", "P", "P"],
    ["P", "P", "P"]
]

for i in range(len(students)):

    print("\nStudent:", students[i])

    if students[i] == "Karunya":
        print("Student is on leave")
        continue

    for day in range(3):

        if attendance[i][day] == "A":
            print("Absent on Day", day + 1)
            break

        elif attendance[i][day] == "L":
            pass

        else:
            print("Present on Day", day + 1)

    print("Attendance checked")
