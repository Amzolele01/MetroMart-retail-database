# Products Dataset Validation Report

## 1. Dataset Overview

The cleaned Products dataset was validated against the original source file and the approved category reference.

| Attribute | Result |
|---|---:|
| Records | 20 |
| Columns | 5 |
| Missing or blank values | 0 |
| Duplicate product IDs | 0 |
| Duplicate product names | 0 |
| Minimum unit price | R39 |
| Maximum unit price | R7,499 |

## 2. Category Validation

All category values use the approved category vocabulary.

| Category | Records |
|---|---:|
| Electronics | 7 |
| Appliances | 4 |
| Stationery | 3 |
| Clothing | 2 |
| Household | 2 |
| Home | 2 |
| **Total** | **20** |

No universal subcategory-to-category mapping was enforced. Original subcategory values were preserved.

## 3. Original vs Cleaned Comparison

The comparison confirmed:

- All 20 original product IDs were retained.
- No unexpected product IDs were introduced.
- Product names were preserved.
- Subcategories were preserved.
- Unit prices were preserved.
- Six category corrections matched the approved correction list.

## 4. Category Corrections Verified

| Product ID | Original category | Cleaned category |
|---|---|---|
| P002 | electronics | Electronics |
| P003 | electronics | Electronics |
| P004 | Electronic | Electronics |
| P006 | electronics | Appliances |
| P016 | Electronic | Household |
| P020 | Electronic | Appliances* |

*P020's classification as Appliances remains provisional and requires business confirmation.*

## 5. Price Validation

- All prices were numeric and present.
- All prices were whole numbers.
- All prices were positive.
- Minimum price: R39.
- Maximum price: R7,499.

## 6. Validation Results

| Result | Count |
|---|---:|
| Total checks | 22 |
| Passed | 22 |
| Failed | 0 |

**Final result: All 22 validation checks passed.**

## 7. Outstanding Business Confirmation

The product category reference provides broad category descriptions but does not define product-specific classification rules.

P020 (Non-stick Frying Pan) remains classified as Appliances provisionally. Business confirmation is required before treating this classification as final.

No product records were removed. Original product names, IDs, subcategories and prices were preserved.