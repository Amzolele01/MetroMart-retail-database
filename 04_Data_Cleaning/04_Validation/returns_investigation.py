
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. File paths
# --------------------------------------------------

raw = Path("01_Project_Discovery/00_Client_Source/01_RAW_DATA")

cleaned = Path("04_Data_Cleaning/03_Cleaned_Datasets")

validation = Path("04_Data_Cleaning/04_Validation")
validation.mkdir(parents=True, exist_ok=True)

returns = pd.read_csv(raw / "returns.csv")

sales = pd.read_csv(
    cleaned / "sales_2023_2025/sales_cleaned.csv"
)

customers = pd.read_csv(
    cleaned / "customers/customers_cleaned.csv"
)

products = pd.read_csv(
    cleaned / "products/products_cleaned.csv"
)

# --------------------------------------------------
# 2. Dataset overview
# --------------------------------------------------

print("\n--- RETURNS DATASET OVERVIEW ---")
print("Records:", len(returns))
print("Columns:", len(returns.columns))
print("Column names:", returns.columns.tolist())

# --------------------------------------------------
# 3. Structural quality checks
# --------------------------------------------------

print("\n--- STRUCTURAL CHECKS ---")

print("Missing values:", returns.isnull().sum().sum())
print("Duplicate return IDs:", returns["return_id"].duplicated().sum())
print("Duplicate return IDs by value:")
print(returns.loc[
    returns["return_id"].duplicated(keep=False), "return_id"
].tolist())

# --------------------------------------------------
# 4. Date and quantity checks
# --------------------------------------------------

returns["return_date"] = pd.to_datetime(
    returns["return_date"], errors="coerce"
)

returns["quantity_returned"] = pd.to_numeric(
    returns["quantity_returned"], errors="coerce"
)

print("\n--- DATE AND QUANTITY CHECKS ---")
print("Invalid dates:", returns["return_date"].isna().sum())
print("Invalid quantities:", returns["quantity_returned"].isna().sum())
print("Zero quantities:", (returns["quantity_returned"] == 0).sum())
print("Negative quantities:", (returns["quantity_returned"] < 0).sum())

print("\nQuantity distribution:")
print(returns["quantity_returned"].value_counts().sort_index())

print("\nReturn date range:")
print(returns["return_date"].min(), "to", returns["return_date"].max())

# --------------------------------------------------
# 5. Reference integrity
# --------------------------------------------------

print("\n--- REFERENCE INTEGRITY ---")

sales["transaction_date"] = pd.to_datetime(
    sales["transaction_date"], errors="coerce"
)

for column in ["transaction_id", "customer_id", "product_id"]:
    returns[column] = returns[column].astype("string").str.strip()

for column in ["transaction_id", "customer_id", "product_id"]:
    sales[column] = sales[column].astype("string").str.strip()

customer_ids = set(customers["customer_id"].astype("string").str.strip())
product_ids = set(products["product_id"].astype("string").str.strip())
transaction_ids = set(sales["transaction_id"])

print("Unmatched transactions:", (~returns["transaction_id"].isin(transaction_ids)).sum())
print("Unmatched customers:", (~returns["customer_id"].isin(customer_ids)).sum())
print("Unmatched products:", (~returns["product_id"].isin(product_ids)).sum())

# --------------------------------------------------
# 6. Compare Returns against original Sales
# --------------------------------------------------

sales_comparison = returns.merge(
    sales[
        ["transaction_id", "customer_id", "product_id",
         "quantity", "transaction_date"]
    ],
    on="transaction_id",
    how="left",
    suffixes=("_return", "_sale"),
    indicator=True
)

sales_comparison["customer_match"] = (
    sales_comparison["customer_id_return"]
    == sales_comparison["customer_id_sale"]
)

sales_comparison["product_match"] = (
    sales_comparison["product_id_return"]
    == sales_comparison["product_id_sale"]
)

sales_comparison["quantity_exceeds_sale"] = (
    sales_comparison["quantity_returned"]
    > sales_comparison["quantity"]
)

sales_comparison["return_before_sale"] = (
    sales_comparison["return_date"]
    < sales_comparison["transaction_date"]
)

print("\n--- SALES COMPARISON ---")
print("Transactions without matching sales:", (sales_comparison["_merge"] != "both").sum())
print("Customer mismatches:", (~sales_comparison["customer_match"]).sum())
print("Product mismatches:", (~sales_comparison["product_match"]).sum())
print("Returned quantity exceeds sale:", sales_comparison["quantity_exceeds_sale"].sum())
print("Returns before sale date:", sales_comparison["return_before_sale"].sum())

# --------------------------------------------------
# 7. Return quantity exceptions
# --------------------------------------------------

quantity_exceptions = sales_comparison[
    sales_comparison["quantity_exceeds_sale"]
].copy()

quantity_exceptions.to_csv(
    validation / "returns_quantity_exceptions.csv",
    index=False
)


# --------------------------------------------------
# 7.1. Investigate cumulative returned quantities
# --------------------------------------------------

print("\n--- QUANTITY EXCEPTION DIAGNOSTICS ---")

print("Exceptions involving negative sale quantities:",
      (quantity_exceptions["quantity"] < 0).sum())

print("Exceptions involving positive sale quantities:",
      (quantity_exceptions["quantity"] > 0).sum())

# Combine multiple return records belonging to the same sale line
returns_aggregated = returns.groupby(
    ["transaction_id", "product_id"],
    as_index=False
).agg(
    total_quantity_returned=("quantity_returned", "sum"),
    return_records=("return_id", "count")
)

aggregate_comparison = returns_aggregated.merge(
    sales[["transaction_id", "product_id", "quantity"]],
    on=["transaction_id", "product_id"],
    how="left"
)

aggregate_comparison["quantity_exceeds_sale"] = (
    aggregate_comparison["total_quantity_returned"]
    > aggregate_comparison["quantity"]
)

aggregate_exceptions = aggregate_comparison[
    aggregate_comparison["quantity_exceeds_sale"]
].copy()

print("Unique sale lines with returns:", len(aggregate_comparison))
print("Sale lines exceeding original quantity:", len(aggregate_exceptions))
print("Exceptions involving negative sale quantities:",
      (aggregate_exceptions["quantity"] < 0).sum())

aggregate_exceptions.to_csv(
    validation / "returns_aggregate_quantity_exceptions.csv",
    index=False
)

print("Aggregate quantity evidence saved.")

# --------------------------------------------------
# 7.2. Detailed review of quantity exceptions
# --------------------------------------------------

exception_details = returns.merge(
    aggregate_exceptions[
        [
            "transaction_id",
            "product_id",
            "quantity",
            "total_quantity_returned"
        ]
    ],
    on=["transaction_id", "product_id"],
    how="inner"
)

print("\n--- DETAILED QUANTITY EXCEPTIONS ---")

print(
    exception_details[
        [
            "return_id",
            "transaction_id",
            "product_id",
            "quantity_returned",
            "total_quantity_returned",
            "quantity",
            "return_date",
            "reason"
        ]
    ].to_string(index=False)
)

exception_details.to_csv(
    validation / "returns_quantity_exception_details.csv",
    index=False
)

# --------------------------------------------------
# 7.3. Investigate returns dated in 2026
# --------------------------------------------------

returns_2026 = sales_comparison[
    sales_comparison["return_date"].dt.year == 2026
].copy()

returns_2026["days_after_sale"] = (
    returns_2026["return_date"]
    - returns_2026["transaction_date"]
).dt.days

print("\n--- 2026 RETURNS INVESTIGATION ---")
print("Records:", len(returns_2026))

print(
    returns_2026[
        [
            "return_id",
            "transaction_id",
            "transaction_date",
            "return_date",
            "days_after_sale",
            "quantity_returned",
            "reason"
        ]
    ].to_string(index=False)
)

print("\nDays between sale and return:")
print(returns_2026["days_after_sale"].describe())

returns_2026.to_csv(
    validation / "returns_2026_investigation.csv",
    index=False
)

# --------------------------------------------------
# 8. Return date exceptions
# --------------------------------------------------

date_exceptions = sales_comparison[
    sales_comparison["return_before_sale"]
].copy()

date_exceptions.to_csv(
    validation / "returns_date_exceptions.csv",
    index=False
)

# --------------------------------------------------
# 9. Final investigation summary
# --------------------------------------------------

print("\n--- FINAL INVESTIGATION SUMMARY ---")
print("Total Returns records:", len(returns))
print("Quantity exceptions:", len(quantity_exceptions))
print("Date exceptions:", len(date_exceptions))
print("Returns dated in 2026:", (returns["return_date"].dt.year == 2026).sum())

print("\nEvidence reports saved in:", validation)
print("\nReturns investigation completed.")


# --------------------------------------------------
# 10. Return reason and duplicate record profiling
# --------------------------------------------------

print("\n--- RETURN REASON DISTRIBUTION ---")
print(returns["reason"].value_counts(dropna=False))

print("\nUnique return reasons:")
print(sorted(returns["reason"].dropna().unique()))

print("\nLeading/trailing whitespace:",
      returns["reason"].ne(returns["reason"].str.strip()).sum())

print("\nExact duplicate records:",
      returns.duplicated().sum())
