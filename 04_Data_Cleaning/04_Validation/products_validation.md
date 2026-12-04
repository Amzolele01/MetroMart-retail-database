# Products Dataset Validation Report

## 1. Purpose

This report documents the validation of the cleaned MetroMart products dataset and verifies that the cleaning process preserved original records and values except for the approved category corrections.

## 2. Validation Approach

Validation was performed using Python and pandas.

Two validation processes were conducted:

- **Independent validation:** Checked the cleaned dataset's structure, completeness, uniqueness, category consistency and price integrity.
- **Original-to-cleaned comparison:** Compared the cleaned CSV against the original Excel source to verify record preservation and approved changes.

## 3. Validation Results

- Total records: 20
- Total columns: 5
- Missing or blank values: 0
- Duplicate product IDs: 0
- Duplicate product names: 0
- Unapproved categories: 0
- Invalid category/subcategory combinations: 0
- Non-numeric or missing prices: 0
- Minimum unit price: R39
- Maximum unit price: R7,499

## 4. Original-to-Cleaned Comparison

The comparison confirmed:

- All 20 original product IDs were preserved.
- No additional or missing product records were identified.
- Product names remained unchanged.
- Subcategories remained unchanged.
- Unit prices remained unchanged.
- Exactly six approved category corrections were applied.

All category corrections matched the documented cleaning decisions.

## 5. Final Validation Outcome

**Total validation checks:** 23

**Passed:** 23

**Failed:** 0

**Result: ALL VALIDATION CHECKS PASSED**

The cleaned products dataset passed all structural, integrity and comparison checks.

## 6. Conclusion

The products dataset is considered successfully cleaned and validated. The original source file remains unchanged, and the cleaned dataset is ready for the next stage of the MetroMart project.