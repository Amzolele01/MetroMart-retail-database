from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. File paths
# --------------------------------------------------

PROJECT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_cleaned_date_standardised.csv"
OUTPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_discount_anomalies.csv"

# --------------------------------------------------
# 2. Load Sales dataset
# --------------------------------------------------

sales = pd.read_csv(INPUT_FILE)

# --------------------------------------------------
# 3. Identify unusual discount values
# --------------------------------------------------

sales["discount_pct"] = pd.to_numeric(
    sales["discount_pct"],
    errors="coerce"
)

anomalies = sales[sales["discount_pct"] > 1]

# --------------------------------------------------
# 4. Calculate expected totals
# --------------------------------------------------

anomalies = anomalies.copy()

anomalies["expected_total"] = (
    anomalies["quantity"]
    * anomalies["unit_price"]
    * (1 - anomalies["discount_pct"])
)

anomalies["calculation_difference"] = (
    anomalies["total_amount"] - anomalies["expected_total"]
)

anomalies.to_csv(OUTPUT_FILE, index=False)

print("\n--- DISCOUNT ANOMALY INVESTIGATION ---")
print("Records identified:", len(anomalies))
print("\n", anomalies.to_string(index=False))
print("\nReport saved to:", OUTPUT_FILE)
