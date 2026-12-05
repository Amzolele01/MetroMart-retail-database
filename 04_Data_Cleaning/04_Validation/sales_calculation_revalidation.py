from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. Load corrected Sales dataset
# --------------------------------------------------

PROJECT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_cleaned_discount_corrected.csv"
OUTPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_calculation_revalidation.csv"

sales = pd.read_csv(INPUT_FILE)

# --------------------------------------------------
# 2. Recalculate expected totals
# --------------------------------------------------

sales["expected_total"] = (
    sales["quantity"]
    * sales["unit_price"]
    * (1 - sales["discount_pct"])
)

sales["calculation_difference"] = (
    sales["total_amount"] - sales["expected_total"]
).round(2)

mismatches = sales[
    sales["calculation_difference"].abs() >= 0.01
].copy()

# --------------------------------------------------
# 3. Export remaining mismatches
# --------------------------------------------------

mismatches.to_csv(OUTPUT_FILE, index=False)

# --------------------------------------------------
# 4. Report results
# --------------------------------------------------

print("\n--- SALES CALCULATION REVALIDATION ---")
print("Total records:", len(sales))
print("Calculation matches:", len(sales) - len(mismatches))
print("Remaining mismatches:", len(mismatches))

print("\n--- REMAINING MISMATCH DETAILS ---")

if len(mismatches) > 0:
    print(
        mismatches[
            [
                "transaction_id",
                "quantity",
                "unit_price",
                "discount_pct",
                "total_amount",
                "expected_total",
                "calculation_difference"
            ]
        ].to_string(index=False)
    )

print("\nReport saved to:", OUTPUT_FILE)
