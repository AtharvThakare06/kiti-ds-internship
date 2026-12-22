# Retail Sales Analyzer (DS-M1-T12)

A Python project that generates and analyzes 1 year of retail sales data (2025) using file handling, exception handling, NumPy, Pandas, and OOP.

## Project Structure

sales_analyzer/
├── data/
│   └── sales_2025.csv    # 2,000 orders, 12 months (~2% invalid rows)
├── output/
│   ├── summary.json      # analysis summary in JSON
│   └── report.txt        # text sales report
├── loader.py             # generates CSV and validates rows
├── report.py             # SalesReport class
├── main.py               # runs full analysis and Pandas check
└── README.md


## How to Run

1. Install libraries if needed:
   bash
   pip install numpy pandas
3. Open the project folder and run:
   bash
   cd sales_analyzer
   python main.py
   (`main.py` creates `data/sales_2025.csv` if missing. You can also run `python loader.py` first.)
4. Check the saved outputs in `output/summary.json` and `output/report.txt`.

## Analysis Methods (`report.py`)

- `total_revenue()` - total revenue of all valid orders using `np.sum()`.
- `revenue_by(field)` - revenue grouped by `category`, `city`, or `product` (sorted high to low).
- `top_products(n)` - top `n` products by revenue.
- `monthly_trend()` - 12-value NumPy array for Jan to Dec revenue.
- `best_month()` - month name and revenue with highest sales using `np.argmax()`.
- `average_order_value()` - average revenue per valid order using `np.mean()`.

## Bonus Check

`main.py` reads the same CSV with Pandas and checks 3 results against `SalesReport`: `total_revenue`, `average_order_value`, and `best_month`.

## Sample Output

(Paste your terminal output from `python main.py
