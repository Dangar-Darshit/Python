import json

with open("student.json", "r", encoding="utf-8") as file:
    print(json.load(file))