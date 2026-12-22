# Retail Sales Analyzer (2025)

A modular Python package that generates, validates, and analyses one year of synthetic retail sales data using file handling, exception handling, Object-Oriented Programming (OOP), NumPy, and Pandas.

---

## Project Structure

```text
sales_analyzer/
│
├── data/
│   └── sales_2025.csv        # Generated 12-month sales dataset (2,000 rows, ~2% invalid)
│
├── output/
│   ├── summary.json          # Structured JSON summary of key sales metrics
│   └── report.txt            # Human-readable retail sales report
│
├── loader.py                 # CSV reader, row validator, and error tracker
├── report.py                 # SalesReport class for revenue and trend analysis
├── main.py                   # Entry point: data generation, analysis, reporting, and Pandas verification
└── README.md                 # Project documentation and Week 2 Concept Self-Review
```

---

## Installation & Execution

### Prerequisites
- Python 3.9 or higher
- `numpy`
- `pandas`

### Setup Steps
1. Open a terminal and navigate to the project directory:
   ```bash
   cd week-2/saturday/sales_analyzer
   ```
2. Install the required libraries (inside your virtual environment if you are using one):
   ```bash
   pip install numpy pandas
   ```
3. Run the main program:
   ```bash
   python main.py
   ```

Running `main.py` automatically:
1. Creates `data/sales_2025.csv` with 2,000 orders across 12 months, 5 categories, and 8 cities (including ~2% intentionally invalid rows).
2. Validates every row via `loader.py` without crashing on bad data.
3. Computes all sales metrics via the `SalesReport` class in `report.py`.
4. Exports `output/summary.json` and `output/report.txt`.
5. Displays key statistics and Pandas cross-verification results in the terminal.

---

## Analysis Modules & Methods

### 1. Data Loader (`loader.py`)
- **`validate_row(row)`**: Checks that required text fields (`order_id`, `order_date`, `city`, `category`, `product`) are non-empty, `order_date` is a valid `YYYY-MM-DD` date, `quantity` is a positive integer, and `unit_price` is a positive number. Returns a clean record dictionary (with `month` and `revenue`) or an error reason.
- **`load_sales_data(filepath)`**: Reads the CSV file safely using `with open(...)` and `csv.DictReader`, separating rows into `valid_records` and `rejected_records` (with line numbers and rejection reasons). Handles `FileNotFoundError` and `OSError` gracefully.

### 2. Sales Report (`report.py` — `SalesReport` Class)
- **`total_revenue()`**: Returns the total revenue across all valid orders.
- **`revenue_by(field)`**: Groups and sums revenue by any given field (such as `"category"`, `"city"`, or `"product"`), sorted from highest to lowest.
- **`top_products(n=5)`**: Returns the top `n` products ranked by total revenue.
- **`monthly_trend()`**: Returns a 12-element NumPy array representing total revenue for each month from January (index 0) to December (index 11).
- **`best_month()`**: Identifies the highest-revenue month and returns `(month_name, revenue)`.
- **`average_order_value()`**: Calculates the mean revenue per valid order.

### 3. Bonus Verification (`main.py`)
- **`verify_with_pandas(filepath, report)`**: Loads `data/sales_2025.csv` using Pandas, applies the same validation rules, and cross-checks **Total Revenue**, **Average Order Value**, **Best Month**, and **Top City** against the `SalesReport` output.

---

## Sample Output

*(Note: Run `python main.py` and replace the sample values below with your actual terminal output.)*

```text
Generated dataset: data/sales_2025.csv (2000 rows, ~40 invalid)
Saved JSON summary: output/summary.json
Saved text report:  output/report.txt

==================================================
         RETAIL SALES ANALYZER SUMMARY
==================================================
Valid Records        : 1960
Rejected Records     : 40
