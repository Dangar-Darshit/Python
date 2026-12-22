import csv
import json

summary = {}
with open("employees2.csv", "r", encoding="utf-8", newline="") as infile:
    reader = csv.DictReader(infile)
    for row in reader:
        department = row["department"]
        salary = int(row["salary"])
        if department not in summary:
            summary[department] = {"count": 0, "total_salary": 0}
        summary[department]["count"] += 1
        summary[department]["total_salary"] += salary

with open("summary.json", "w", encoding="utf-8") as outfile:
    json.dump(summary, outfile, indent=4, ensure_ascii=False)