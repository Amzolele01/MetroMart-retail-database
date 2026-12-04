
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. File paths and expected dataset values
# --------------------------------------------------

# Locate the project root from the Validation folder.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Locate the original Excel source and cleaned CSV.
ORIGINAL_FILE = (
    PROJECT_ROOT
    / "01_Project_Discovery"
    / "00_Client_Source"
    / "01_RAW_DATA"
    / "products.xlsx"
)

CLEANED_FILE = (
    PROJECT_ROOT
    / "04_Data_Cleaning"
    / "03_Cleaned_Datasets"
    / "products"
    / "products_cleaned.csv"
)

EXPECTED_HEADERS = [
    "product_id",
    "product_name",
    "category",
    "subcategory",
    "unit_price"
]

EXPECTED_RECORDS = 20

APPROVED_CATEGORIES = {
    "Electronics",
    "Appliances",
    "Clothing",
    "Stationery",
    "Household",
    "Home"
}

EXPECTED_CATEGORY_COUNTS = {
    "Electronics": 7,
    "Appliances": 4,
    "Clothing": 2,
    "Stationery": 3,
    "Household": 2,
    "Home": 2
}

# Define the approved subcategory-to-category relationships.
EXPECTED_SUBCATEGORIES = {
    "Mobile Phones": "Electronics",
    "Audio": "Electronics",
    "Television": "Electronics",
    "Computer Accessories": "Electronics",
    "Cables": "Electronics",
    "Kitchen Appliances": "Appliances",
    "Laundry": "Appliances",
    "Cookware": "Appliances",
    "Menswear": "Clothing",
    "Bags": "Stationery",
    "Paper": "Stationery",
    "Writing": "Stationery",
    "Cleaning": "Household",
    "Lighting": "Home",
    "Electrical": "Home"
}

EXPECTED_MIN_PRICE = 39
EXPECTED_MAX_PRICE = 7499

# Define the six approved category corrections.
APPROVED_CORRECTIONS = {
    "P002": ("electronics", "Electronics"),
    "P003": ("electronics", "Electronics"),
    "P004": ("Electronic", "Electronics"),
    "P006": ("electronics", "Appliances"),
    "P016": ("Electronic", "Household"),
    "P020": ("Electronic", "Appliances")
}


# --------------------------------------------------
# 2. Validation reporting function
# --------------------------------------------------

# Store validation results and display consistent PASS/FAIL output.
validation_results = []

def report(label, actual, expected):
    passed = actual == expected
    status = "PASS" if passed else "FAIL"

    validation_results.append(passed)

    print(
        f"{status}: {label}: "
        f"{actual} (Expected: {expected})"
    )


# --------------------------------------------------
# 3. Check source files and load datasets
# --------------------------------------------------

# Confirm that both source files exist before loading.
for file_path in [ORIGINAL_FILE, CLEANED_FILE]:
    if not file_path.exists():
        raise FileNotFoundError(
            f"Required dataset not found: {file_path}"
        )

# Load both datasets as strings to preserve original values.
original = pd.read_excel(
    ORIGINAL_FILE,
    dtype=str
)

cleaned = pd.read_csv(
    CLEANED_FILE,
    dtype=str
)

# Convert prices separately for numerical validation.
original_prices = pd.to_numeric(
    original["unit_price"],
    errors="coerce"
)

cleaned_prices = pd.to_numeric(
    cleaned["unit_price"],
    errors="coerce"
)


# --------------------------------------------------
# 4. Cleaned dataset structural validation
# --------------------------------------------------

print("\n" + "=" * 55)
print("CLEANED DATASET STRUCTURAL VALIDATION")
print("=" * 55)

report(
    "Column headers",
    cleaned.columns.tolist(),
    EXPECTED_HEADERS
)

report(
    "Total records",
    len(cleaned),
    EXPECTED_RECORDS
)

report(
    "Total columns",
    len(cleaned.columns),
    len(EXPECTED_HEADERS)
)


# --------------------------------------------------
# 5. Missing value validation
# --------------------------------------------------

# Check missing values and whitespace-only fields.
cleaned_missing = (
    cleaned.isna() |
    cleaned.apply(
        lambda column: column.str.strip().eq("")
    )
)

report(
    "Missing or blank values",
    int(cleaned_missing.sum().sum()),
    0
)


# --------------------------------------------------
# 6. Uniqueness validation
# --------------------------------------------------

report(
    "Duplicate product IDs",
    int(cleaned["product_id"].duplicated().sum()),
    0
)

report(
    "Duplicate product names",
    int(cleaned["product_name"].duplicated().sum()),
    0
)


# --------------------------------------------------
# 7. Category validation
# --------------------------------------------------

actual_categories = set(cleaned["category"].dropna())

report(
    "Unapproved categories",
    sorted(actual_categories - APPROVED_CATEGORIES),
    []
)

actual_category_counts = (
    cleaned["category"]
    .value_counts()
    .to_dict()
)

report(
    "Category distribution",
    actual_category_counts,
    EXPECTED_CATEGORY_COUNTS
)


# --------------------------------------------------
# 8. Subcategory and category consistency
# --------------------------------------------------

# Verify that every subcategory belongs to its approved category.
invalid_combinations = []

for _, row in cleaned.iterrows():
    expected_category = EXPECTED_SUBCATEGORIES.get(
        row["subcategory"]
    )

    if expected_category is None:
        invalid_combinations.append(
            (
                row["product_id"],
                row["subcategory"],
                "Unknown subcategory"
            )
        )

    elif row["category"] != expected_category:
        invalid_combinations.append(
            (
                row["product_id"],
                row["subcategory"],
                row["category"]
            )
        )

report(
    "Invalid category/subcategory combinations",
    invalid_combinations,
    []
)


# --------------------------------------------------
# 9. Unit price validation
# --------------------------------------------------

valid_prices = cleaned_prices.dropna()

report(
    "Non-numeric or missing prices",
    int(cleaned_prices.isna().sum()),
    0
)

report(
    "Whole-number prices",
    bool((valid_prices % 1 == 0).all()),
    True
)

report(
    "Positive prices",
    bool((valid_prices > 0).all()),
    True
)

report(
    "Minimum unit price",
    valid_prices.min() if not valid_prices.empty else None,
    EXPECTED_MIN_PRICE
)

report(
    "Maximum unit price",
    valid_prices.max() if not valid_prices.empty else None,
    EXPECTED_MAX_PRICE
)


# --------------------------------------------------
# 10. Original versus cleaned comparison
# --------------------------------------------------

print("\n" + "=" * 55)
print("ORIGINAL VS CLEANED DATASET COMPARISON")
print("=" * 55)

# Compare original and cleaned dataset structures.
report(
    "Original record count",
    len(original),
    EXPECTED_RECORDS
)

report(
    "Cleaned record count",
    len(cleaned),
    len(original)
)

report(
    "Original column headers",
    original.columns.tolist(),
    EXPECTED_HEADERS
)

# Use product IDs to align records before comparing fields.
original_indexed = original.set_index("product_id")
cleaned_indexed = cleaned.set_index("product_id")

original_ids = set(original_indexed.index)
cleaned_ids = set(cleaned_indexed.index)

report(
    "Missing product IDs after cleaning",
    sorted(original_ids - cleaned_ids),
    []
)

report(
    "Unexpected product IDs after cleaning",
    sorted(cleaned_ids - original_ids),
    []
)

# Continue record-level comparisons only when IDs match uniquely.
if (
    original["product_id"].is_unique
    and cleaned["product_id"].is_unique
    and original_ids == cleaned_ids
):

    # Align original records to the cleaned dataset order.
    original_aligned = original_indexed.loc[
        cleaned_indexed.index
    ]

    report(
        "Product names preserved",
        bool(
            original_aligned["product_name"].equals(
                cleaned_indexed["product_name"]
            )
        ),
        True
    )

    report(
        "Subcategories preserved",
        bool(
            original_aligned["subcategory"].equals(
                cleaned_indexed["subcategory"]
            )
        ),
        True
    )

    # Compare prices numerically to allow equivalent formats.
    price_comparison = (
        pd.to_numeric(
            original_aligned["unit_price"],
            errors="coerce"
        )
        .equals(
            pd.to_numeric(
                cleaned_indexed["unit_price"],
                errors="coerce"
            )
        )
    )

    report(
        "Unit prices preserved",
        price_comparison,
        True
    )

    # Identify every category change using product IDs.
    category_changes = {}

    for product_id in original_ids:
        old_category = original_indexed.loc[
            product_id, "category"
        ]

        new_category = cleaned_indexed.loc[
            product_id, "category"
        ]

        if old_category != new_category:
            category_changes[product_id] = (
                old_category,
                new_category
            )

    report(
        "Category corrections",
        category_changes,
        APPROVED_CORRECTIONS
    )

else:
    print(
        "FAIL: Record-level comparison skipped because "
        "product IDs are missing, duplicated or inconsistent."
    )
    validation_results.append(False)


# --------------------------------------------------
# 11. Final validation summary
# --------------------------------------------------

print("\n" + "=" * 55)
print("PRODUCTS DATASET VALIDATION SUMMARY")
print("=" * 55)

passed_checks = sum(validation_results)
total_checks = len(validation_results)
failed_checks = total_checks - passed_checks

print(f"Total checks: {total_checks}")
print(f"Passed: {passed_checks}")
print(f"Failed: {failed_checks}")

if failed_checks == 0:
    print("\nRESULT: ALL VALIDATION CHECKS PASSED")
else:
    print("\nRESULT: VALIDATION FAILED - REVIEW REQUIRED")
