
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. File paths
# --------------------------------------------------

PROJECT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT / "01_Project_Discovery/00_Client_Source/01_RAW_DATA/sales_2023_2025.csv"
OUTPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_cleaned_date_standardised.csv"

EXPECTED_COLUMNS = [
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

# --------------------------------------------------
# 2. Load original Sales dataset
# --------------------------------------------------

sales = pd.read_csv(INPUT_FILE, dtype=str, low_memory=False)

if sales.columns.tolist() != EXPECTED_COLUMNS:
    raise ValueError("Original Sales dataset has unexpected columns.")

# --------------------------------------------------
# 3. Standardise alternative date formats
# --------------------------------------------------

date_values = sales["transaction_date"].str.strip()

mask = date_values.str.fullmatch(
    r"\d{2}/\d{2}/\d{4} \d{2}:\d{2}",
    na=False
)

if mask.sum() != 150:
    raise ValueError(f"Expected 150 dates, found {mask.sum()}.")

parsed_dates = pd.to_datetime(
    date_values[mask],
    format="%d/%m/%Y %H:%M",
    errors="raise"
)

sales.loc[mask, "transaction_date"] = (
    parsed_dates.dt.strftime("%Y-%m-%d %H:%M:%S")
)

# --------------------------------------------------
# 4. Validate structure and export
# --------------------------------------------------

if sales.columns.tolist() != EXPECTED_COLUMNS:
    raise ValueError("Unexpected columns detected.")

if len(sales) != 100000:
    raise ValueError("Unexpected Sales record count.")

sales.to_csv(OUTPUT_FILE, index=False)

print("\n--- REPAIRED SALES DATASET ---")
print("Records:", len(sales))
print("Columns:", len(sales.columns))
print("Dates converted:", mask.sum())
print("Output:", OUTPUT_FILE)
