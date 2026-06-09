# Data Quality Report
Created on: 2026-06-09

## 1. Missing Value Resolution
- **Crop-Level Dataset**:
  - Filled 150 missing values in `irrigation_type` with 'None' (representing rainfed crops).
  - Filled 130 missing values in `crop_disease_status` with 'None' (representing healthy crops with no disease).
- **State Trends Dataset**:
  - Imputed missing `farm_kha` and `farm_msales` values using state-wise historical averages. Any remaining missing values were filled with the global mean.

## 2. Duplicate Records
- **Crop-Level Dataset**: 0 duplicate rows removed.
- **State Trends Dataset**: 0 duplicate rows removed.

## 3. Standardization Operations
- **Date Conversion**: `sowing_date` and `harvest_date` converted to standard ISO datetime format.
- **Text Standardization**: Standardized crop types and regions to title-case. Strip trailing whitespaces.
- **Unit Corrections**: Practice numbers parsed to numeric floats by removing comma separators.
