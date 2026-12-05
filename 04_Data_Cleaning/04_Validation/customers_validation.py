
import csv
import re
from pathlib import Path
from collections import Counter

# Locate the CSV in the same folder as this script
file_path = (
    Path(__file__).parent.parent
    / "03_Cleaned_Datasets"
    / "customers"
    / "customers_cleaned.csv"
)

EXPECTED_COLUMNS = [
    "customer_id",
    "customer_name",
    "phone",
    "email",
    "city",
    "province"
]

EXPECTED_CITIES = {
    "Fourways": 189,
    "Roodepoort": 185,
    "Soweto": 175,
    "Midrand": 174,
    "Sandton": 170,
    "Randburg": 158,
    "Johannesburg": 149
}

def report(label, result, expected=None):
    status = "PASS" if expected is None or result == expected else "CHECK"
    print(f"{status}: {label}: {result}")

# Read the CSV
with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    columns = reader.fieldnames or []
    rows = list(reader)

print("\nMETROMART CUSTOMER DATA VALIDATION")
print("=" * 40)

# 1. Structure
report("Column headers", columns == EXPECTED_COLUMNS, True)
report("Total records", len(rows), 1200)
report("Total columns", len(columns), 6)

if columns != EXPECTED_COLUMNS:
    raise ValueError("Column headers do not match. Check the CSV structure.")


# 2. Customer ID validation
# Check for missing IDs, duplicate IDs and basic ID consistency.
ids = [row["customer_id"].strip() for row in rows]

missing_ids = sum(not value for value in ids)

populated_ids = [value for value in ids if value]
duplicate_ids = len(populated_ids) - len(set(populated_ids))

report("Missing customer IDs", missing_ids, 0)
report("Duplicate customer IDs", duplicate_ids, 0)


# 3. Dataset structure validation
# Confirm that the exported dataset contains the expected number of records and columns.
report("Total records", len(rows), 1200)
report("Total columns", len(columns), 6)


# 3. Email validation
emails = [row["email"].strip() for row in rows]
populated_emails = [email for email in emails if email]

duplicate_emails = (
    len(populated_emails) -
    len(set(email.lower() for email in populated_emails))
)
report("Duplicate emails", duplicate_emails, 0)

email_whitespace = sum(
    bool(re.search(r"\s", row["email"]))
    for row in rows
)

email_pattern = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
)

invalid_emails = sum(
    bool(email) and not email_pattern.fullmatch(email)
    for email in emails
)

report("Duplicate emails", duplicate_emails, 0)
report("Emails containing whitespace", email_whitespace, 0)
report("Invalid basic email formats", invalid_emails, 0)

# 4. Phone validation
phones = [row["phone"].strip() for row in rows]

missing_phones = sum(not phone for phone in phones)

invalid_phones = sum(
    bool(phone) and not re.fullmatch(r"0\d{9}", phone)
    for phone in phones
)

report("Missing phone numbers", missing_phones, 25)
report("Invalid populated phone numbers", invalid_phones, 0)

# 5. City validation
cities = Counter(row["city"].strip() for row in rows)

report("Distinct city names", len(cities), 7)
report("Missing city values", cities.get("", 0), 0)

for city, expected_count in EXPECTED_CITIES.items():
    report(f"{city} records", cities.get(city, 0), expected_count)

unexpected_cities = set(cities) - set(EXPECTED_CITIES) - {""}
report("Unexpected city labels", len(unexpected_cities), 0)

# 6. Province validation
province_issues = sum(
    row["province"].strip() != "Gauteng"
    for row in rows
)

report("Province values other than Gauteng", province_issues, 0)

print("=" * 40)
print("VALIDATION FINISHED")
print("No individual customer information was displayed.")

print("Please review the summary above for any issues that need to be addressed.!!!!!!!!!")