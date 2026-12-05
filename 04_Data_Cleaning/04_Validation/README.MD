# Data Validation and Investigation

## Purpose

This directory contains the scripts, reports and supporting evidence used to investigate and validate the cleaned MetroMart datasets.

## Contents

- **Validation scripts:** Python scripts used to test dataset structure, completeness, uniqueness, value consistency and cross-dataset references.
- **Validation reports:** Markdown documents recording validation results and findings for each operational dataset.
- **Investigation scripts:** Python scripts used to examine data quality issues and investigate exceptions.
- **Supporting evidence:** CSV outputs containing selected exception records and aggregated investigation results.

## Sales Processing

The Sales cleaning process uses intermediate CSV files generated in stages:

1. Date standardisation.
2. Discount investigation and correction.
3. ID standardisation.
4. Final validation.

Intermediate Sales CSV outputs are generated locally and excluded from Git version control through the root `.gitignore`. The final cleaned Sales dataset is maintained separately in `03_Cleaned_Datasets/sales_2023_2025/`.

## Data Integrity

Original source datasets are preserved. Validation scripts compare cleaned outputs against source data where applicable.

Unresolved business-rule questions and data quality exceptions are documented rather than silently altered or removed.

## Tools

- Python
- pandas
- PowerShell
- Git and GitHub
