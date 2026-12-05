# Phase 4: Data Cleaning and Validation Summary

## 1. Overview

Phase 4 focused on investigating, cleaning and validating the six operational datasets supplied for the MetroMart retail database project.

The original source files were preserved. Cleaned datasets were saved separately, with cleaning decisions and validation evidence documented.

The legacy customer export was retained as a reference source and was not treated as a seventh operational dataset.

## 2. Cleaning and Validation Approach

The following tools and methods were used:

- **Google Sheets:** Initial manual inspection and review.
- **Python and pandas:** Data profiling, cleaning, comparison and validation.
- **PowerShell:** File management and command-line checks.
- **Git and GitHub:** Version control and preservation of project history.

Cleaning decisions were documented before or alongside the relevant changes. Validation scripts were used to test the cleaned outputs against expected structures, values and source records.

## 3. Dataset Completion Summary

### 3.1 Customers

- Original records: 1,220.
- Cleaned records: 1,200.
- Removed 20 confirmed legacy duplicate records after matching names, email addresses and normalised phone numbers.
- Corrected internal whitespace in 80 email addresses.
- Retained 25 records with missing phone numbers.
- Confirmed unique customer IDs and no duplicate email addresses.
- Confirmed seven expected Gauteng city values and no unexpected province values.

**Result:** Cleaning and validation completed. Missing phone numbers were retained rather than fabricated.

### 3.2 Employees

- Records: 60.
- Columns: 4.
- Employee IDs were unique and all expected records were retained.
- Store references and role distributions were checked.
- Original and cleaned records were compared to confirm that values were preserved.

**Validation:** 27/27 checks passed.

**Result:** Validation completed. No corrective data changes were required.

### 3.3 Products

- Records: 20.
- Columns: 5.
- Six category labels were corrected to the approved category vocabulary.
- All product IDs, names, subcategories and unit prices were preserved.
- No missing values or duplicate product IDs were found.
- Prices ranged from R39 to R7,499.

**Validation:** 22/22 checks passed.

**Outstanding clarification:** P020 (Non-stick Frying Pan) is provisionally classified as Appliances. Business confirmation is still required.

### 3.4 Sales

- Records: 100,000.
- Columns: 10.
- Standardised 150 transaction dates.
- Removed trailing whitespace from 50 customer IDs, 50 product IDs and 50 store IDs.
- Investigated discount values and provisionally corrected six records.
- Confirmed no missing values, duplicate transaction IDs or invalid dates in the final cleaned dataset.
- Confirmed that customer, employee, product and store references matched the cleaned reference datasets.

**Reconciliation findings:**

- 99,990 records matched the provisional transaction-total calculation.
- Ten records did not match; all ten contain negative sales quantities.
- Nine of these ten records had no matching Returns record.
- One record, T0035854, links to a Returns record, but its quantities do not reconcile.

**Outstanding clarification:**

- The six discount corrections require Finance or business confirmation.
- The transaction-total formula remains provisional because the calculation rules have not been confirmed.
- The ten negative-quantity records require business investigation.

The records were retained rather than silently changed or removed.

### 3.5 Returns

- Records: 1,800.
- Columns: 7.
- No missing values, duplicate return IDs, invalid dates or non-positive returned quantities were identified.
- All transaction, customer and product references matched.
- The cleaned file was confirmed to be identical to the original file.

**Validation:** 10/10 checks passed.

**Outstanding findings:**

- Nine quantity exceptions were identified: eight returns exceed the corresponding positive sales quantities, and one is linked to a negative sales quantity.
- Nineteen returns dated January 2026 link to December 2025 sales.
- No return policy was available to determine whether these cases violate business rules.

All records were retained pending business clarification.

### 3.6 Stores

- Records: 5.
- Columns: 4.
- Corrected S002 city from `JHB` to `Johannesburg`.
- Removed leading whitespace from the S003 province value.
- Confirmed all five store codes against the reference file.
- Cross-checked store references against Employees and Sales.

**Validation:** 10/10 checks passed.

**Result:** Cleaning and validation completed.

## 4. Outstanding Business and Data Quality Issues

The following items remain open for business clarification:

1. **Product classification:** Confirm the category for P020 (Non-stick Frying Pan).
2. **Sales discounts:** Confirm the six provisional discount corrections.
3. **Sales calculations:** Confirm the official transaction-total calculation formula.
4. **Negative sales quantities:** Investigate the ten records with negative quantities.
5. **Returns quantities:** Review the nine return quantity exceptions.
6. **Return policy:** Confirm the policy governing returns made in January 2026 for December 2025 sales.

These issues have been documented and retained as unresolved findings. They should not be treated as confirmed errors or silently corrected without business evidence.

## 5. Overall Phase 4 Outcome

All six operational datasets have separate cleaned outputs and supporting validation evidence.

The work established:

- Standardised dataset structures and values where approved.
- Preserved original source files.
- Documented cleaning decisions.
- Compared original and cleaned records.
- Validated key identifiers and cross-dataset references.
- Recorded unresolved data quality and business-rule questions.

Validation results are recorded individually in each dataset's validation report. They are not combined into a single overall pass count because the scripts use different checks and validation scopes.

## 6. Phase 4 Closure Statement

Phase 4 Data Cleaning and Validation is complete from a processing, documentation and evidence-preservation perspective.

The six operational datasets are prepared as cleaned project outputs. Outstanding matters requiring business confirmation remain explicitly documented and must be considered before relying on affected records for business analysis or database implementation.

The original source data remains preserved, and all cleaned datasets and supporting evidence are maintained separately.
