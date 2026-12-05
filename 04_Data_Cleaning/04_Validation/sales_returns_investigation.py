from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parents[2]

SALES_FILE = PROJECT / "04_Data_Cleaning/04_Validation/sales_negative_quantities.csv"
RETURNS_FILE = PROJECT / "01_Project_Discovery/00_Client_Source/01_RAW_DATA/returns.csv"

sales = pd.read_csv(SALES_FILE, dtype=str)
returns = pd.read_csv(RETURNS_FILE, dtype=str)

print("\n--- RETURNS DATASET STRUCTURE ---")
print("Records:", len(returns))
print("Columns:", returns.columns.tolist())
print("\nFirst 5 records:")
print(returns.head().to_string(index=False))

print("\n--- NEGATIVE SALES TRANSACTION IDs ---")
print(sales["transaction_id"].to_string(index=False))
