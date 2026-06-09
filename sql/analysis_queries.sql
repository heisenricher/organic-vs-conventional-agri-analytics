-- SQLite Analytical Queries for Farming Performance Analytics

-- 1. Top Profitable Crops (comparing average profit and ROI across methods)
SELECT 
    crop_type,
    fertilizer_type AS farming_method,
    ROUND(AVG(profit_per_hectare), 2) AS avg_profit_usd_ha,
    ROUND(AVG(roi_percent), 2) AS avg_roi_percent,
    ROUND(AVG(profit_margin_percent), 2) AS avg_profit_margin_percent
FROM (
    SELECT crop_type, fertilizer_type, profit_per_hectare, roi_percent, profit_margin_percent FROM organic_farming
    UNION ALL
    SELECT crop_type, fertilizer_type, profit_per_hectare, roi_percent, profit_margin_percent FROM conventional_farming
)
GROUP BY crop_type, fertilizer_type
ORDER BY avg_profit_usd_ha DESC;

-- 2. Highest Yield Crops
SELECT 
    crop_type,
    fertilizer_type AS farming_method,
    ROUND(AVG(yield_kg_per_hectare), 2) AS avg_yield_kg_ha,
    ROUND(MIN(yield_kg_per_hectare), 2) AS min_yield_kg_ha,
    ROUND(MAX(yield_kg_per_hectare), 2) AS max_yield_kg_ha
FROM (
    SELECT crop_type, fertilizer_type, yield_kg_per_hectare FROM organic_farming
    UNION ALL
    SELECT crop_type, fertilizer_type, yield_kg_per_hectare FROM conventional_farming
)
GROUP BY crop_type, fertilizer_type
ORDER BY avg_yield_kg_ha DESC;

-- 3. Most Cost Efficient Crops (Production efficiency score)
SELECT 
    crop_type,
    fertilizer_type AS farming_method,
    ROUND(AVG(cost_per_hectare), 2) AS avg_cost_usd_ha,
    ROUND(AVG(production_efficiency_score), 2) AS avg_efficiency_score
FROM (
    SELECT crop_type, fertilizer_type, cost_per_hectare, production_efficiency_score FROM organic_farming
    UNION ALL
    SELECT crop_type, fertilizer_type, cost_per_hectare, production_efficiency_score FROM conventional_farming
)
GROUP BY crop_type, fertilizer_type
ORDER BY avg_efficiency_score DESC;

-- 4. Regional Performance Comparison
SELECT 
    region,
    fertilizer_type AS farming_method,
    ROUND(AVG(yield_kg_per_hectare), 2) AS avg_yield_kg_ha,
    ROUND(AVG(profit_per_hectare), 2) AS avg_profit_usd_ha,
    ROUND(AVG(sustainability_score), 2) AS avg_sustainability_score
FROM (
    SELECT region, fertilizer_type, yield_kg_per_hectare, profit_per_hectare, sustainability_score FROM organic_farming
    UNION ALL
    SELECT region, fertilizer_type, yield_kg_per_hectare, profit_per_hectare, sustainability_score FROM conventional_farming
)
GROUP BY region, fertilizer_type
ORDER BY region, avg_profit_usd_ha DESC;

-- 5. Sustainability Score Ranking
SELECT 
    crop_type,
    fertilizer_type AS farming_method,
    ROUND(AVG(sustainability_score), 2) AS avg_sustainability_score,
    ROUND(AVG(pesticide_usage_ml), 2) AS avg_pesticide_ml_ha,
    ROUND(AVG(soil_pH), 2) AS avg_soil_pH
FROM (
    SELECT crop_type, fertilizer_type, sustainability_score, pesticide_usage_ml, soil_pH FROM organic_farming
    UNION ALL
    SELECT crop_type, fertilizer_type, sustainability_score, pesticide_usage_ml, soil_pH FROM conventional_farming
)
GROUP BY crop_type, fertilizer_type
ORDER BY avg_sustainability_score DESC;
