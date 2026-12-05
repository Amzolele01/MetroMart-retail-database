# Stores Data Cleaning Decisions

## 1. Overview

The Stores dataset contains 5 records and 4 columns:

- store_code
- store_name
- city
- province

The dataset was investigated for completeness, duplicates, naming consistency and reference integrity.

## 2. Structural and Completeness Checks

- Total records: 5
- Missing values: 0
- Duplicate store codes: 0
- Duplicate records: 0

No structural corrections were required.

## 3. Reference Integrity

All five store codes match the supplied `store_codes.csv` reference file.

The current store IDs were also cross-checked against the Employees and cleaned Sales datasets.

All five store IDs (S001–S005) are represented correctly.

No reference corrections were required.

## 4. Standardisation Decisions

Two inconsistencies were identified:

- S002: City value `JHB` will be standardised to `Johannesburg`.
- S003: Leading whitespace in the province value ` Gauteng` will be removed.

Store names and store codes will remain unchanged.

## 5. Final Cleaning Decisions

- Preserve all five records.
- Preserve all four columns.
- Standardise the city abbreviation.
- Remove leading whitespace from the province value.
- Retain all original store names and IDs.

No records will be deleted.

## 6. Outstanding Issues

No unresolved structural or reference-integrity issues were identified during the investigation.
