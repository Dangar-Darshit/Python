import csv

find = input("Enter what you want to find : ")

products = {}
with open("products2.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        products[row["name"]] = row["price"]

for name, price in products.items():
    if find.lower() == name.lower():
        print(f"{name}: {price}")
        break
else:
    print("Product not found")