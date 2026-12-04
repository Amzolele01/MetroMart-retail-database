# Products Dataset — Cleaning Decisions

## 1. Objective

Document the approved cleaning decisions for the Products dataset based on the findings from Phase 3: Data Quality Investigation.

The original source dataset will remain unchanged. All transformations will be applied to a separate working copy.

## 2. Product Category Decisions

The following category corrections have been approved:

| Product ID | Product | Original Category | Cleaned Category | Reason |
|---|---|---|---|---|
| P004 | Logitech Wireless Mouse | Electronic | Electronics | Standardise against category reference |
| P005 | HP Wireless Keyboard | Electronics | Electronics | No change required |
| P006 | Defy Microwave 20L | electronics | Appliances | Correct product classification |
| P007 | Russell Hobbs Kettle | Appliances | Appliances | No change required |
| P016 | Laundry Detergent 2L | Electronic | Household | Correct product classification |
| P017 | Dishwashing Liquid 750ml | Household | Household | No change required |
| P020 | Non-stick Frying Pan | Electronic | Home | Correct product classification |

### 2.1 Standardisation and Reclassification

Two types of corrections will be applied:

- Standardisation: P004 will be changed from `Electronic` to `Electronics`.
- Reclassification: P006, P016 and P020 will receive categories that better reflect their product descriptions and the supplied category reference.

The lowercase category value `electronics` in P006 will not simply be converted to `Electronics`, because the product is a kitchen appliance.

## 3. Product Identifiers and Names

- Retain all existing product IDs.
- Preserve product ID formatting.
- Retain all product names.
- No product-name corrections are required.

## 4. Subcategory Decisions

- Preserve all existing subcategory values.
- Do not automatically change subcategories based on category corrections.
- Document the three previously identified category/subcategory relationships for future review.
- Do not impose a single-parent-category rule without an established business requirement.

## 5. Unit Price Decisions

- Retain all existing unit prices.
- Preserve numeric values.
- Do not modify prices without supporting business evidence.
- Repeated unit prices will not be treated as duplicate records.

## 6. Record Retention

- Retain all 20 product records.
- Do not remove any records.
- Preserve the original five-column structure.
- Do not introduce additional columns into the cleaned dataset.

## 7. Source Data Preservation

The original `products.csv` file must remain unchanged.

All cleaning operations will be performed on a separate working copy. The cleaned dataset will be saved under:

`04_Data_Cleaning/03_Cleaned_Datasets/products/`

## 8. Validation Requirements

The cleaned dataset must satisfy the following requirements:

1. Exactly 20 records.
2. Exactly 5 columns.
3. No missing values.
4. Unique product IDs.
5. Unique product names.
6. Valid numeric unit prices.
7. No zero or negative unit prices.
8. All category values must match the supplied category reference.
9. No leading or trailing whitespace in text fields.
10. All approved category corrections must be reflected.
11. Original product IDs and names must be preserved.
12. Original unit prices and subcategories must be preserved.

## 9. Conclusion

The cleaning process will address the identified product classification inconsistencies while preserving valid source information.

All approved changes are documented to maintain transparency, traceability and consistency throughout the database development process.
