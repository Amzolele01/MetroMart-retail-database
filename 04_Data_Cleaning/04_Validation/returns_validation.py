
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. File paths and dataset loading
# --------------------------------------------------

raw = Path("01_Project_Discovery/00_Client_Source/01_RAW_DATA")
cleaned = Path("04_Data_Cleaning/03_Cleaned_Datasets/returns")
validation = Path("04_Data_Cleaning/04_Validation")

original = pd.read_csv(raw / "returns.csv")
returns = pd.read_csv(cleaned / "returns_cleaned.csv")

sales = pd.read_csv(
    Path("04_Data_Cleaning/03_Cleaned_Datasets/sales_2023_2025")
    / "sales_cleaned.csv"
)

# --------------------------------------------------
# 2. Structure and record preservation
# --------------------------------------------------

print("\n--- RETURNS VALIDATION OVERVIEW ---")

print("Original records:", len(original))
print("Cleaned records:", len(returns))
print("Original columns:", len(original.columns))
print("Cleaned columns:", len(returns.columns))

print("\n--- RECORD PRESERVATION ---")

print("Same columns:", original.columns.tolist() == returns.columns.tolist())
print("Same record count:", len(original) == len(returns))
same_original_records = original.equals(returns)

# --------------------------------------------------
# 3. Completeness and duplicate checks
# --------------------------------------------------

print("\n--- COMPLETENESS AND DUPLICATES ---")

print("Missing values:", returns.isnull().sum().sum())
print("Duplicate return IDs:", returns["return_id"].duplicated().sum())
print("Exact duplicate rows:", returns.duplicated().sum())

# --------------------------------------------------
# 4. Date and quantity validation
# --------------------------------------------------

returns["return_date"] = pd.to_datetime(
    returns["return_date"], errors="coerce"
)

returns["quantity_returned"] = pd.to_numeric(
    returns["quantity_returned"], errors="coerce"
)

print("\n--- DATE AND QUANTITY VALIDATION ---")

print("Invalid dates:", returns["return_date"].isna().sum())
print("Invalid quantities:", returns["quantity_returned"].isna().sum())
print("Zero quantities:", (returns["quantity_returned"] == 0).sum())
print("Negative quantities:", (returns["quantity_returned"] < 0).sum())

# --------------------------------------------------
# 5. Reference integrity validation
# --------------------------------------------------

for column in ["transaction_id", "customer_id", "product_id"]:
    returns[column] = returns[column].astype("string").str.strip()
    sales[column] = sales[column].astype("string").str.strip()

print("\n--- REFERENCE INTEGRITY ---")

print(
    "Unmatched transactions:",
    (~returns["transaction_id"].isin(sales["transaction_id"])).sum()
)

print(
    "Unmatched customers:",
    (~returns["customer_id"].isin(
        set(sales["customer_id"])
    )).sum()
)

print(
    "Unmatched products:",
    (~returns["product_id"].isin(
        set(sales["product_id"])
    )).sum()
)

# --------------------------------------------------
# 6. Sales quantity comparison
# --------------------------------------------------

comparison = returns.merge(
    sales[
        ["transaction_id", "product_id", "quantity"]
    ],
    on=["transaction_id", "product_id"],
    how="left"
)

comparison["quantity_exceeds_sale"] = (
    comparison["quantity_returned"] > comparison["quantity"]
)

quantity_exceptions = comparison[
    comparison["quantity_exceeds_sale"]
]

print("\n--- QUANTITY EXCEPTION VALIDATION ---")

print("Quantity exceptions:", len(quantity_exceptions))
print(
    "Exceptions involving negative sales quantities:",
    (quantity_exceptions["quantity"] < 0).sum()
)
print(
    "Exceptions involving positive sales quantities:",
    (quantity_exceptions["quantity"] > 0).sum()
)

# --------------------------------------------------
# 7. Final validation result
# --------------------------------------------------

checks = {
    "Same record count": len(original) == len(returns),
    "Same original records": same_original_records,
    "No missing values": returns.isnull().sum().sum() == 0,
    "No duplicate return IDs": returns["return_id"].duplicated().sum() == 0,
    "No exact duplicate rows": returns.duplicated().sum() == 0,
    "No invalid dates": returns["return_date"].isna().sum() == 0,
    "No invalid quantities": returns["quantity_returned"].isna().sum() == 0,
    "No zero quantities": (returns["quantity_returned"] == 0).sum() == 0,
    "No negative returned quantities": (returns["quantity_returned"] < 0).sum() == 0,
    "Nine quantity exceptions retained": len(quantity_exceptions) == 9,
}

print("\n--- FINAL VALIDATION CHECKS ---")

for name, passed in checks.items():
    print(f"{name}: {'PASS' if passed else 'FAIL'}")

print("\nChecks passed:", sum(checks.values()), "/", len(checks))

if all(checks.values()):
    print("\nAll final validation checks passed.")
else:
    print("\nSome validation checks failed. Further investigation is required.")
