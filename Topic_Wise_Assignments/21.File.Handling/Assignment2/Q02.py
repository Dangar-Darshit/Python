import csv

products = [["Pen", 10], ["Notebook", 50], ["Pencil", 5]]

with open("products.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerows([["name","price"], ["Pen", 10], ["Notebook", 50], ["Pencil", 5]])
