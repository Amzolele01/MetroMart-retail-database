
from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_cleaned_discount_corrected.csv"
OUTPUT_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_cleaned_ids_standardised.csv"

sales = pd.read_csv(INPUT_FILE, dtype=str)

# Standardise reference ID formatting
id_columns = ["customer_id", "product_id", "store_id"]

print("\n--- ID STANDARDISATION ---")

for column in id_columns:
    before = sales[column].copy()
    sales[column] = sales[column].str.strip()
    changed = (before != sales[column]).sum()

    print(f"{column}: {changed} values standardised")

# Validate the standardised IDs
assert sales[id_columns].notna().all().all()
assert sales["transaction_id"].is_unique

sales.to_csv(OUTPUT_FILE, index=False)

print("\nRecords:", len(sales))
print("Output:", OUTPUT_FILE)
print("ID standardisation completed.")
