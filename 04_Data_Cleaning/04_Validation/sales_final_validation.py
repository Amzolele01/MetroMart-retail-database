
from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parents[2]

# --------------------------------------------------
# 1. Load the Sales and reference datasets
# --------------------------------------------------

sales_file = PROJECT / "04_Data_Cleaning/04_Validation/sales_cleaned_ids_standardised.csv"

customers_file = PROJECT / "04_Data_Cleaning/03_Cleaned_Datasets/customers/customers_cleaned.csv"
employees_file = PROJECT / "04_Data_Cleaning/03_Cleaned_Datasets/employees/employees_cleaned.csv"
products_file = PROJECT / "04_Data_Cleaning/03_Cleaned_Datasets/products/products_cleaned.csv"
stores_file = PROJECT / "01_Project_Discovery/00_Client_Source/01_RAW_DATA/stores.csv"

sales = pd.read_csv(sales_file, dtype=str)
customers = pd.read_csv(customers_file, dtype=str)
employees = pd.read_csv(employees_file, dtype=str)
products = pd.read_csv(products_file, dtype=str)
stores = pd.read_csv(stores_file, dtype=str)

# --------------------------------------------------
# 2. Check dataset structure and record integrity
# --------------------------------------------------

expected_columns = [
    "transaction_id",
    "transaction_date",
    "customer_id",
    "store_id",
    "employee_id",
    "product_id",
    "quantity",
    "unit_price",
    "discount_pct",
    "total_amount"
]

print("\n--- SALES STRUCTURE VALIDATION ---")
print("Total records:", len(sales))
print("Total columns:", len(sales.columns))
print("Expected columns:", sales.columns.tolist() == expected_columns)
print("Correct record count:", len(sales) == 100000)
print("Duplicate transaction IDs:", sales["transaction_id"].duplicated().sum())
print("Missing values:", sales.isna().sum().sum())

# --------------------------------------------------
# 3. Diagnose reference integrity
# --------------------------------------------------

checks = {
    "Customers": (sales["customer_id"], set(customers["customer_id"])),
    "Employees": (sales["employee_id"], set(employees["employee_id"])),
    "Products": (sales["product_id"], set(products["product_id"])),
    "Stores": (sales["store_id"], set(stores["store_code"]))
}

print("\n--- REFERENCE INTEGRITY DIAGNOSTICS ---")

for label, (sales_ids, reference_ids) in checks.items():
    unmatched = sales_ids[~sales_ids.isin(reference_ids)]

    print(f"\n{label}")
    print("Unmatched records:", len(unmatched))
    print("Distinct unmatched IDs:", unmatched.nunique())
    print("Unmatched ID examples:")
    print(unmatched.value_counts().head(10).to_string())
# --------------------------------------------------
# 4. Check transaction dates
# --------------------------------------------------

dates = pd.to_datetime(
    sales["transaction_date"],
    format="%Y-%m-%d %H:%M:%S",
    errors="coerce"
)

print("\n--- DATE VALIDATION ---")
print("Invalid dates:", dates.isna().sum())

# --------------------------------------------------
# 5. Overall validation summary
# --------------------------------------------------

all_references_valid = all(
    sales_ids.isin(reference_ids).all()
    for sales_ids, reference_ids in checks.values()
)

passed = (
    len(sales) == 100000
    and sales.columns.tolist() == expected_columns
    and sales["transaction_id"].nunique() == 100000
    and sales.isna().sum().sum() == 0
    and all_references_valid
    and dates.notna().all()
)

print("\n--- FINAL VALIDATION STATUS ---")

if passed:
    print("All final integrity checks passed.")
else:
    print("Some checks failed. Review the results above.")


# --------------------------------------------------
# 6. Check whether unmatched IDs contain extra spaces
# --------------------------------------------------

print("\n--- WHITESPACE DIAGNOSTICS ---")

references = {
    "Customers": (sales["customer_id"], customers["customer_id"]),
    "Products": (sales["product_id"], products["product_id"]),
    "Stores": (sales["store_id"], stores["store_code"])
}

for label, (sales_ids, reference_ids) in references.items():
    reference_set = set(reference_ids)

    unmatched = sales_ids[~sales_ids.isin(reference_set)]

    stripped_reference = set(reference_ids.str.strip())
    stripped_unmatched = unmatched.str.strip()

    print(f"\n{label}")
    print("Unmatched before trimming:", len(unmatched))
    print(
        "Unmatched after trimming:",
        (~stripped_unmatched.isin(stripped_reference)).sum()
    )
    print("Examples with original formatting:")
    print([repr(value) for value in unmatched.drop_duplicates().head(10)])
    