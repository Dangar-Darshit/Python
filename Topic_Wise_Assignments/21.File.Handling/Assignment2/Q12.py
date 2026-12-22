import csv
import json

with open("employees.json", "r", encoding="utf-8") as infile:
    employees = json.load(infile)

fieldnames = ["id", "name", "department"]
with open("employees3.csv", "w", encoding="utf-8", newline="") as outfile:
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(employees)