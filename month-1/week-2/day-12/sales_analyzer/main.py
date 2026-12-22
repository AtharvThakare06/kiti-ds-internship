import json
import os
from collections import Counter
import numpy as np
from loader import generate_sales_csv, load_sales_data
from report import MONTH_NAMES, SalesReport


def verify_with_pandas(csv_path, report):
    try:
        import pandas as pd
    except ImportError:
        return {"available": False, "note": "Pandas is not installed."}

    df = pd.read_csv(csv_path, dtype=str, keep_default_na=False)

    non_empty = (
        (df["order_id"].str.strip() != "")
        & (df["city"].str.strip() != "")
        & (df["category"].str.strip() != "")
        & (df["product"].str.strip() != "")
    )
    valid_date = pd.to_datetime(df["date"].str.strip(), format="%Y-%m-%d", errors="coerce")
    qty_str = df["quantity"].str.strip()
    is_int = qty_str.str.fullmatch(r"-?\d+")
    qty_num = pd.to_numeric(qty_str.where(is_int), errors="coerce")
    price_num = pd.to_numeric(df["unit_price"].str.strip(), errors="coerce")

    clean_mask = non_empty & valid_date.notna() & qty_num.notna() & (qty_num > 0) & price_num.notna() & (price_num > 0)
    clean_df = df.loc[clean_mask].copy()
    clean_df["quantity"] = qty_num.loc[clean_mask].astype(int)
    clean_df["unit_price"] = price_num.loc[clean_mask].astype(float)
    clean_df["month"] = valid_date.loc[clean_mask].dt.month
    clean_df["revenue"] = clean_df["quantity"] * clean_df["unit_price"]

    pd_count = int(len(clean_df))
    pd_total = round(float(clean_df["revenue"].sum()), 2) if pd_count else 0.0
    pd_aov = round(float(clean_df["revenue"].mean()), 2) if pd_count else 0.0
    pd_best_rev = round(float(clean_df.groupby("month")["revenue"].sum().max()), 2) if pd_count else 0.0

    rep_count = len(report.records)
    rep_total = report.total_revenue()
    rep_aov = report.average_order_value()
    _, rep_best_rev = report.best_month()

    checks = {
        "valid_orders": {"analyzer": rep_count, "pandas": pd_count, "match": rep_count == pd_count},
        "total_revenue": {"analyzer": rep_total, "pandas": pd_total, "match": bool(np.isclose(rep_total, pd_total, atol=0.01))},
        "average_order_value": {"analyzer": rep_aov, "pandas": pd_aov, "match": bool(np.isclose(rep_aov, pd_aov, atol=0.01))},
        "best_month_revenue": {"analyzer": rep_best_rev, "pandas": pd_best_rev, "match": bool(np.isclose(rep_best_rev, pd_best_rev, atol=0.01))},
    }
    return {"available": True, "all_matched": all(item["match"] for item in checks.values()), "checks": checks}


def build_text_report(summary, pandas_check):
    dq = summary["data_quality"]
    lines = [
        "==================================================",
        "         RETAIL SALES ANALYZER REPORT (2025)",
        "==================================================",
        f"Total Rows Read:       {dq['total_rows']}",
        f"Valid Orders:          {dq['valid_orders']}",
        f"Rejected Rows:         {dq['rejected_rows']} ({dq['rejection_rate_pct']:.2f}%)",
        "",
        "--- Key Revenue Metrics ---",
        f"Total Revenue:         Rs.{summary['total_revenue']:,.2f}",
        f"Average Order Value:   Rs.{summary['average_order_value']:,.2f}",
        f"Best Month:            {summary['best_month']['month']} (Rs.{summary['best_month']['revenue']:,.2f})",
        "",
        "--- Revenue by Category ---",
    ]
    for cat, rev in summary["revenue_by_category"].items():
        lines.append(f"  {cat:<18} Rs.{rev:>12,.2f}")

    lines.append("\n--- Revenue by City ---")
    for city, rev in summary["revenue_by_city"].items():
        lines.append(f"  {city:<18} Rs.{rev:>12,.2f}")

    lines.append("\n--- Top 5 Products ---")
    for rank, item in enumerate(summary["top_5_products"], start=1):
        lines.append(f"  {rank}. {item['product']:<20} Rs.{item['revenue']:>12,.2f}")

    lines.append("\n--- Monthly Revenue Trend ---")
    for m, rev in summary["monthly_trend"].items():
        lines.append(f"  {m:<5} Rs.{rev:>12,.2f}")

    lines.append("\n--- Rejection Reasons Breakdown ---")
    if dq["rejection_reasons"]:
        for reason, count in dq["rejection_reasons"].items():
            lines.append(f"  {count:>2}x  {reason}")
    else:
        lines.append("  None")

    lines.append("\n--- Bonus: Pandas Verification ---")
    if pandas_check.get("available"):
        for metric, d in pandas_check["checks"].items():
            status = "MATCH" if d["match"] else "MISMATCH"
            lines.append(f"  [{status}] {metric:<22} Analyzer={d['analyzer']} | Pandas={d['pandas']}")
    else:
        lines.append(f"  Skipped ({pandas_check.get('note')})")

    lines.append("==================================================")
    return "\n".join(lines)


def run_analysis(csv_path=None, output_dir=None):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = csv_path if csv_path else os.path.join(base_dir, "data", "sales_2025.csv")
    output_dir = output_dir if output_dir else os.path.join(base_dir, "output")
    os.makedirs(output_dir, exist_ok=True)

    if not os.path.exists(csv_path):
        total_gen, invalid_gen = generate_sales_csv(csv_path, n_orders=2000, seed=2026, invalid_rate=0.02)
        print(f"Generated {os.path.basename(csv_path)} with {total_gen} rows ({invalid_gen} invalid).\n")

    valid_records, rejected_records = load_sales_data(csv_path)
    total_rows = len(valid_records) + len(rejected_records)
    rejection_rate = (len(rejected_records) / total_rows * 100) if total_rows else 0.0
    reason_counts = dict(sorted(Counter(r["reason"] for r in rejected_records).items(), key=lambda x: x[1], reverse=True))

    report = SalesReport(valid_records)
    monthly_array = report.monthly_trend()
    assert isinstance(monthly_array, np.ndarray) and monthly_array.shape == (12,)

    best_month_name, best_month_rev = report.best_month()
    top_products = report.top_products(5)

    summary = {
        "data_quality": {
            "source_file": os.path.basename(csv_path),
            "total_rows": total_rows,
            "valid_orders": len(valid_records),
            "rejected_rows": len(rejected_records),
            "rejection_rate_pct": round(rejection_rate, 2),
            "rejection_reasons": reason_counts,
        },
        "total_revenue": report.total_revenue(),
        "average_order_value": report.average_order_value(),
        "best_month": {"month": best_month_name, "revenue": best_month_rev},
        "revenue_by_category": report.revenue_by("category"),
        "revenue_by_city": report.revenue_by("city"),
        "top_5_products": [{"product": name, "revenue": rev} for name, rev in top_products],
        "monthly_trend": {MONTH_NAMES[i]: round(float(monthly_array[i]), 2) for i in range(12)},
    }

    pandas_check = verify_with_pandas(csv_path, report)
    summary["pandas_verification"] = pandas_check

    summary_path = os.path.join(output_dir, "summary.json")
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    report_text = build_text_report(summary, pandas_check)
    report_path = os.path.join(output_dir, "report.txt")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_text + "\n")

    print(report_text)
    print(f"\nSaved files:\n  - {summary_path}\n  - {report_path}")


if __name__ == "__main__":
    try:
        run_analysis()
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")
