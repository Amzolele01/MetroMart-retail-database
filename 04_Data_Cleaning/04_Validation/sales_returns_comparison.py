from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. File paths
# --------------------------------------------------

PROJECT = Path(__file__).resolve().parents[2]

SALES_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_negative_quantities.csv"
RETURNS_FILE = PROJECT / "01_Project_Discovery/00_Client_Source/01_RAW_DATA/returns.csv"
OUTPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_returns_comparison.csv"

# --------------------------------------------------
# 2. Load datasets
# --------------------------------------------------

sales = pd.read_csv(SALES_FILE, dtype=str)
returns = pd.read_csv(RETURNS_FILE, dtype=str)

sales["quantity"] = pd.to_numeric(sales["quantity"], errors="raise")
returns["quantity_returned"] = pd.to_numeric(
    returns["quantity_returned"],
    errors="raise"
)

# --------------------------------------------------
# 3. Aggregate Returns by matching identifiers
# --------------------------------------------------

returns_summary = (
    returns.groupby(
        ["transaction_id", "customer_id", "product_id"],
        as_index=False
    )
    .agg(
        return_records=("return_id", "count"),
        total_quantity_returned=("quantity_returned", "sum")
    )
)

# --------------------------------------------------
# 4. Compare negative Sales quantities with Returns
# --------------------------------------------------

comparison = sales.merge(
    returns_summary,
    on=["transaction_id", "customer_id", "product_id"],
    how="left"
)

comparison["return_records"] = comparison["return_records"].fillna(0).astype(int)
comparison["total_quantity_returned"] = comparison[
    "total_quantity_returned"
].fillna(0)

comparison["return_match"] = comparison["return_records"] > 0
comparison["quantity_matches"] = (
    comparison["quantity"].abs()
    == comparison["total_quantity_returned"]
)

# --------------------------------------------------
# 5. Export and summarise results
# --------------------------------------------------

comparison.to_csv(OUTPUT_FILE, index=False)

print("\n--- SALES AND RETURNS COMPARISON ---")
print("Negative Sales records:", len(comparison))
print("Matching Returns records:", comparison["return_match"].sum())
print("No matching Returns record:", (~comparison["return_match"]).sum())
print(
    "Matching returned quantities:",
    (
        comparison["return_match"]
        & comparison["quantity_matches"]
    ).sum()
)

print("\n--- COMPARISON DETAILS ---")
print(comparison.to_string(index=False))

print("\nReport saved to:", OUTPUT_FILE)
