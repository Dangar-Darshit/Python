import json

profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}

with open("profile.json", "w", encoding="utf-8") as file:
    json.dump(profile, file, indent=4, ensure_ascii=False)