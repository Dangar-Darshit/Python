products = {"Pen":200, "Notebook":20,"Pencil":5,"Eraser":9}
total = []

for key,value in products.items():
    if (value <= 10):
        print(key, ":", value)
    total.append(value)

print("Total :", sum(total))