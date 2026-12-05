# Data Cleaning Strategy

## 1. Purpose

This document defines the methodology and principles used for data cleaning and validation throughout the MetroMart Retail Database Project.

Following Project Discovery, Data Profiling and Data Quality Investigation, this phase focused on addressing identified data quality issues and preparing reliable datasets for subsequent relational database design and PostgreSQL implementation.

The strategy establishes a consistent, controlled and traceable approach to cleaning while preserving the integrity of the original source information.

## 2. Scope

The project contains seven source datasets:

- customers
- customer_export_legacy
- employees
- stores
- products
- sales_2023_2025
- returns

Six operational datasets underwent cleaning and validation.

The legacy customer export was retained separately as a legacy/reference dataset and was not treated as an additional operational dataset.

Cleaning activities were guided by findings documented during the Data Quality Investigation phase and subsequent validation.

Only issues supported by investigation findings or sufficient validation evidence were considered for correction.

## 3. Data Preservation and Working Environment

Original source datasets remained unchanged throughout the project.

The cleaning workflow evolved from manual spreadsheet-based inspection to programmatic cleaning and validation.

The working environment included:

- **Google Sheets:** Initial manual inspection, review and cleaning activities.
- **Python and pandas:** Programmatic cleaning, data transformation, profiling and validation, particularly for larger datasets.
- **PowerShell:** File management, command-line operations and verification.
- **Git and GitHub:** Version control and preservation of project documentation and final outputs.

The working process distinguished between:

- **Original datasets:** Unmodified source files preserved under `01_Project_Discovery/00_Client_Source/`.
- **Working datasets:** Copies used for cleaning, testing and intermediate transformations.
- **Cleaned datasets:** Final outputs that underwent approved cleaning operations and validation procedures.

Temporary working files were maintained separately from final cleaned outputs.

## 4. Cleaning Decision Framework

Before applying cleaning operations, identified issues were evaluated and assigned an appropriate treatment.

| Classification | Description |
|---|---|
| Requires Correction | An identified error or invalid value that can be corrected using sufficient supporting evidence. |
| Requires Standardisation | Valid information represented inconsistently that should follow an agreed format or convention. |
| Retain As-Is | An unusual or potentially problematic value that is nevertheless valid and should be preserved. |
| Requires Further Evidence | An issue that cannot be reliably resolved using the available information. |
| Excluded From Cleaning | A finding that does not require a transformation for the intended database implementation. |

Cleaning decisions considered the business meaning of information, relationships between datasets and the potential impact of each transformation.

Missing information was not fabricated, and ambiguous values were not corrected through unsupported assumptions.

## 5. Cleaning Methodology

Each operational dataset followed a controlled cleaning process.

### 5.1 Review Existing Findings

Review the corresponding data quality investigation documentation to identify:

- Confirmed data quality issues.
- Previously identified inconsistencies.
- Potential relationships with other datasets.
- Issues intentionally retained during investigation.
- Findings that require no corrective action.

Previously completed investigations were not repeated unless additional validation was necessary.

### 5.2 Establish Cleaning Decisions

Determine which findings require corrective action and document the intended treatment before making changes.

Significant decisions include:

- The issue identified.
- The affected field or records.
- The proposed cleaning operation.
- The justification for the decision.
- Any limitations or potential impact.

### 5.3 Apply Cleaning Operations

Apply approved transformations using the appropriate tools.

Depending on the dataset and identified issues, operations may include:

- Correcting confirmed invalid values.
- Standardising inconsistent text representations.
- Removing unnecessary leading or trailing spaces.
- Correcting data formats where appropriate.
- Handling missing values when reliable supporting information exists.
- Resolving confirmed duplicates where their removal is justified.
- Correcting other verified inconsistencies.

Transformations must preserve valid information and avoid unnecessary changes.

### 5.4 Record Changes

Significant cleaning operations must be traceable.

Documentation should identify:

- The affected dataset and field.
- The original condition.
- The cleaning operation applied.
- The formula, script or method used.
- The resulting condition.
- The reason for the transformation.

Where practical, before-and-after results and supporting evidence will be retained.

## 6. Validation Methodology

Validation was performed after cleaning operations to establish whether the resulting datasets satisfied their expected quality requirements.

Checks were selected according to dataset structure and the issues identified during investigation.

| Validation Area | Purpose |
|---|---|
| Completeness | Verify required fields and assess remaining missing values. |
| Uniqueness | Confirm that fields expected to be unique contain no unintended duplicates. |
| Consistency | Check standardised values and formatting conventions. |
| Validity | Verify that values conform to expected formats, types and business rules. |
| Referential Integrity | Confirm that relevant identifiers correspond to valid records in related datasets. |
| Record Integrity | Confirm that cleaning has not caused unintended record loss or duplication. |

Python validation scripts were used where appropriate to automate checks and improve repeatability.

Validation results were compared against original investigation findings where applicable.

A dataset was not considered fully validated merely because a cleaning operation completed successfully.

## 7. Handling Unresolved Issues

Not every identified data quality issue could be corrected.

Where reliable supporting information was unavailable, affected information was retained or handled according to an explicitly documented decision.

Unresolved issues were recorded with:

- A description of the issue.
- The reason it remains unresolved.
- Its potential impact.
- Any considerations for subsequent database design and implementation.

The objective was to preserve data integrity rather than achieve artificial completeness.

## 8. Documentation and Traceability

Each operational dataset has separate cleaning decision and validation documentation.

The documentation records:

- Issues selected for cleaning.
- Approved cleaning decisions.
- Operations and formulas applied.
- Relevant before-and-after results.
- Validation procedures and outcomes.
- Issues intentionally retained.
- Outstanding limitations.

The overall cleaning process is consolidated in `05_Cleaning_Summary.md`.

GitHub serves as the project's version-controlled documentation and cleaned dataset repository.

## 9. Dataset Readiness Assessment

Following cleaning and validation, each dataset is assessed according to its actual results.

The assessment considers:

- Whether approved cleaning operations have been completed.
- Whether relevant validation checks have passed.
- Whether unresolved issues have been documented.
- Whether the dataset is suitable for its intended role in subsequent relational database design.

Possible outcomes include:

- **Ready:** Cleaning and required validation have been completed, with no outstanding issues preventing its intended use.
- **Ready With Documented Limitations:** The dataset is suitable for subsequent use, but certain issues have intentionally been retained or require consideration.
- **Further Work Required:** Outstanding issues or failed validation checks prevent the dataset from being approved for its intended use.

Readiness is determined by actual validation results rather than by the number of issues corrected.

## 10. Expected Outcome

The completion of this phase produces cleaned operational datasets supported by documented decisions, reproducible operations and validation evidence.

These datasets provide the foundation for the next project stage: database requirements analysis, relational modelling and ERD design, followed by PostgreSQL implementation.