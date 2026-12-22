import json

id = int(input("Enter The ID : "))
quantity = int(input("Enter The Quantity : "))
with open("./inventory.json", "r", encoding="utf-8") as file:
    stats = json.load(file)
    for i in stats:
        if id == i["id"]:
            i["quantity"] = quantity

with open("./inventory.json","w",encoding="utf-8") as output:
    json.dump(stats,output,indent=4,ensure_ascii=False)
