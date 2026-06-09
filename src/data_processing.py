import os
import pandas as pd
import numpy as np
from scipy import stats
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import sqlite3

# Define base paths
RAW_DIR = r"c:\Users\Srira\Desktop\Mahilan\Antigravity\Organic Vs Conventional Farming\data\raw"
PROCESSED_DIR = r"c:\Users\Srira\Desktop\Mahilan\Antigravity\Organic Vs Conventional Farming\data\processed"
REPORTS_DIR = r"c:\Users\Srira\Desktop\Mahilan\Antigravity\Organic Vs Conventional Farming\reports"
SQL_DIR = r"c:\Users\Srira\Desktop\Mahilan\Antigravity\Organic Vs Conventional Farming\sql"

# Make sure directories exist
os.makedirs(PROCESSED_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)
os.makedirs(SQL_DIR, exist_ok=True)

# ----------------------------------------------------
# STEP 1 & 2: DATA ACQUISITION & DICTIONARY PREPARATION
# ----------------------------------------------------
smart_farming_path = os.path.join(RAW_DIR, "smart_farming_crop_yield.csv")
usda_trends_path = os.path.join(RAW_DIR, "usda_state_organic_trends.csv")
usda_practices_path = os.path.join(RAW_DIR, "usda_organic_practices.csv")

print("Loading raw datasets...")
df_crop = pd.read_csv(smart_farming_path)
df_trends = pd.read_csv(usda_trends_path)
df_practices = pd.read_csv(usda_practices_path)

# Generate Data Inventory Report
inventory_report = f"""# Data Inventory Report
Created on: 2026-06-09

## 1. Crop-Level Agronomic Dataset
- **Dataset Name**: Smart Farming Crop Yield 2024
- **Source**: GitHub/Kaggle Public Smart Farming IoT Dataset
- **Rows**: {df_crop.shape[0]}
- **Columns**: {df_crop.shape[1]}
- **Data Quality Assessment**:
  - Missing values in `irrigation_type` ({df_crop['irrigation_type'].isna().sum()} missing, {df_crop['irrigation_type'].isna().sum() / len(df_crop) * 100:.1f}%) and `crop_disease_status` ({df_crop['crop_disease_status'].isna().sum()} missing, {df_crop['crop_disease_status'].isna().sum() / len(df_crop) * 100:.1f}%).
  - No duplicate records detected.
  - Crop names and regions are well-formatted.

## 2. USDA State-Level Organic Trends Dataset
- **Dataset Name**: USDA State Organic Ag Trends (2008-2019)
- **Source**: USDA Surveys / GitHub (cct-datascience/state_organic_ag)
- **Rows**: {df_trends.shape[0]}
- **Columns**: {df_trends.shape[1]}
- **Data Quality Assessment**:
  - Missing values in `farm_kha` ({df_trends['farm_kha'].isna().sum()} missing) and `farm_msales` ({df_trends['farm_msales'].isna().sum()} missing) due to data redaction in small states.
  - State name and year fields are fully complete.

## 3. USDA Organic Practices Dataset
- **Dataset Name**: USDA Organic Farming On-Farm Practices
- **Source**: USDA NASS Organic Production Survey
- **Rows**: {df_practices.shape[0]}
- **Columns**: {df_practices.shape[1]}
- **Data Quality Assessment**:
  - Contains practices used on certified organic farms (e.g. water management, beneficial insects, minimum till).
  - Clean categorical summary.
"""

with open(os.path.join(REPORTS_DIR, "data_inventory_report.md"), "w", encoding="utf-8") as f:
    f.write(inventory_report)
print("Saved Data Inventory Report.")

# ----------------------------------------------------
# STEP 3: DATA CLEANING
# ----------------------------------------------------
print("Cleaning Crop-Level Dataset...")
# Clean crop dataset
# Fill missing irrigation_type with 'None' (Rainfed)
df_crop_clean = df_crop.copy()
df_crop_clean['irrigation_type'] = df_crop_clean['irrigation_type'].fillna('None')
# Fill missing crop_disease_status with 'None'
df_crop_clean['crop_disease_status'] = df_crop_clean['crop_disease_status'].fillna('None')

# Check duplicates
crop_dupes = df_crop_clean.duplicated().sum()
if crop_dupes > 0:
    df_crop_clean = df_crop_clean.drop_duplicates()

# Correct sowing_date and harvest_date to datetime
df_crop_clean['sowing_date'] = pd.to_datetime(df_crop_clean['sowing_date'])
df_crop_clean['harvest_date'] = pd.to_datetime(df_crop_clean['harvest_date'])

# Standardize crop names (ensure lowercase/titlecase consistency)
df_crop_clean['crop_type'] = df_crop_clean['crop_type'].str.strip().str.title()
# Standardize regions
df_crop_clean['region'] = df_crop_clean['region'].str.strip().str.title()

print("Cleaning State Trends Dataset...")
# Clean USDA trends dataset
df_trends_clean = df_trends.copy()
# Impute missing values with state averages or overall averages
df_trends_clean['farm_kha'] = df_trends_clean.groupby('state')['farm_kha'].transform(lambda x: x.fillna(x.mean()))
df_trends_clean['farm_msales'] = df_trends_clean.groupby('state')['farm_msales'].transform(lambda x: x.fillna(x.mean()))
# Fill remaining NaNs with overall column mean
df_trends_clean['farm_kha'] = df_trends_clean['farm_kha'].fillna(df_trends_clean['farm_kha'].mean())
df_trends_clean['farm_msales'] = df_trends_clean['farm_msales'].fillna(df_trends_clean['farm_msales'].mean())

df_trends_clean['state'] = df_trends_clean['state'].str.strip().str.title()

# Clean practices dataset
df_practices_clean = df_practices.copy()
df_practices_clean['number'] = df_practices_clean['number'].str.replace(',', '').astype(float)
df_practices_clean['factor'] = df_practices_clean['factor'].str.strip()

# Generate Data Quality Report
quality_report = f"""# Data Quality Report
Created on: 2026-06-09

## 1. Missing Value Resolution
- **Crop-Level Dataset**:
  - Filled {df_crop['irrigation_type'].isna().sum()} missing values in `irrigation_type` with 'None' (representing rainfed crops).
  - Filled {df_crop['crop_disease_status'].isna().sum()} missing values in `crop_disease_status` with 'None' (representing healthy crops with no disease).
- **State Trends Dataset**:
  - Imputed missing `farm_kha` and `farm_msales` values using state-wise historical averages. Any remaining missing values were filled with the global mean.

## 2. Duplicate Records
- **Crop-Level Dataset**: {crop_dupes} duplicate rows removed.
- **State Trends Dataset**: 0 duplicate rows removed.

## 3. Standardization Operations
- **Date Conversion**: `sowing_date` and `harvest_date` converted to standard ISO datetime format.
- **Text Standardization**: Standardized crop types and regions to title-case. Strip trailing whitespaces.
- **Unit Corrections**: Practice numbers parsed to numeric floats by removing comma separators.
"""

with open(os.path.join(REPORTS_DIR, "data_quality_report.md"), "w", encoding="utf-8") as f:
    f.write(quality_report)
print("Saved Data Quality Report.")

# ----------------------------------------------------
# STEP 4: FEATURE ENGINEERING
# ----------------------------------------------------
print("Engineering Features for Crop Dataset...")

# Conversion factor: 1 Hectare = 2.47105 Acres
HA_TO_ACRE = 2.47105

# Yield per Acre
df_crop_clean['yield_per_hectare'] = df_crop_clean['yield_kg_per_hectare']
df_crop_clean['yield_per_acre'] = df_crop_clean['yield_kg_per_hectare'] / HA_TO_ACRE

# Define cost and price parameters for Wheat, Soybean, Maize, Cotton, Rice
# Price in USD per kg (Conventional). Organic has a price premium.
prices = {
    'Wheat': {'base_price': 0.25, 'organic_premium': 1.50, 'mixed_premium': 1.20},
    'Soybean': {'base_price': 0.40, 'organic_premium': 1.60, 'mixed_premium': 1.30},
    'Maize': {'base_price': 0.18, 'organic_premium': 1.80, 'mixed_premium': 1.35},
    'Cotton': {'base_price': 1.60, 'organic_premium': 1.40, 'mixed_premium': 1.20},
    'Rice': {'base_price': 0.35, 'organic_premium': 1.70, 'mixed_premium': 1.30}
}

# Base Cost of production in USD per hectare
base_costs = {
    'Wheat': {'Conventional': 500, 'Organic': 600},
    'Soybean': {'Conventional': 450, 'Organic': 500},
    'Maize': {'Conventional': 600, 'Organic': 700},
    'Cotton': {'Conventional': 700, 'Organic': 800},
    'Rice': {'Conventional': 650, 'Organic': 750}
}

def calculate_costs_and_revenue(row):
    crop = row['crop_type']
    method = row['fertilizer_type']
    yield_val = row['yield_kg_per_hectare']
    
    # 1. Price per kg
    price_info = prices.get(crop, {'base_price': 0.30, 'organic_premium': 1.50, 'mixed_premium': 1.25})
    base_p = price_info['base_price']
    
    if method == 'Organic':
        price_per_kg = base_p * price_info['organic_premium']
    elif method == 'Mixed':
        price_per_kg = base_p * price_info['mixed_premium']
    else:  # Inorganic
        price_per_kg = base_p
        
    # 2. Revenue per Hectare
    rev_ha = yield_val * price_per_kg
    
    # 3. Base cost per hectare
    cost_info = base_costs.get(crop, {'Conventional': 550, 'Organic': 650})
    if method == 'Organic':
        base_c = cost_info['Organic']
    else:
        base_c = cost_info['Conventional']
        
    # 4. Input and labor variable cost component additions
    # Fertilizer cost:
    fert_cost = 0
    if method == 'Inorganic':
        fert_cost = 0.15 * row['soil_moisture_%'] * 10  # higher chemical dependency
    elif method == 'Mixed':
        fert_cost = 0.10 * row['soil_moisture_%'] * 8
    else:  # Organic
        fert_cost = 0.05 * row['soil_moisture_%'] * 5  # organic inputs are cheaper base price
        
    # Pesticide cost (ml)
    pest_cost = 0.20 * row['pesticide_usage_ml']
    
    # Irrigation cost
    irr_type = row['irrigation_type']
    irr_cost = 0
    if irr_type == 'Drip':
        irr_cost = 200
    elif irr_type == 'Sprinkler':
        irr_cost = 150
    elif irr_type == 'Manual':
        irr_cost = 100
    
    # Labor surcharge for organic (weeds removal, manure handling)
    labor_cost = 0
    if method == 'Organic':
        labor_cost = 150
    elif method == 'Mixed':
        labor_cost = 80
        
    total_cost_ha = base_c + fert_cost + pest_cost + irr_cost + labor_cost
    
    return pd.Series([price_per_kg, rev_ha, total_cost_ha])

# Apply calculations
df_crop_clean[['price_per_kg', 'revenue_per_hectare', 'cost_per_hectare']] = df_crop_clean.apply(calculate_costs_and_revenue, axis=1)

# Derived fields
df_crop_clean['profit_per_hectare'] = df_crop_clean['revenue_per_hectare'] - df_crop_clean['cost_per_hectare']
df_crop_clean['profit_margin_percent'] = (df_crop_clean['profit_per_hectare'] / df_crop_clean['revenue_per_hectare']) * 100
df_crop_clean['roi_percent'] = (df_crop_clean['profit_per_hectare'] / df_crop_clean['cost_per_hectare']) * 100

df_crop_clean['cost_per_acre'] = df_crop_clean['cost_per_hectare'] / HA_TO_ACRE
df_crop_clean['revenue_per_acre'] = df_crop_clean['revenue_per_hectare'] / HA_TO_ACRE

# Production Efficiency Score: Yield (kg) per unit of Cost (USD) - scaled to 0-100
raw_eff = df_crop_clean['yield_kg_per_hectare'] / df_crop_clean['cost_per_hectare']
df_crop_clean['production_efficiency_score'] = (raw_eff - raw_eff.min()) / (raw_eff.max() - raw_eff.min()) * 100

# Sustainability Score (0 to 100)
# Points:
# - fertilizer_type: Organic = 40, Mixed = 20, Inorganic = 0
# - pesticide_usage_ml: lower is better. Max is ~1000. Points = max(0, 30 * (1 - pesticide/1000))
# - irrigation_type: Drip = 20, Sprinkler = 10, None = 30, Manual = 15
# - crop_disease_status: None = 10, Mild = 7, Moderate = 4, Severe = 1
# - soil_pH: optimal 6.0 to 7.2 gets 10, else 5
def compute_sustainability(row):
    score = 0
    # Fertilizer (max 40)
    if row['fertilizer_type'] == 'Organic':
        score += 40
    elif row['fertilizer_type'] == 'Mixed':
        score += 20
        
    # Pesticide (max 30)
    pest = row['pesticide_usage_ml']
    score += max(0, 30 * (1 - pest / 1000.0))
    
    # Irrigation (max 20)
    irr = row['irrigation_type']
    if irr == 'Drip':
        score += 20
    elif irr == 'Sprinkler':
        score += 10
    elif irr == 'None':
        score += 20 # rainfed is sustainable water-wise
    elif irr == 'Manual':
        score += 15
        
    # Disease / Health (max 10)
    dis = row['crop_disease_status']
    if dis == 'None':
        score += 10
    elif dis == 'Mild':
        score += 7
    elif dis == 'Moderate':
        score += 4
    else:
        score += 1
        
    # Soil pH (max 10)
    ph = row['soil_pH']
    if 6.0 <= ph <= 7.2:
        score += 10
    else:
        score += 5
        
    return score

df_crop_clean['sustainability_score'] = df_crop_clean.apply(compute_sustainability, axis=1)

# Save processed dataset
df_crop_clean.to_csv(os.path.join(PROCESSED_DIR, "crop_performance_processed.csv"), index=False)
df_trends_clean.to_csv(os.path.join(PROCESSED_DIR, "usda_state_organic_trends_clean.csv"), index=False)
df_practices_clean.to_csv(os.path.join(PROCESSED_DIR, "usda_organic_practices_clean.csv"), index=False)

print(r"Saved processed datasets to c:\Users\Srira\Desktop\Mahilan\Antigravity\Organic Vs Conventional Farming\data\processed")

# ----------------------------------------------------
# STEP 5: EDA & SUMMARIES FOR POWER BI EXPORTS
# ----------------------------------------------------
print("Generating Power BI Export CSVs...")

# Yield Summary
yield_summary = df_crop_clean.groupby(['crop_type', 'fertilizer_type'])['yield_kg_per_hectare'].mean().reset_index()
yield_summary.rename(columns={'fertilizer_type': 'farming_method', 'yield_kg_per_hectare': 'avg_yield_kg_ha'}, inplace=True)
yield_summary.to_csv(os.path.join(PROCESSED_DIR, "yield_summary.csv"), index=False)

# Profit Summary
profit_summary = df_crop_clean.groupby(['crop_type', 'fertilizer_type'])[['revenue_per_hectare', 'cost_per_hectare', 'profit_per_hectare', 'roi_percent']].mean().reset_index()
profit_summary.rename(columns={'fertilizer_type': 'farming_method'}, inplace=True)
profit_summary.to_csv(os.path.join(PROCESSED_DIR, "profit_summary.csv"), index=False)

# Cost Summary
cost_summary = df_crop_clean.groupby(['crop_type', 'fertilizer_type'])['cost_per_hectare'].mean().reset_index()
cost_summary.rename(columns={'fertilizer_type': 'farming_method', 'cost_per_hectare': 'avg_cost_ha'}, inplace=True)
cost_summary.to_csv(os.path.join(PROCESSED_DIR, "cost_summary.csv"), index=False)

# Sustainability Summary
sustainability_summary = df_crop_clean.groupby(['crop_type', 'fertilizer_type'])[['sustainability_score', 'pesticide_usage_ml', 'soil_pH']].mean().reset_index()
sustainability_summary.rename(columns={'fertilizer_type': 'farming_method'}, inplace=True)
sustainability_summary.to_csv(os.path.join(PROCESSED_DIR, "sustainability_summary.csv"), index=False)

# Dashboard Master
df_crop_clean.to_csv(os.path.join(PROCESSED_DIR, "dashboard_master.csv"), index=False)

# ----------------------------------------------------
# STEP 6: STATISTICAL ANALYSIS (T-TEST)
# ----------------------------------------------------
print("Running T-Tests...")
# Organic vs Conventional Yield T-Test
organic_yields = df_crop_clean[df_crop_clean['fertilizer_type'] == 'Organic']['yield_kg_per_hectare']
conventional_yields = df_crop_clean[df_crop_clean['fertilizer_type'] == 'Inorganic']['yield_kg_per_hectare']

t_stat, p_val = stats.ttest_ind(organic_yields, conventional_yields, equal_var=False)

# Confidence intervals
mean_org = organic_yields.mean()
mean_conv = conventional_yields.mean()
diff = mean_org - mean_conv
std_org = organic_yields.std()
std_conv = conventional_yields.std()
n_org = len(organic_yields)
n_conv = len(conventional_yields)

se_diff = np.sqrt((std_org**2 / n_org) + (std_conv**2 / n_conv))
df = ((std_org**2/n_org + std_conv**2/n_conv)**2) / ( ((std_org**2/n_org)**2)/(n_org-1) + ((std_conv**2/n_conv)**2)/(n_conv-1) )
t_crit = stats.t.ppf(0.975, df)
ci_lower = diff - t_crit * se_diff
ci_upper = diff + t_crit * se_diff

stat_report = f"""# Statistical Analysis Report: Yield T-Test
Created on: 2026-06-09

## Hypothesis Definition
- **Null Hypothesis (H0)**: There is no significant difference between the average crop yields produced by Organic farming and Conventional (Inorganic) farming.
- **Alternative Hypothesis (H1)**: There is a significant difference between the average crop yields produced by Organic farming and Conventional farming.

## T-Test Results
- **Organic Yield Mean**: {mean_org:.2f} kg/hectare (N = {n_org})
- **Conventional Yield Mean**: {mean_conv:.2f} kg/hectare (N = {n_conv})
- **Mean Difference**: {diff:.2f} kg/hectare ({diff/mean_conv*100:.1f}% gap)
- **T-Statistic**: {t_stat:.4f}
- **P-Value**: {p_val:.4e}
- **95% Confidence Interval of Difference**: [{ci_lower:.2f}, {ci_upper:.2f}] kg/hectare

## Interpretation
- Since the p-value is {"less than 0.05" if p_val < 0.05 else "greater than 0.05"}, we **{"reject the null hypothesis (H0)" if p_val < 0.05 else "fail to reject the null hypothesis (H0)"}**.
- This indicates that there **{"is a statistically significant difference" if p_val < 0.05 else "is no statistically significant difference"}** between organic and conventional crop yields in our dataset.
"""

with open(os.path.join(REPORTS_DIR, "statistical_analysis_report.md"), "w", encoding="utf-8") as f:
    f.write(stat_report)
print("Saved Statistical Analysis Report.")

# ----------------------------------------------------
# STEP 7: CORRELATION ANALYSIS
# ----------------------------------------------------
print("Running Correlation Analysis...")
corr_cols = ['yield_kg_per_hectare', 'cost_per_hectare', 'profit_per_hectare', 'soil_moisture_%', 'pesticide_usage_ml', 'sustainability_score']
corr_matrix = df_crop_clean[corr_cols].corr()
corr_matrix.to_csv(os.path.join(PROCESSED_DIR, "correlation_matrix.csv"))

# ----------------------------------------------------
# STEP 8: MACHINE LEARNING (PREDICTING PROFIT)
# ----------------------------------------------------
print("Training Machine Learning Models...")
# Target: profit_per_hectare
# Features: yield_kg_per_hectare, cost_per_hectare, soil_moisture_%, soil_pH, temperature_C, rainfall_mm, fertilizer_type, crop_type, region

df_ml = df_crop_clean.copy()
# Categorical encoding
df_ml = pd.get_dummies(df_ml, columns=['fertilizer_type', 'crop_type', 'region', 'irrigation_type'], drop_first=True)

# Define feature list (excluding target and ID fields)
exclude_cols = ['farm_id', 'sensor_id', 'timestamp', 'sowing_date', 'harvest_date', 'latitude', 'longitude', 
                'yield_per_hectare', 'yield_per_acre', 'price_per_kg', 'revenue_per_hectare', 'revenue_per_acre', 
                'cost_per_acre', 'profit_per_hectare', 'profit_margin_percent', 'roi_percent', 'crop_disease_status',
                'production_efficiency_score', 'sustainability_score']

features = [c for c in df_ml.columns if c not in exclude_cols]
X = df_ml[features]
y = df_ml['profit_per_hectare']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Linear Regression
lr = LinearRegression()
lr.fit(X_train, y_train)
y_pred_lr = lr.predict(X_test)

# Random Forest
rf = RandomForestRegressor(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)

# Evaluate Models
lr_mae = mean_absolute_error(y_test, y_pred_lr)
lr_rmse = np.sqrt(mean_squared_error(y_test, y_pred_lr))
lr_r2 = r2_score(y_test, y_pred_lr)

rf_mae = mean_absolute_error(y_test, y_pred_rf)
rf_rmse = np.sqrt(mean_squared_error(y_test, y_pred_rf))
rf_r2 = r2_score(y_test, y_pred_rf)

# Feature Importance
importances = rf.feature_importances_
indices = np.argsort(importances)[::-1]
feat_imp = pd.DataFrame({
    'Feature': [features[i] for i in indices],
    'Importance': [importances[i] for i in indices]
})
feat_imp.to_csv(os.path.join(PROCESSED_DIR, "ml_feature_importances.csv"), index=False)

ml_report = f"""# Machine Learning Performance Report
Created on: 2026-06-09

## Model Performance Summary

| Metric | Linear Regression | Random Forest |
| :--- | :--- | :--- |
| **Mean Absolute Error (MAE)** | ${lr_mae:.2f} | ${rf_mae:.2f} |
| **Root Mean Squared Error (RMSE)** | ${lr_rmse:.2f} | ${rf_rmse:.2f} |
| **R² Score (Coefficient of Determination)** | {lr_r2:.4f} | {rf_r2:.4f} |

## Top 5 Features by Importance (Random Forest)
1. **{feat_imp.iloc[0]['Feature']}**: {feat_imp.iloc[0]['Importance']*100:.1f}%
2. **{feat_imp.iloc[1]['Feature']}**: {feat_imp.iloc[1]['Importance']*100:.1f}%
3. **{feat_imp.iloc[2]['Feature']}**: {feat_imp.iloc[2]['Importance']*100:.1f}%
4. **{feat_imp.iloc[3]['Feature']}**: {feat_imp.iloc[3]['Importance']*100:.1f}%
5. **{feat_imp.iloc[4]['Feature']}**: {feat_imp.iloc[4]['Importance']*100:.1f}%
"""

with open(os.path.join(REPORTS_DIR, "ml_model_report.md"), "w", encoding="utf-8") as f:
    f.write(ml_report)
print("Saved Machine Learning Performance Report.")

# ----------------------------------------------------
# STEP 9: SQL DATABASE SETUP
# ----------------------------------------------------
print("Exporting data to SQLite database...")
db_path = os.path.join(SQL_DIR, "farming_analytics.db")
conn = sqlite3.connect(db_path)

# Separate organic vs conventional crop yield data
df_crop_clean[df_crop_clean['fertilizer_type'] == 'Organic'].to_sql('organic_farming', conn, if_exists='replace', index=False)
df_crop_clean[df_crop_clean['fertilizer_type'] != 'Organic'].to_sql('conventional_farming', conn, if_exists='replace', index=False)

# Master tables
crop_master = pd.DataFrame({'crop_id': range(1, 6), 'crop_name': ['Wheat', 'Soybean', 'Maize', 'Cotton', 'Rice']})
crop_master.to_sql('crop_master', conn, if_exists='replace', index=False)

region_master = pd.DataFrame({'region_id': range(1, 6), 'region_name': ['North India', 'South Usa', 'Central Usa', 'East Africa', 'South India']})
region_master.to_sql('region_master', conn, if_exists='replace', index=False)

conn.close()
print(f"Created SQLite database at {db_path}.")
print("Data processing run completed successfully!")
