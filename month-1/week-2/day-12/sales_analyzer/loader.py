import csv
import os
from datetime import datetime
import numpy as np

PRODUCTS_BY_CATEGORY = {
    "Electronics": [("Wireless Mouse", 850.0), ("Bluetooth Speaker", 2499.0), ("USB-C Hub", 1450.0)],
    "Home Appliances": [("Ceiling Fan", 2800.0), ("Steam Iron", 1250.0), ("Air Cooler", 7500.0)],
    "Kitchen": [("Mixer Grinder", 3600.0), ("Pressure Cooker", 1950.0), ("Electric Kettle", 1100.0)],
    "Fashion": [("Cotton Shirt", 1199.0), ("Running Shoes", 2799.0), ("Denim Jeans", 1899.0)],
    "Groceries": [("Basmati Rice 5kg", 680.0), ("Cooking Oil 1L", 195.0), ("Dry Fruits Pack", 950.0)],
}

CITIES = ["Pune", "Mumbai", "Thane", "Nashik", "Nagpur", "Bengaluru", "Hyderabad", "Ahmedabad"]
REQUIRED_COLUMNS = ["order_id", "date", "city", "category", "product", "quantity", "unit_price"]
DAYS_IN_MONTH_2025 = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def generate_sales_csv(filepath, n_orders=2000, seed=2026, invalid_rate=0.02):
    folder = os.path.dirname(filepath)
    if folder:
        os.makedirs(folder, exist_ok=True)

    rng = np.random.default_rng(seed)
    categories = list(PRODUCTS_BY_CATEGORY.keys())

    months = rng.integers(1, 13, size=n_orders)
    city_indices = rng.integers(0, len(CITIES), size=n_orders)
    cat_indices = rng.integers(0, len(categories), size=n_orders)
    quantities = rng.integers(1, 11, size=n_orders)

    n_invalid = round(n_orders * invalid_rate)
    invalid_positions = set(rng.choice(n_orders, size=n_invalid, replace=False))
    corrupt_count = 0

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(REQUIRED_COLUMNS)

        for i in range(n_orders):
            order_id = f"ORD{i + 1:04d}"
            month = int(months[i])
            day = int(rng.integers(1, DAYS_IN_MONTH_2025[month - 1] + 1))
            date_str = f"2025-{month:02d}-{day:02d}"

            city = CITIES[int(city_indices[i])]
            category = categories[int(cat_indices[i])]
            prod_list = PRODUCTS_BY_CATEGORY[category]
            product, unit_price = prod_list[int(rng.integers(0, len(prod_list)))]
            qty = int(quantities[i])

            # inject ~2% invalid rows
            if i in invalid_positions:
                err = corrupt_count % 8
                corrupt_count += 1
                if err == 0:
                    qty = -3
                elif err == 1:
                    qty = 0
                elif err == 2:
                    qty = "abc"
                elif err == 3:
                    unit_price = -250.0
                elif err == 4:
                    unit_price = ""
                elif err == 5:
                    date_str = "2025-02-30"
                elif err == 6:
                    city = ""
                elif err == 7:
                    category = ""

            writer.writerow([order_id, date_str, city, category, product, qty, unit_price])

    return n_orders, n_invalid


def load_sales_data(filepath):
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")

    valid_records = []
    rejected_records = []

    with open(filepath, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("CSV file is empty or missing header.")

        missing_cols = set(REQUIRED_COLUMNS) - set(reader.fieldnames)
        if missing_cols:
            raise ValueError(f"Missing columns: {sorted(missing_cols)}")

        for row_num, row in enumerate(reader, start=2):
            reasons = []

            order_id = (row.get("order_id") or "").strip()
            date_str = (row.get("date") or "").strip()
            city = (row.get("city") or "").strip()
            category = (row.get("category") or "").strip()
            product = (row.get("product") or "").strip()
            qty_str = (row.get("quantity") or "").strip()
            price_str = (row.get("unit_price") or "").strip()

            if not order_id:
                reasons.append("Missing order_id")
            if not city:
                reasons.append("Missing city")
            if not category:
                reasons.append("Missing category")
            if not product:
                reasons.append("Missing product")

            date_obj = None
            if not date_str:
                reasons.append("Missing date")
            else:
                try:
                    date_obj = datetime.strptime(date_str, "%Y-%m-%d")
                except ValueError:
                    reasons.append(f"Invalid date '{date_str}'")

            quantity = None
            if not qty_str:
                reasons.append("Missing quantity")
            else:
                try:
                    quantity = int(qty_str)
                    if quantity <= 0:
                        reasons.append(f"Non-positive quantity '{qty_str}'")
                except ValueError:
                    reasons.append(f"Non-integer quantity '{qty_str}'")

            unit_price = None
            if not price_str:
                reasons.append("Missing unit_price")
            else:
                try:
                    unit_price = float(price_str)
                    if unit_price <= 0:
                        reasons.append(f"Invalid unit_price '{price_str}'")
                except ValueError:
                    reasons.append(f"Non-numeric unit_price '{price_str}'")

            if reasons:
                rejected_records.append({
                    "row_number": row_num,
                    "order_id": order_id or "N/A",
                    "reason": "; ".join(reasons),
                    "raw_row": dict(row),
                })
            else:
                valid_records.append({
                    "order_id": order_id,
                    "date": date_str,
                    "month": date_obj.month,
                    "city": city,
                    "category": category,
                    "product": product,
                    "quantity": quantity,
                    "unit_price": unit_price,
                    "revenue": round(quantity * unit_price, 2),
                })

    return valid_records, rejected_records


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "data", "sales_2025.csv")
    total, invalid = generate_sales_csv(csv_path)
    print(f"Generated {csv_path} -> {total} rows ({invalid} invalid)")
    valid, rejected = load_sales_data(csv_path)
    print(f"Valid: {len(valid)} | Rejected: {len(rejected)}")
