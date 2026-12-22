with open("raw.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
    # print(lines)

for line in lines :
    with open("clean.txt", "a", encoding="utf-8") as file:
        if(not(line == " " or line == "\n")):
            file.write(line)