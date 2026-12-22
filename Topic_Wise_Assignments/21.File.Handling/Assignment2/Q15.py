import csv
import json

product_sales = {}
total_revenue = 0

with open("products.json", "r", encoding="utf-8") as products_file:
    products = json.load(products_file)

with open("sales.csv", "r", encoding="utf-8", newline="") as sales_file:
    reader = csv.DictReader(sales_file)
    for row in reader:
        product_id = row["product_id"]
        quantity = int(row["quantity"])
        name = products[product_id]["name"]
        price = products[product_id]["price"]

        if product_id not in product_sales:
            product_sales[product_id] = {
                "name": name,
                "quantity_sold": 0,
                "revenue": 0,
            }

        revenue = quantity * price
        product_sales[product_id]["quantity_sold"] += quantity
        product_sales[product_id]["revenue"] += revenue
        total_revenue += revenue

final_report = {
    "products": product_sales,
    "total_revenue": total_revenue,
}

with open("sales_report.json", "w", encoding="utf-8") as report_file:
    json.dump(final_report, report_file, indent=4, ensure_ascii=False)