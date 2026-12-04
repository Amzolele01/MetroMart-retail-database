
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. File paths and expected dataset values
# --------------------------------------------------

# Locate the project root from the Validation folder.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Locate the cleaned employee CSV in the Cleaned Datasets folder.
CLEANED_FILE = (
    PROJECT_ROOT
    / "04_Data_Cleaning"
    / "03_Cleaned_Datasets"
    / "employees"
    / "employees_cleaned.csv"
)

EXPECTED_HEADERS = [
    "employee_id",
    "employee_name",
    "store_id",
    "role"
]

EXPECTED_RECORDS = 60

EXPECTED_EMPLOYEE_IDS = {
    f"E{i:03d}" for i in range(1, 61)
}

EXPECTED_STORES = {
    "S001": 5,
    "S002": 9,
    "S003": 12,
    "S004": 20,
    "S005": 14
}

EXPECTED_ROLES = {
    "Cashier": 18,
    "Sales Assistant": 17,
    "Store Manager": 12,
    "Store Supervisor": 13
}


# --------------------------------------------------
# 2. Validation reporting function
# --------------------------------------------------

# Display consistent PASS and FAIL results for each check.
validation_results = []

def report(label, actual, expected):
    passed = actual == expected
    status = "PASS" if passed else "FAIL"

    print(f"{status}: {label}: {actual} (Expected: {expected})")

    validation_results.append(passed)


# --------------------------------------------------
# 3. Locate the original employee dataset
# --------------------------------------------------

# Find the preserved source file without assuming its
# exact folder location. Exclude the Phase 4 working files.
original_candidates = [
    path
    for path in PROJECT_ROOT.rglob("employees.csv")
    if ".git" not in path.parts
    and "04_Data_Cleaning" not in path.parts
]

report(
    "Original source file found",
    len(original_candidates),
    1
)

# --------------------------------------------------
# 4. Load the cleaned dataset
# --------------------------------------------------

if not CLEANED_FILE.exists():
    raise FileNotFoundError(
        f"Cleaned employee dataset not found: {CLEANED_FILE}"
    )

employees = pd.read_csv(
    CLEANED_FILE,
    dtype=str,
    keep_default_na=False
)

# --------------------------------------------------
# 5. Dataset structure validation
# --------------------------------------------------

report(
    "Column headers and order",
    list(employees.columns),
    EXPECTED_HEADERS
)

report(
    "Total records",
    len(employees),
    EXPECTED_RECORDS
)

report(
    "Total columns",
    len(employees.columns),
    len(EXPECTED_HEADERS)
)

# --------------------------------------------------
# 6. Missing value validation
# --------------------------------------------------

# Check for blank or whitespace-only values in every column.
for column in EXPECTED_HEADERS:
    missing_count = employees[column].str.strip().eq("").sum()

    report(
        f"Missing values in {column}",
        int(missing_count),
        0
    )

# --------------------------------------------------
# 7. Employee ID validation
# --------------------------------------------------

report(
    "Unique employee IDs",
    int(employees["employee_id"].nunique()),
    EXPECTED_RECORDS
)

report(
    "Duplicate employee IDs",
    int(employees["employee_id"].duplicated().sum()),
    0
)

report(
    "Invalid employee ID formats",
    int(
        (~employees["employee_id"].str.fullmatch(r"E[0-9]{3}")).sum()
    ),
    0
)

actual_ids = set(employees["employee_id"])

report(
    "Missing IDs in E001-E060 sequence",
    len(EXPECTED_EMPLOYEE_IDS - actual_ids),
    0
)

# --------------------------------------------------
# 8. Employee name validation
# --------------------------------------------------

report(
    "Distinct employee names",
    int(employees["employee_name"].nunique()),
    50
)

# Repeated names are informational, not duplicate employees.
name_counts = employees["employee_name"].value_counts()

repeated_name_groups = int((name_counts > 1).sum())

report(
    "Repeated employee name groups",
    repeated_name_groups,
    9
)

report(
    "Names with leading or trailing spaces",
    int(
        (
            employees["employee_name"]
            != employees["employee_name"].str.strip()
        ).sum()
    ),
    0
)

report(
    "Names with capitalization inconsistencies",
    int(
        (
            employees["employee_name"]
            != employees["employee_name"].str.title()
        ).sum()
    ),
    0
)

# --------------------------------------------------
# 9. Store assignment validation
# --------------------------------------------------

report(
    "Distinct store references",
    int(employees["store_id"].nunique()),
    len(EXPECTED_STORES)
)

store_counts = employees["store_id"].value_counts().to_dict()

report(
    "Employee distribution across stores",
    store_counts,
    EXPECTED_STORES
)

report(
    "Invalid store references",
    int((~employees["store_id"].isin(EXPECTED_STORES)).sum()),
    0
)

# --------------------------------------------------
# 10. Employee role validation
# --------------------------------------------------

role_counts = employees["role"].value_counts().to_dict()

report(
    "Distinct employee roles",
    int(employees["role"].nunique()),
    len(EXPECTED_ROLES)
)

report(
    "Employee distribution across roles",
    role_counts,
    EXPECTED_ROLES
)

# --------------------------------------------------
# 11. Formatting and duplicate record validation
# --------------------------------------------------

for column in EXPECTED_HEADERS:
    invalid_spaces = int(
        (
            employees[column]
            != employees[column].str.strip()
        ).sum()
    )

    report(
        f"Leading/trailing spaces in {column}",
        invalid_spaces,
        0
    )

report(
    "Complete duplicate records",
    int(employees.duplicated().sum()),
    0
)

# --------------------------------------------------
# 12. Compare original and cleaned datasets
# --------------------------------------------------

# Verify that the cleaned export preserves every original
# value, column and record order.
if len(original_candidates) == 1:
    original = pd.read_csv(
        original_candidates[0],
        dtype=str,
        keep_default_na=False
    )

    report(
        "Original and cleaned datasets are identical",
        bool(original.equals(employees)),
        True
    )
else:
    report(
        "Original and cleaned datasets are identical",
        False,
        True
    )

# --------------------------------------------------
# 13. Final validation summary
# --------------------------------------------------

passed_checks = sum(validation_results)
total_checks = len(validation_results)
failed_checks = total_checks - passed_checks

print("\n----------------------------------------")
print("EMPLOYEE DATA VALIDATION SUMMARY")
print("----------------------------------------")

print(f"Total checks: {total_checks}")
print(f"Passed checks: {passed_checks}")
print(f"Failed checks: {failed_checks}")

if failed_checks == 0:
    print("\nVALIDATION FINISHED: ALL CHECKS PASSED")
else:
    print("\nVALIDATION FINISHED: SOME CHECKS FAILED")

print("----------------------------------------")
