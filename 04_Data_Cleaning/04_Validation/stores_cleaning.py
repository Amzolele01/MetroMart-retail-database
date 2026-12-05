from pathlib import Path
import pandas as pd

cleaned_file = Path("04_Data_Cleaning/03_Cleaned_Datasets/stores/stores_cleaned.csv")
stores = pd.read_csv(cleaned_file)

# Apply approved standardisation corrections
city_corrections = (stores["city"] == "JHB").sum()
province_corrections = (
    stores["province"] != stores["province"].str.strip()
).sum()

stores["city"] = stores["city"].replace({"JHB": "Johannesburg"})
stores["province"] = stores["province"].str.strip()

stores.to_csv(cleaned_file, index=False)

print("--- STORES CLEANING SUMMARY ---")
print("Records:", len(stores))
print("City corrections:", city_corrections)
print("Province whitespace corrections:", province_corrections)
print("Cities:", stores["city"].unique().tolist())
print("Provinces:", stores["province"].unique().tolist())
print("Output:", cleaned_file)