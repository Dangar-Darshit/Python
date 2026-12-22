student = {}

student["name"] = "Harry"
student["roll_no"] = 21
student["course"] = "B.Tech CSE-AI"
student["city"] = "Delhi"

for key in student.keys():
    print(key,end=" , ")
print()
for value in student.values():
    print(value, end=" , ")