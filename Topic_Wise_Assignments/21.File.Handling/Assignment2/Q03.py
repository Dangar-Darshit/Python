import csv

with open("employees.csv", "a", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([103, "Amit"])