import csv
import json

students = []
with open("students3.csv", "r", encoding="utf-8", newline="") as infile:
    reader = csv.DictReader(infile)
    for row in reader:
        students.append(
            {
                "name": row["name"],
                "marks": int(row["marks"]),
            }
        )

with open("students2.json", "w", encoding="utf-8") as outfile:
    json.dump(students, outfile, indent=4, ensure_ascii=False)