with open("marks.txt", "r", encoding="utf-8") as file:
    marks = file.read().split()

total = 0

for mark in marks:
    total += int(mark)

print("Total :", total)
print("Average: ", total/len(marks))