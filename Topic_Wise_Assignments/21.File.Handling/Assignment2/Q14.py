import csv
import json

with open("results.json", "r", encoding="utf-8") as infile:
    students = json.load(infile)

with open("report.csv", "w", encoding="utf-8", newline="") as outfile:
    writer = csv.writer(outfile)
    writer.writerow(["name", "total", "average", "result"])

    for student in students:
        marks = [int(mark) for mark in student["marks"].values()]
        total = sum(marks)
        average = total / len(marks)
        result = "Pass" if all(mark >= 40 for mark in marks) else "Fail"
        writer.writerow([student["name"], total, f"{average:.2f}", result])
