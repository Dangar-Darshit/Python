students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}


for name,marks in students.items():
    total = 0
    for sub,mark in students[name].items():
        total += mark
    students[name]["Total"] = total
    students[name]["Average"] = total//3

totals = []
for student,total in students.items():
    totals.append(students[student]["Total"])

for student,total in students.items():
    if (students[student]["Total"] == max(totals)):
        print(student, ":", max(totals))
