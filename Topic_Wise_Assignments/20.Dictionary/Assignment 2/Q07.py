fruits = {"Apple": 120, "Banana": 50, "Mango": 90}

fruit = input("Enter fruit name: ").capitalize()
price = int(input("Enter Fruit price: "))
f = False
p = False

for key in fruits.keys():
    if(fruit==key):
        f = True

for value in fruits.values():
    if(price==value):
        p = True


if f and p:
    print(True)
else:
    print(False)