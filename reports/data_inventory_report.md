# Data Inventory Report
Created on: 2026-06-09

## 1. Crop-Level Agronomic Dataset
- **Dataset Name**: Smart Farming Crop Yield 2024
- **Source**: GitHub/Kaggle Public Smart Farming IoT Dataset
- **Rows**: 500
- **Columns**: 22
- **Data Quality Assessment**:
  - Missing values in `irrigation_type` (150 missing, 30.0%) and `crop_disease_status` (130 missing, 26.0%).
  - No duplicate records detected.
  - Crop names and regions are well-formatted.

## 2. USDA State-Level Organic Trends Dataset
- **Dataset Name**: USDA State Organic Ag Trends (2008-2019)
- **Source**: USDA Surveys / GitHub (cct-datascience/state_organic_ag)
- **Rows**: 300
- **Columns**: 5
- **Data Quality Assessment**:
  - Missing values in `farm_kha` (12 missing) and `farm_msales` (25 missing) due to data redaction in small states.
  - State name and year fields are fully complete.

## 3. USDA Organic Practices Dataset
- **Dataset Name**: USDA Organic Farming On-Farm Practices
- **Source**: USDA NASS Organic Production Survey
- **Rows**: 33
- **Columns**: 4
- **Data Quality Assessment**:
  - Contains practices used on certified organic farms (e.g. water management, beneficial insects, minimum till).
  - Clean categorical summary.
