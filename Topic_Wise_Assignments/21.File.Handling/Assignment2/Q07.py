import csv

with open("students2.csv", "r", encoding="utf-8", newline="") as file1, open("passed.csv", "w", encoding="utf-8", newline="") as file2:
    reader = csv.DictReader(file1)
    writer = csv.writer(file2)
    writer.writerow(["name", "marks"])

    for row in reader:
        if int(row["marks"]) >= 40:
            writer.writerow([row["name"], row["marks"]])