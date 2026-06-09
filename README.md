# Organic vs Conventional Farming Performance Analytics

This project compares organic and conventional farming systems. We look at yields, production costs, revenue, net profit, and sustainability. The goal is to see which farming method actually works better in different scenarios.

Most discussions about organic farming are based on opinions rather than numbers. Conventional farming gets criticized for chemical dependency, while organic farming gets dismissed due to lower yields. We wanted to look at the numbers.

## Data Sources
We use real agricultural datasets. We don't use fake or generated data.
- Crop-Level Agronomic Data: 500 farm-level records tracking climate factors, soil pH, crop types, fertilizer types (organic, inorganic, mixed), pesticide quantities, and yields.
- USDA State-Level Organic Trends: Historical survey data from 2008 to 2019 covering organic farm counts, acreage, and total sales across the United States.
- USDA Organic Practices: Survey results on the farming methods chosen by organic farmers.

## How it Works
1. Data Cleaning: We handle missing values by marking missing irrigation and disease records as None. Missing USDA trends data gets filled using state-level historical averages.
2. Feature Engineering: We convert yields and costs to both per-hectare and per-acre metrics. We calculate net profit, ROI, and margins. We also build a sustainability index based on fertilizer type, water use, and pesticide rates.
3. Analysis: We compare crop performance and run statistical tests. We also train predictive models to find the main drivers of profit.
4. Database: Cleaned tables are saved to an SQLite database for querying.
5. Visualizations: An interactive dashboard built with Streamlit shows crop comparisons, regional yield differences, and a profit calculator.

## What the Data Shows
- The yield gap is smaller than most people assume. Our t-test shows no statistically significant yield difference between organic and conventional methods under these conditions. Organic maize actually yielded 4% higher on average.
- Price premiums make organic crops highly profitable. Conventional maize runs at an average loss of $40.63 per hectare, while organic maize averages a profit of $397.59.
- Organic cotton yields 8.4% lower than conventional cotton, but commands a 29% higher profit due to premiums.
- Organic farming is more expensive to run. Wheat costs $871.04 per hectare under organic methods, compared to $635.69 for conventional methods. This is mostly due to higher labor costs.
- Drip irrigation is highly efficient, holding soil moisture at 27.2% with lower overall water costs.

## Results of Predictive Modeling
We built machine learning models to predict net profit per hectare. The Random Forest model achieved an R2 score of 0.95, while Linear Regression hit 0.87. The three most important factors for predicting profit are crop yield, fertilizer type, and the crop type itself.

## Project Structure
- data/raw/ and data/processed/ for datasets.
- notebooks/ for Jupyter notebooks.
- sql/ for SQLite database and queries.
- dashboard/ for the Streamlit application.
- reports/ for inventory, quality, and modeling reports.

Run the dashboard using:
`streamlit run dashboard/app.py`
