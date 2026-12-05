# Returns Dataset – Validation Report

## 1. Overview

The Returns dataset contains 1,800 records and 7 columns.

The dataset was investigated for completeness, duplicates, date validity, quantity validity, reference integrity and consistency with the Sales dataset.

No cleaning corrections were necessary. The original dataset was preserved as the cleaned dataset.

## 2. Record Preservation

- Original records: 1,800
- Cleaned records: 1,800
- Original columns: 7
- Cleaned columns: 7
- Column structure preserved: Yes
- Record count preserved: Yes
- Original records and values preserved: Yes

The original and cleaned CSV files were also compared using SHA256 hashes. Both files produced the same hash, confirming that they are byte-for-byte identical.

## 3. Validation Results

Python validation was performed using pandas.

All 10 programmed validation checks passed.

### Completeness and Duplicate Checks

- Missing values: 0
- Duplicate return IDs: 0
- Exact duplicate rows: 0

### Date and Quantity Checks

- Invalid dates: 0
- Invalid quantities: 0
- Zero returned quantities: 0
- Negative returned quantities: 0

### Reference Integrity

- Unmatched transactions: 0
- Unmatched customers: 0
- Unmatched products: 0

## 4. Outstanding Business Exceptions

Nine return records were identified where the returned quantity exceeded the quantity recorded in Sales.

- Eight exceptions involve positive Sales quantities.
- One exception involves a negative Sales quantity in transaction T0035854.

These records were retained because the available information was insufficient to justify changing or deleting them.

Additionally, 19 returns dated January 2026 were identified. Their corresponding Sales transactions occurred in December 2025. No documented return-period policy was available to establish whether these records were invalid.

All exceptions remain documented for further business investigation.

## 5. Cleaning Outcome

No cleaning corrections, record deletions or value replacements were required.

The original Returns dataset was copied into the cleaned dataset directory without modification.

The decision to preserve the original records was based on the investigation findings and the absence of sufficient business rules to justify changes.

## 6. Final Validation Conclusion

The cleaned Returns dataset passed all 10 programmed validation checks.

The dataset maintains its original structure and values, with no identified technical data-quality defects requiring correction.

However, nine quantity-related exceptions and the January 2026 return records remain subject to business clarification.

**Final status:** Validation passed. No cleaning corrections required. Business exceptions documented and retained.