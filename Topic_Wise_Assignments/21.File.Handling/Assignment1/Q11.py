with open("numbers.txt", "r", encoding="utf-8") as file:
    numbers = file.read().split()

for number in numbers:
    if (int(number)%2==0):
        with open("even.txt", "a", encoding="utf-8") as file:
            file.write(f"{number}\n")
    else:
        with open("odd.txt", "a", encoding="utf-8") as file:
            file.write(f"{number}\n")