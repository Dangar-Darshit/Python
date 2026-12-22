import csv

marks = []

with open("marks.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        marks.append(int(row["marks"]))

total = 0

for mark in marks:
    total += mark

print("Total :", total)
print("Average :", total/len(marks))