with open("source.txt", "r", encoding="utf-8") as file:
    source = file.readlines()

with open("destination.txt", "w", encoding="utf-8") as file:
    file.writelines(source)