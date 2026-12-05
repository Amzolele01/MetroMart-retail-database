
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. Locate and load the original Sales dataset
# --------------------------------------------------

PROJECT = Path(__file__).resolve().parents[2]
RAW = PROJECT / "01_Project_Discovery/00_Client_Source/01_RAW_DATA"

sales_file = RAW / "sales_2023_2025.csv"

sales = pd.read_csv(sales_file, dtype=str)

# --------------------------------------------------
# 2. Dataset structure and completeness
# --------------------------------------------------

print("\n--- SALES DATASET OVERVIEW ---")
print("Total records:", len(sales))
print("Total columns:", len(sales.columns))
print("Column names:", sales.columns.tolist())
print("Missing values:", sales.isna().sum().sum())

print("\nMissing values per column:")
print(sales.isna().sum().to_string())

# --------------------------------------------------
# 3. Identifier integrity
# --------------------------------------------------

print("\n--- IDENTIFIER CHECKS ---")

for column in [
    "transaction_id",
    "customer_id",
    "store_id",
    "employee_id",
    "product_id"
]:
    print(
        f"{column}:",
        "Missing =", sales[column].isna().sum(),
        "| Duplicates =", sales[column].duplicated().sum(),
        "| Unique =", sales[column].nunique()
    )

# --------------------------------------------------
# 4. Numeric field investigation
# --------------------------------------------------

print("\n--- NUMERIC FIELD CHECKS ---")

numeric_columns = [
    "quantity",
    "unit_price",
    "discount_pct",
    "total_amount"
]

for column in numeric_columns:
    values = pd.to_numeric(sales[column], errors="coerce")

    print(f"\n{column}")
    print("Invalid numeric values:", values.isna().sum())
    print("Negative values:", (values < 0).sum())
    print("Zero values:", (values == 0).sum())
    print("Minimum:", values.min())
    print("Maximum:", values.max())


# --------------------------------------------------
# 5. Inspect transactions with negative quantities
# --------------------------------------------------

sales["quantity_numeric"] = pd.to_numeric(
    sales["quantity"],
    errors="coerce"
)

negative_quantity = sales[
    sales["quantity_numeric"] < 0
]

print("\n--- NEGATIVE QUANTITY RECORDS ---")
print("Total negative quantity records:", len(negative_quantity))

print(
    negative_quantity[
        [
            "transaction_id",
            "transaction_date",
            "customer_id",
            "product_id",
            "quantity",
            "unit_price",
            "discount_pct",
            "total_amount"
        ]
    ].to_string(index=False)
)


# --------------------------------------------------
# 6. Compare recorded totals against calculated totals
# --------------------------------------------------

sales["quantity_numeric"] = pd.to_numeric(sales["quantity"])
sales["unit_price_numeric"] = pd.to_numeric(sales["unit_price"])
sales["discount_numeric"] = pd.to_numeric(sales["discount_pct"])
sales["total_numeric"] = pd.to_numeric(sales["total_amount"])

sales["expected_total"] = (
    sales["quantity_numeric"]
    * sales["unit_price_numeric"]
    * (1 - sales["discount_numeric"])
)

sales["calculation_difference"] = (
    sales["total_numeric"] - sales["expected_total"]
).round(2)

print("\n--- NEGATIVE QUANTITY CALCULATION CHECK ---")

print(
    sales.loc[
        sales["quantity_numeric"] < 0,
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

# --------------------------------------------------
# 7. Inspect suspicious discounts
# --------------------------------------------------

print("\n--- SUSPICIOUS DISCOUNT RECORDS ---")

discount_issues = sales[
    (sales["discount_numeric"] < 0)
    | (sales["discount_numeric"] > 1)
]

print("Suspicious discount records:", len(discount_issues))

print(
    discount_issues[
        [
            "transaction_id",
            "transaction_date",
            "product_id",
            "quantity",
            "unit_price",
            "discount_pct",
            "total_amount"
        ]
    ].to_string(index=False)
)

# --------------------------------------------------
# 8. Inspect invalid transaction dates
# --------------------------------------------------

print("\n--- INVALID TRANSACTION DATES ---")

sales["parsed_date"] = pd.to_datetime(
    sales["transaction_date"],
    errors="coerce"
)

invalid_dates = sales[sales["parsed_date"].isna()]

print("Invalid date records:", len(invalid_dates))

print(
    invalid_dates[
        ["transaction_id", "transaction_date"]
    ].to_string(index=False)
)

# --------------------------------------------------
# 9. Check reference integrity against cleaned datasets
# --------------------------------------------------

CLEANED = PROJECT / "04_Data_Cleaning/03_Cleaned_Datasets"

reference_files = {
    "customer_id": (
        CLEANED / "customers/customers_cleaned.csv",
        "customer_id"
    ),
    "product_id": (
        CLEANED / "products/products_cleaned.csv",
        "product_id"
    ),
    "employee_id": (
        CLEANED / "employees/employees_cleaned.csv",
        "employee_id"
    ),
    "store_id": (
        RAW / "stores.csv",
        "store_code"
    )
}

print("\n--- REFERENCE INTEGRITY CHECKS ---")

for sales_column, (file_path, reference_column) in reference_files.items():

    reference = pd.read_csv(file_path, dtype=str)

    valid_ids = set(
        reference[reference_column].dropna().str.strip()
    )

    sales_ids = sales[sales_column].astype(str).str.strip()

    invalid_records = sales[~sales_ids.isin(valid_ids)]

    print(f"\n{sales_column}")
    print("Invalid references:", len(invalid_records))
    print("Unique invalid IDs:", invalid_records[sales_column].nunique())

    if len(invalid_records) > 0:
        print(
            "Invalid ID values:",
            invalid_records[sales_column].drop_duplicates().tolist()
        )

# --------------------------------------------------
# 10. Investigate transaction calculation consistency
# --------------------------------------------------
print("00000000000000000111100000")
sales["expected_total"] = (
    sales["quantity_numeric"]
    * sales["unit_price_numeric"]
    * (1 - sales["discount_numeric"])
)

sales["calculation_difference"] = (
    sales["total_numeric"] - sales["expected_total"]
).round(2)

calculation_issues = sales[
    sales["calculation_difference"].abs() > 0.01
]

print("\n--- TRANSACTION CALCULATION INVESTIGATION ---")
print("Total calculation mismatches:", len(calculation_issues))

print(
    calculation_issues[
        [
            "transaction_id",
            "quantity",
            "unit_price",
            "discount_pct",
            "total_amount",
            "expected_total",
            "calculation_difference"
        ]
    ].head(30).to_string(index=False)
)
# --------------------------------------------------
# 11. Summarise unusual quantity and discount values
# --------------------------------------------------

print("\n--- QUANTITY VALUE DISTRIBUTION ---")
print(sales["quantity_numeric"].value_counts().sort_index())

print("\n--- DISCOUNT VALUE DISTRIBUTION ---")
print(sales["discount_numeric"].value_counts().sort_index())

# --------------------------------------------------
# 12. Export non-standard transaction dates
# --------------------------------------------------

date_values = sales["transaction_date"].astype("string").str.strip()

non_standard_dates = sales[
    date_values.str.fullmatch(
        r"\d{2}/\d{2}/\d{4} \d{2}:\d{2}",
        na=False
    )
].copy()

date_report = non_standard_dates[
    ["transaction_id", "transaction_date"]
].copy()

date_report["detected_format"] = "DD/MM/YYYY HH:MM"

report_path = PROJECT / "04_Data_Cleaning/04_Validation/sales_nonstandard_dates.csv"

date_report.to_csv(report_path, index=False)

print("\n--- NON-STANDARD DATE REPORT ---")
print("Records identified:", len(date_report))
print("Report saved to:", report_path)