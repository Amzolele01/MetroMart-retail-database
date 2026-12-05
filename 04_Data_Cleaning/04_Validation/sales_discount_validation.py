from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. Load corrected Sales dataset
# --------------------------------------------------

PROJECT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_cleaned_discount_corrected.csv"

sales = pd.read_csv(INPUT_FILE)

# --------------------------------------------------
# 2. Validate discount values
# --------------------------------------------------

sales["discount_pct"] = pd.to_numeric(
    sales["discount_pct"],
    errors="coerce"
)

missing = sales["discount_pct"].isna().sum()
below_zero = (sales["discount_pct"] < 0).sum()
above_one = (sales["discount_pct"] > 1).sum()

# --------------------------------------------------
# 3. Report discount distribution
# --------------------------------------------------

print("\n--- FINAL DISCOUNT VALIDATION ---")
print("Total records:", len(sales))
print("Missing discount values:", missing)
print("Discounts below 0:", below_zero)
print("Discounts above 1:", above_one)

print("\n--- DISCOUNT DISTRIBUTION ---")
print(
    sales["discount_pct"]
    .value_counts()
    .sort_index()
    .to_string()
)

print("\n--- VALIDATION STATUS ---")

if missing == 0 and below_zero == 0 and above_one == 0:
    print("All discount values fall within the tested range of 0 to 1.")
else:
    print("Further discount investigation is required.")

