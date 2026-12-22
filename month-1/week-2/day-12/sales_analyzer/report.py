import numpy as np

MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


class SalesReport:
    def __init__(self, records):
        self.records = list(records)

    def total_revenue(self):
        if not self.records:
            return 0.0
        revenues = np.array([r["revenue"] for r in self.records], dtype=float)
        return round(float(np.sum(revenues)), 2)

    def revenue_by(self, field):
        if not self.records:
            return {}
        if field not in self.records[0]:
            raise ValueError(f"Unknown field '{field}'")
        totals = {}
        for r in self.records:
            key = r[field]
            totals[key] = totals.get(key, 0.0) + r["revenue"]
        sorted_totals = sorted(totals.items(), key=lambda item: item[1], reverse=True)
        return {k: round(float(v), 2) for k, v in sorted_totals}

    def top_products(self, n=5):
        if n <= 0 or not self.records:
            return []
        return list(self.revenue_by("product").items())[:n]

    def monthly_trend(self):
        monthly = np.zeros(12, dtype=float)
        for r in self.records:
            idx = r["month"] - 1
            if 0 <= idx < 12:
                monthly[idx] += r["revenue"]
        return monthly

    def best_month(self):
        if not self.records:
            return (None, 0.0)
        trend = self.monthly_trend()
        best_idx = int(np.argmax(trend))
        return (MONTH_NAMES[best_idx], round(float(trend[best_idx]), 2))

    def average_order_value(self):
        if not self.records:
            return 0.0
        revenues = np.array([r["revenue"] for r in self.records], dtype=float)
        return round(float(np.mean(revenues)), 2)
