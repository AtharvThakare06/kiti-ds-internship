import csv
import os
from datetime import datetime
import numpy as np

PRODUCTS = {"Electronics": [("Wireless Mouse", 850.0), ("Bluetooth Speaker", 2499.0), ("USB-C Hub", 1450.0)],
            "Home Appliances": [("Ceiling Fan", 2800.0), ("Steam Iron", 1250.0), ("Air Cooler", 7500.0)],
            "Kitchen": [("Mixer Grinder", 3600.0), ("Pressure Cooker", 1950.0), ("Electric Kettle", 1100.0)],
            "Fashion": [("Cotton Shirt", 1199.0), ("Running Shoes", 2799.0), ("Denim Jeans", 1899.0)],
            "Groceries": [("Basmati Rice 5kg", 680.0), ("Cooking Oil 1L", 195.0), ("Dry Fruits Pack", 950.0)],}
CITIES = ["Pune", "Mumbai", "Thane", "Nashik", "Nagpur", "Bengaluru", "Hyderabad", "Ahmedabad"]
COLUMNS = ["order_id", "date", "city", "category", "product", "quantity", "unit_price"]


def generate_sales_csv(filepath, n_orders=2000, seed=2026, invalid_rate=0.02):
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    rng = np.random.default_rng(seed)
    categories = list(PRODUCTS.keys())
    dates = (np.datetime64("2025-01-01") + rng.integers(0, 365, size=n_orders)).astype(str)
    cats = rng.choice(categories, size=n_orders)
    cities = rng.choice(CITIES, size=n_orders)
    qtys = rng.integers(1, 11, size=n_orders)
    n_invalid = round(n_orders * invalid_rate)
    bad_idx = set(rng.choice(n_orders, size=n_invalid, replace=False))

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(COLUMNS)
        for i in range(n_orders):
            cat = str(cats[i])
            prod, price = PRODUCTS[cat][int(rng.integers(0, len(PRODUCTS[cat])))]
            date_str, city, qty = str(dates[i]), str(cities[i]), int(qtys[i])
            if i in bad_idx:
                err = i % 4
                if err == 0:
                    qty = -2
                elif err == 1:
                    price = 0
                elif err == 2:
                    city = ""
                else:
                    date_str = "2025-02-30"
            writer.writerow([f"ORD{i + 1:04d}", date_str, city, cat, prod, qty, price])
    return n_orders, n_invalid


def load_sales_data(filepath):
    valid, rejected = [], []
    try:
        with open(filepath, "r", newline="", encoding="utf-8") as f:
            for row_num, row in enumerate(csv.DictReader(f), start=2):
                try:
                    if any(not (row.get(c) or "").strip() for c in ["order_id", "city", "category", "product"]):
                        raise ValueError("Missing text field")
                    date_str = (row.get("date") or "").strip()
                    month = datetime.strptime(date_str, "%Y-%m-%d").month
                    qty = int(row["quantity"])
                    price = float(row["unit_price"])
                    if qty <= 0 or price <= 0:
                        raise ValueError("Quantity or price must be > 0")
                    valid.append({
                        "order_id": row["order_id"].strip(),
                        "date": date_str,
                        "month": month,
                        "city": row["city"].strip(),
                        "category": row["category"].strip(),
                        "product": row["product"].strip(),
                        "quantity": qty,
                        "unit_price": price,
                        "revenue": round(qty * price, 2),
                    })
                except (ValueError, KeyError, TypeError) as e:
                    rejected.append({"row_number": row_num, "reason": str(e)})
    except FileNotFoundError:
        print(f"File not found: {filepath}")
    return valid, rejected


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "data", "sales_2025.csv")
    total, invalid = generate_sales_csv(csv_path)
    valid, rejected = load_sales_data(csv_path)
    print(f"Generated: {total} ({invalid} invalid) | Valid: {len(valid)} | Rejected: {len(rejected)}")
