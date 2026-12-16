with open("messages.txt", "r", encoding="utf-8") as file:
    words = file.read().split()

count = 0

for word in words:
    if("python" == word.lower()):
        count += 1

print("Occurrences :", count)