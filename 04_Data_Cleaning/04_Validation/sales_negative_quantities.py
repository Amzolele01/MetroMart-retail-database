from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. File paths
# --------------------------------------------------

PROJECT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_cleaned_date_standardised.csv"
OUTPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_negative_quantities.csv"

# --------------------------------------------------
# 2. Load standardised Sales dataset
# --------------------------------------------------

sales = pd.read_csv(INPUT_FILE)

# --------------------------------------------------
# 3. Identify negative quantities
# --------------------------------------------------

sales["quantity"] = pd.to_numeric(
    sales["quantity"],
    errors="coerce"
)

negative_quantities = sales[sales["quantity"] < 0]

# --------------------------------------------------
# 4. Export investigation report
# --------------------------------------------------

columns = [
    "transaction_id",
    "transaction_date",
    "customer_id",
    "product_id",
    "quantity",
    "unit_price",
    "discount_pct",
    "total_amount"
]

negative_report = negative_quantities[columns]

negative_report.to_csv(OUTPUT_FILE, index=False)

print("\n--- NEGATIVE QUANTITY REPORT ---")
print("Records identified:", len(negative_report))
print("Report saved to:", OUTPUT_FILE)
