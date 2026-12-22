import json
import os
from collections import Counter
import numpy as np
import pandas as pd
from loader import generate_sales_csv, load_sales_data
from report import MONTH_NAMES, SalesReport


def verify_with_pandas(csv_path, report):
    df = pd.read_csv(csv_path, dtype=str, keep_default_na=False)
    non_empty = (
        (df["order_id"].str.strip() != "")
        & (df["city"].str.strip() != "")
        & (df["category"].str.strip() != "")
        & (df["product"].str.strip() != "")
    )
    dates = pd.to_datetime(df["date"].str.strip(), format="%Y-%m-%d", errors="coerce")
    qty = pd.to_numeric(df["quantity"].str.strip(), errors="coerce")
    price = pd.to_numeric(df["unit_price"].str.strip(), errors="coerce")
    mask = non_empty & dates.notna() & (qty > 0) & (qty % 1 == 0) & (price > 0)

    clean = df[mask].copy()
    clean["month"] = dates[mask].dt.month
    clean["revenue"] = qty[mask] * price[mask]

    pd_total = round(float(clean["revenue"].sum()), 2)
    pd_aov = round(float(clean["revenue"].mean()), 2)
    pd_best = MONTH_NAMES[int(clean.groupby("month")["revenue"].sum().idxmax()) - 1]

    rep_total = report.total_revenue()
    rep_aov = report.average_order_value()
    rep_best, _ = report.best_month()

    return {
        "total_revenue": {"analyzer": rep_total, "pandas": pd_total, "match": bool(np.isclose(rep_total, pd_total, atol=0.01))},
        "average_order_value": {"analyzer": rep_aov, "pandas": pd_aov, "match": bool(np.isclose(rep_aov, pd_aov, atol=0.01))},
        "best_month": {"analyzer": rep_best, "pandas": pd_best, "match": rep_best == pd_best},
    }


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "data", "sales_2025.csv")
    out_dir = os.path.join(base_dir, "output")
    os.makedirs(out_dir, exist_ok=True)

    if not os.path.exists(csv_path):
        total_gen, bad_gen = generate_sales_csv(csv_path)
        print(f"Generated sales_2025.csv: {total_gen} rows ({bad_gen} invalid)")

    valid, rejected = load_sales_data(csv_path)
    if not valid:
        print("No valid records found.")
        return

    report = SalesReport(valid)
    best_month, best_rev = report.best_month()
    monthly = report.monthly_trend()
    reasons = dict(Counter(r["reason"] for r in rejected))
    checks = verify_with_pandas(csv_path, report)

    summary = {
        "total_rows": len(valid) + len(rejected),
        "valid_orders": len(valid),
        "rejected_rows": len(rejected),
        "rejection_reasons": reasons,
        "total_revenue": report.total_revenue(),
        "average_order_value": report.average_order_value(),
        "best_month": {"month": best_month, "revenue": best_rev},
        "revenue_by_category": report.revenue_by("category"),
        "revenue_by_city": report.revenue_by("city"),
        "top_5_products": [{"product": p, "revenue": r} for p, r in report.top_products(5)],
        "monthly_trend": {MONTH_NAMES[i]: round(float(monthly[i]), 2) for i in range(12)},
        "pandas_check": checks,
    }

    with open(os.path.join(out_dir, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    lines = [
        "RETAIL SALES REPORT (2025)",
        "--------------------------",
        f"Total Rows: {summary['total_rows']} | Valid: {summary['valid_orders']} | Rejected: {summary['rejected_rows']}",
        f"Total Revenue: Rs.{summary['total_revenue']:,.2f}",
        f"Average Order Value: Rs.{summary['average_order_value']:,.2f}",
        f"Best Month: {best_month} (Rs.{best_rev:,.2f})",
        "\nRevenue by Category:",
        *[f"  {k}: Rs.{v:,.2f}" for k, v in summary["revenue_by_category"].items()],
        "\nRevenue by City:",
        *[f"  {k}: Rs.{v:,.2f}" for k, v in summary["revenue_by_city"].items()],
        "\nTop 5 Products:",
        *[f"  {i}. {p}: Rs.{r:,.2f}" for i, (p, r) in enumerate(report.top_products(5), 1)],
        "\nMonthly Trend:",
        *[f"  {m}: Rs.{v:,.2f}" for m, v in summary["monthly_trend"].items()],
        "\nRejection Reasons:",
        *[f"  {c}x {r}" for r, c in reasons.items()],
        "\nPandas Verification:",
        *[f"  [{'MATCH' if d['match'] else 'MISMATCH'}] {k}: {d['analyzer']} vs {d['pandas']}" for k, d in checks.items()],
    ]
    report_text = "\n".join(lines)

    with open(os.path.join(out_dir, "report.txt"), "w", encoding="utf-8") as f:
        f.write(report_text + "\n")

    print(report_text)


if __name__ == "__main__":
    main()
