import csv
import random

products = [
    ("Smart TV", "Electronics", 32000),
    ("Laptop", "Electronics", 45000),
    ("Wireless Mouse", "Accessories", 800),
    ("Headphones", "Accessories", 1500),
    ("Washing Machine", "Appliances", 18000),
    ("Mixer Grinder", "Appliances", 3500),
    ("Office Chair", "Furniture", 6500),
    ("Study Table", "Furniture", 8500),
]

cities = ["Mumbai", "Pune", "Thane", "Nashik", "Nagpur"]

rows = [["order_id", "date", "product", "category", "quantity", "unit_price", "city"]]

for i in range(1, 201):
    order_id = f"ORD-{1000 + i}"
    day = random.randint(1, 28)
    date = f"2026-12-{day:02d}"
    product, category, price = random.choice(products)
    qty = random.randint(1, 5)
    city = random.choice(cities)

    if i % 25 == 5:
        qty = ""
    elif i % 50 == 10:
        qty = "five"
    elif i % 50 == 35:
        price = "abc"
    elif i % 25 == 15:
        price = -500
    elif i % 25 == 20:
        city = ""
    elif i % 25 == 0:
        rows.append([order_id, date, product, category])
        continue

    rows.append([order_id, date, product, category, qty, price, city])

with open("sales_raw.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print("sales_raw.csv created successfully with 200 records!")