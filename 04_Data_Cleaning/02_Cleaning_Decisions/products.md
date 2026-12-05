# Products Dataset — Cleaning Decisions

## 1. Objective

Document the cleaning decisions applied to the Products dataset following Phase 3: Data Quality Investigation.

The original source remains unchanged. All cleaning operations were applied to a separate working copy.

## 2. Product Category Decisions

Six category changes were applied:

| Product ID | Original Category | Cleaned Category | Decision |
|---|---|---|---|
| P002 | electronics | Electronics | Standardisation |
| P003 | electronics | Electronics | Standardisation |
| P004 | Electronic | Electronics | Standardisation |
| P006 | electronics | Appliances | Reclassification |
| P016 | Electronic | Household | Reclassification |
| P020 | Electronic | Appliances | Reclassification — pending business confirmation |

### 2.1 Standardisation

P002, P003 and P004 were standardised to `Electronics` to resolve inconsistent category labels.

### 2.2 Reclassification

P006 was classified as `Appliances`, P016 as `Household`, and P020 as `Appliances`.

P020's classification requires business confirmation because the supplied category reference defines broad categories but does not establish the definitive classification of individual products.

## 3. Product Identifiers and Names

- Retain all existing product IDs.
- Preserve product ID formatting.
- Retain all product names.
- No product-name corrections were required.

## 4. Subcategory Decisions

- Preserve all existing subcategory values.
- Do not automatically change subcategories following category corrections.
- Do not impose a universal single-parent-category rule without an established business requirement.
- Retain any category/subcategory questions for future business review.

## 5. Unit Price Decisions

- Retain all existing unit prices.
- Preserve numeric values.
- Do not modify prices without supporting business evidence.
- Repeated unit prices are not treated as duplicate records.

## 6. Record Retention

- Retain all 20 product records.
- No records were removed.
- Preserve the original five-column structure.
- No additional columns were introduced.

## 7. Source Data Preservation

The original `products.xlsx` file remains unchanged.

The cleaned dataset is stored at:

`04_Data_Cleaning/03_Cleaned_Datasets/products/products_cleaned.csv`

## 8. Validation Requirements

The cleaned dataset must satisfy:

1. Exactly 20 records and five columns.
2. No missing or blank values.
3. Unique product IDs and product names.
4. Valid, positive numeric unit prices.
5. Categories consistent with the approved category reference.
6. All six documented category changes reflected.
7. Original product IDs and names preserved.
8. Original unit prices and subcategories preserved.
9. No unapproved modifications to source records.

## 9. Outstanding Business Clarification

P020 (Non-stick Frying Pan) is currently classified as `Appliances`.

This classification is retained in the cleaned dataset but requires confirmation because the available category reference does not explicitly resolve whether the product belongs under `Appliances` or `Home`.

## 10. Conclusion

The Products dataset contains 20 retained records and six documented category changes.

The original identifiers, names, subcategories and prices were preserved. Outstanding classification uncertainty is documented rather than silently treated as resolved.