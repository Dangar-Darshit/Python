import json

with open("students.json", "r", encoding="utf-8") as file:
    students = json.load(file)

if not students:
    print("No students found")
else:
    highest_marks = max(student["marks"] for student in students)
    for student in students:
        if student["marks"] == highest_marks:
            print(f"{student['name']}: {student['marks']}")