from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. Load discount anomalies
# --------------------------------------------------

PROJECT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_discount_anomalies.csv"

sales = pd.read_csv(INPUT_FILE)

# --------------------------------------------------
# 2. Calculate implied discount rates
# --------------------------------------------------

sales["gross_total"] = sales["quantity"] * sales["unit_price"]

sales["implied_discount_pct"] = (
    (1 - sales["total_amount"] / sales["gross_total"]) * 100
).round(2)

# --------------------------------------------------
# 3. Display findings
# --------------------------------------------------

print("\n--- IMPLIED DISCOUNT ANALYSIS ---")

print(
    sales[
        [
            "transaction_id",
            "discount_pct",
            "gross_total",
            "total_amount",
            "implied_discount_pct"
        ]
    ].to_string(index=False)
)

print("\n--- IMPLIED DISCOUNT DISTRIBUTION ---")
print(sales["implied_discount_pct"].value_counts().to_string())
