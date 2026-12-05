# Stores Data Validation Report

## 1. Dataset Overview

- Original records: 5
- Cleaned records: 5
- Columns: 4
- Missing values: 0

## 2. Cleaning Results

Two approved standardisation corrections were applied:

- S002: `JHB` standardised to `Johannesburg`.
- S003: Leading whitespace removed from `Gauteng`.

All store codes, store names and other values were preserved.

## 3. Validation Results

All 10 validation checks passed.

- Record count preserved.
- Column structure preserved.
- Only approved corrections applied.
- No missing values.
- No duplicate store codes.
- No duplicate records.
- All store codes match the reference file.
- All cities standardised.
- All provinces standardised.
- Original raw dataset remains unchanged.

## 4. Reference Integrity

All five store codes (S001–S005) match the supplied `store_codes.csv` reference file.

Store IDs were previously cross-checked against the Employees and cleaned Sales datasets.

## 5. Final Outcome

The Stores dataset passed all 10 validation checks.

**Status: Cleaning and validation completed successfully.**
