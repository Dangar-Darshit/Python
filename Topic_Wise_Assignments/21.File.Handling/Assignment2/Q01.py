import csv

with open("students.csv", 'r', encoding="utf-8", newline="") as file:
    output = csv.DictReader(file)
    for row in output:
        print(row["name"],":", row["marks"])