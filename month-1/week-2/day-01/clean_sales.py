import csv
import json
from datetime import datetime


def write_log(message, log_file="run_log.txt"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")


def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        warning_msg = f"WARNING: Division by zero attempted ({a} / {b})."
        print(warning_msg)
        write_log(warning_msg)
        return None


def read_sales_data(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            records = list(reader)

        print(f"Total records read: {len(records)}")
        print("\n--- First 5 Records ---")
        for row in records[:5]:
            print(row)

        return records

    except FileNotFoundError:
        print(f"Error: '{filename}' file not found! Please check the file name or path.")
        write_log(f"FAILED: '{filename}' not found.")
        return None


def validate_and_clean(records):
    valid_records = []
    rejected_records = []
    required_fields = ["order_id", "date", "product", "category", "quantity", "unit_price", "city"]

    for row_num, row in enumerate(records, start=2):
        try:
            if None in row:
                raise ValueError("Extra unexpected columns in record")

            for field in required_fields:
                if row[field] is None or row[field].strip() == "":
                    raise ValueError(f"Missing or blank value in '{field}'")

            qty = int(row["quantity"].strip())
            price = float(row["unit_price"].strip())

            if qty <= 0:
                raise ValueError(f"Invalid quantity: {qty}")
            if price <= 0:
                raise ValueError(f"Invalid unit price: {price}")

            revenue = round(qty * price, 2)

            clean_row = {
                "order_id": row["order_id"].strip(),
                "date": row["date"].strip(),
                "product": row["product"].strip(),
                "category": row["category"].strip(),
                "quantity": qty,
                "unit_price": price,
                "city": row["city"].strip(),
                "revenue": revenue,
            }
            valid_records.append(clean_row)

        except (ValueError, KeyError) as e:
            rejected_row = {
                "row_number": row_num,
                "order_id": row.get("order_id", ""),
                "date": row.get("date", ""),
                "product": row.get("product", ""),
                "category": row.get("category", ""),
                "quantity": row.get("quantity", ""),
                "unit_price": row.get("unit_price", ""),
                "city": row.get("city", ""),
                "reason": str(e),
            }
            rejected_records.append(rejected_row)

    return valid_records, rejected_records


def save_csv_files(valid_records, rejected_records):
    clean_fields = ["order_id", "date", "product", "category", "quantity", "unit_price", "city", "revenue"]
    with open("sales_clean.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=clean_fields)
        writer.writeheader()
        writer.writerows(valid_records)

    rejected_fields = ["row_number", "order_id", "date", "product", "category", "quantity", "unit_price", "city", "reason"]
    with open("sales_rejected.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rejected_fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rejected_records)


def generate_summary(valid_records):
    category_revenue = {}
    city_revenue = {}
    city_order_count = {}

    for row in valid_records:
        cat = row["category"]
        city = row["city"]
        rev = row["revenue"]

        category_revenue[cat] = round(category_revenue.get(cat, 0) + rev, 2)
        city_revenue[city] = round(city_revenue.get(city, 0) + rev, 2)
        city_order_count[city] = city_order_count.get(city, 0) + 1

    city_avg_order_value = {}
    for city, total_rev in city_revenue.items():
        avg = safe_divide(total_rev, city_order_count[city])
        if avg is not None:
            city_avg_order_value[city] = round(avg, 2)

    summary = {
        "total_revenue_by_category": category_revenue,
        "total_revenue_by_city": city_revenue,
        "average_order_value_by_city": city_avg_order_value,
    }

    with open("summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    return summary


def main():
    input_file = "sales_raw.csv"
    records = read_sales_data(input_file)

    if records is None:
        return

    valid_records, rejected_records = validate_and_clean(records)
    save_csv_files(valid_records, rejected_records)
    summary = generate_summary(valid_records)

    print(f"\nValid records saved to sales_clean.csv: {len(valid_records)}")
    print(f"Rejected records saved to sales_rejected.csv: {len(rejected_records)}")

    print("\n--- Rejected Rows Preview (First 5) ---")
    for rej in rejected_records[:5]:
        print(f"Row {rej['row_number']} ({rej['order_id']}): {rej['reason']}")

    print("\n--- Summary Saved to summary.json ---")
    print(json.dumps(summary, indent=2))

    write_log(
        f"SUCCESS: Processed {len(records)} records | Valid: {len(valid_records)} | Rejected: {len(rejected_records)}"
    )


if __name__ == "__main__":
    main()