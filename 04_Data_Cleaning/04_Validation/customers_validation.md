
# Customer Dataset – Validation Report

## 1. Validation Overview

| Attribute | Result |
|---|---|
| Dataset | `customers_cleaned.csv` |
| Validation tool | Python |
| Validation method | Automated CSV validation |
| Total records | 1,200 |
| Total columns | 6 |
| Overall status | Passed |

The exported customer dataset was validated locally using Python. No individual customer information was displayed or uploaded for AI-assisted validation.

## 2. Structural Validation

| Check | Result | Status |
|---|---:|---|
| Expected column headers | Correct | PASS |
| Total records | 1,200 | PASS |
| Total columns | 6 | PASS |
| Missing customer IDs | 0 | PASS |
| Duplicate customer IDs | 0 | PASS |

## 3. Email Validation

| Check | Result | Status |
|---|---:|---|
| Duplicate email addresses | 0 | PASS |
| Emails containing whitespace | 0 | PASS |
| Invalid basic email formats | 0 | PASS |

## 4. Phone Number Validation

| Check | Result | Status |
|---|---:|---|
| Missing phone numbers | 25 | PASS |
| Invalid populated phone numbers | 0 | PASS |

The 25 missing phone numbers were intentionally retained as blank values because no reliable replacement information was available.

## 5. City Validation

| City | Records | Status |
|---|---:|---|
| Fourways | 189 | PASS |
| Roodepoort | 185 | PASS |
| Soweto | 175 | PASS |
| Midrand | 174 | PASS |
| Sandton | 170 | PASS |
| Randburg | 158 | PASS |
| Johannesburg | 149 | PASS |
| **Total** | **1,200** | |

Additional checks:

- Distinct city names: 7
- Missing city values: 0
- Unexpected city labels: 0

## 6. Province Validation

| Check | Result | Status |
|---|---:|---|
| Province values other than Gauteng | 0 | PASS |

All 1,200 customer records use `Gauteng`.

## 7. Final Conclusion

All programmed validation checks passed.

The exported customer dataset contains 1,200 records and 6 expected columns. No missing or duplicate customer IDs, duplicate emails, invalid basic email formats, or unexpected city and province values were identified.

The 25 missing phone numbers were retained intentionally and are not considered failed validation checks.

The cleaned dataset is ready for the next stage of the MetroMart database project, subject to normal downstream data integration checks.

## 8. Privacy and Data Handling

To protect customer privacy and maintain data confidentiality, all customer-level data cleaning and validation activities were performed locally using Python.

No identifiable customer records were shared with external AI tools or third-party platforms for processing or validation.

Only aggregate validation results were used for documentation and review. This approach maintained data confidentiality while supporting transparent and reproducible validation.