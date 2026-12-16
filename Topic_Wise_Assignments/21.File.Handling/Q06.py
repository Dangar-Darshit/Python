with open("notes.txt", "r", encoding="utf-8") as file:
    length = len(file.readlines())

print("Total lines:", length)