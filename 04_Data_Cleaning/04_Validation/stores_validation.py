from pathlib import Path
import pandas as pd

raw_file = Path("01_Project_Discovery/00_Client_Source/01_RAW_DATA/stores.csv")
cleaned_file = Path("04_Data_Cleaning/03_Cleaned_Datasets/stores/stores_cleaned.csv")
reference_file = Path("01_Project_Discovery/00_Client_Source/02_REFERENCE_FILES/store_codes.csv")

raw = pd.read_csv(raw_file)
stores = pd.read_csv(cleaned_file)
reference = pd.read_csv(reference_file)

# Prepare expected results using only approved corrections
expected = raw.copy()
expected["city"] = expected["city"].replace({"JHB": "Johannesburg"})
expected["province"] = expected["province"].str.strip()

checks = {
    "Record count preserved": len(raw) == len(stores) == 5,
    "Column structure preserved": raw.columns.tolist() == stores.columns.tolist(),
    "Only approved corrections applied": expected.equals(stores),
    "No missing values": not stores.isnull().any().any(),
    "No duplicate store codes": stores["store_code"].is_unique,
    "No duplicate records": not stores.duplicated().any(),
    "All store codes match reference": set(stores["store_code"]) == set(reference["current_store_id"]),
    "All cities standardised": stores["city"].eq("Johannesburg").all(),
    "All provinces standardised": stores["province"].eq("Gauteng").all(),
    "Raw dataset remains unchanged": raw.equals(pd.read_csv(raw_file))
}

print("--- STORES VALIDATION RESULTS ---")

for check, passed in checks.items():
    print(f"{'PASS' if passed else 'FAIL'}: {check}")

print(f"\nTotal checks: {len(checks)}")
print(f"Passed: {sum(checks.values())}")
print(f"Failed: {len(checks) - sum(checks.values())}")

if not all(checks.values()):
    raise SystemExit("Validation failed. Review the checks above.")

print("\nAll stores validation checks passed.")