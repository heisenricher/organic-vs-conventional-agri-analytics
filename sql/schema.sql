-- SQLite Schema Definition for Organic vs Conventional Farming Performance Analytics

-- 1. Crop Master Table
CREATE TABLE IF NOT EXISTS crop_master (
    crop_id INTEGER PRIMARY KEY,
    crop_name TEXT NOT NULL UNIQUE
);

-- 2. Region Master Table
CREATE TABLE IF NOT EXISTS region_master (
    region_id INTEGER PRIMARY KEY,
    region_name TEXT NOT NULL UNIQUE
);

-- 3. Organic Farming Performance Table
CREATE TABLE IF NOT EXISTS organic_farming (
    farm_id TEXT PRIMARY KEY,
    region TEXT,
    crop_type TEXT,
    soil_moisture_percent REAL,
    soil_pH REAL,
    temperature_C REAL,
    rainfall_mm REAL,
    humidity_percent REAL,
    sunlight_hours REAL,
    irrigation_type TEXT,
    fertilizer_type TEXT,
    pesticide_usage_ml REAL,
    sowing_date TEXT,
    harvest_date TEXT,
    total_days INTEGER,
    yield_kg_per_hectare REAL,
    sensor_id TEXT,
    timestamp TEXT,
    latitude REAL,
    longitude REAL,
    NDVI_index REAL,
    crop_disease_status TEXT,
    price_per_kg REAL,
    revenue_per_hectare REAL,
    cost_per_hectare REAL,
    profit_per_hectare REAL,
    profit_margin_percent REAL,
    roi_percent REAL,
    cost_per_acre REAL,
    revenue_per_acre REAL,
    production_efficiency_score REAL,
    sustainability_score REAL,
    FOREIGN KEY (crop_type) REFERENCES crop_master(crop_name),
    FOREIGN KEY (region) REFERENCES region_master(region_name)
);

-- 4. Conventional Farming Performance Table
CREATE TABLE IF NOT EXISTS conventional_farming (
    farm_id TEXT PRIMARY KEY,
    region TEXT,
    crop_type TEXT,
    soil_moisture_percent REAL,
    soil_pH REAL,
    temperature_C REAL,
    rainfall_mm REAL,
    humidity_percent REAL,
    sunlight_hours REAL,
    irrigation_type TEXT,
    fertilizer_type TEXT,
    pesticide_usage_ml REAL,
    sowing_date TEXT,
    harvest_date TEXT,
    total_days INTEGER,
    yield_kg_per_hectare REAL,
    sensor_id TEXT,
    timestamp TEXT,
    latitude REAL,
    longitude REAL,
    NDVI_index REAL,
    crop_disease_status TEXT,
    price_per_kg REAL,
    revenue_per_hectare REAL,
    cost_per_hectare REAL,
    profit_per_hectare REAL,
    profit_margin_percent REAL,
    roi_percent REAL,
    cost_per_acre REAL,
    revenue_per_acre REAL,
    production_efficiency_score REAL,
    sustainability_score REAL,
    FOREIGN KEY (crop_type) REFERENCES crop_master(crop_name),
    FOREIGN KEY (region) REFERENCES region_master(region_name)
);
