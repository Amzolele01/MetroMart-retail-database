
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. File paths and approved provisional corrections
# --------------------------------------------------

PROJECT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_cleaned_date_standardised.csv"
OUTPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_cleaned_discount_corrected.csv"

corrections = {
    "T0020808": 0.15,
    "T0037868": 0.00,
    "T0055273": 0.00,
    "T0060645": 0.10,
    "T0062840": 0.00,
    "T0085636": 0.10
}

# --------------------------------------------------
# 2. Load and check the working dataset
# --------------------------------------------------

sales = pd.read_csv(INPUT_FILE)

if len(sales) != 100000 or len(sales.columns) != 10:
    raise ValueError("Unexpected Sales dataset structure.")

sales["discount_pct"] = pd.to_numeric(
    sales["discount_pct"], errors="raise"
)

# --------------------------------------------------
# 3. Verify the six original values
# --------------------------------------------------

for transaction_id, new_discount in corrections.items():
    matching = sales["transaction_id"] == transaction_id

    if matching.sum() != 1:
        raise ValueError(
            f"Expected exactly one record for {transaction_id}."
        )

    old_discount = sales.loc[matching, "discount_pct"].iloc[0]

    if old_discount != 1.25:
        raise ValueError(
            f"Unexpected original discount for {transaction_id}: {old_discount}"
        )

# --------------------------------------------------
# 4. Apply provisional corrections
# --------------------------------------------------

for transaction_id, new_discount in corrections.items():
    matching = sales["transaction_id"] == transaction_id
    sales.loc[matching, "discount_pct"] = new_discount

# --------------------------------------------------
# 5. Validate corrected calculations
# --------------------------------------------------

sales["expected_total"] = (
    sales["quantity"]
    * sales["unit_price"]
    * (1 - sales["discount_pct"])
)

sales["calculation_match"] = (
    (sales["total_amount"] - sales["expected_total"]).abs() < 0.01
)

corrected_records = sales[
    sales["transaction_id"].isin(corrections)
]

if not corrected_records["calculation_match"].all():
    raise ValueError("At least one corrected record still fails calculation.")

# --------------------------------------------------
# 6. Export the updated working dataset
# --------------------------------------------------

sales = sales.drop(
    columns=["expected_total", "calculation_match"]
)

sales.to_csv(OUTPUT_FILE, index=False)

print("\n--- DISCOUNT CORRECTION RESULTS ---")
print("Records in dataset:", len(sales))
print("Discount values corrected:", len(corrections))
print("Corrected records passing calculation:",
      len(corrected_records))
print("Output:", OUTPUT_FILE)
print("\n--- CORRECTIONS APPLIED ---")

for transaction_id, new_discount in corrections.items():
    print(f"{transaction_id}: 1.25 -> {new_discount:.2f}")

# --------------------------------------------------
# 3. Report discount distribution
# --------------------------------------------------

print("\n--- FINAL DISCOUNT VALIDATION ---")
print("Total records:", len(sales))
print("Missing discount values:", missing)
print("Discounts below zero:", below_zero)
print("Discounts above one:", above_one)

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
