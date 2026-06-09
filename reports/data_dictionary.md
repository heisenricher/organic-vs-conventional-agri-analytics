# Data Dictionary

This data dictionary provides definitions, data types, and business meanings for each column in the final processed crop performance dataset (`crop_performance_processed.csv`).

---

## 1. Crop Performance Dataset

| Column Name | Description | Data Type | Missing Values | Business Meaning |
| :--- | :--- | :--- | :--- | :--- |
| **farm_id** | Unique identifier for each farm record | String | None | Used to track unique agricultural properties |
| **region** | Geographic region where the crop is grown | String | None | Identifies microclimate and soil conditions (e.g. North India, Central USA) |
| **crop_type** | Type of crop grown | String | None | Crop name (Wheat, Soybean, Maize, Cotton, Rice) |
| **soil_moisture_%** | Soil moisture percentage recorded by sensors | Float | None | Measures irrigation adequacy and soil hydration |
| **soil_pH** | Potential hydrogen level of the soil | Float | None | Indicates soil acidity or alkalinity (neutral is ideal) |
| **temperature_C** | Ambient temperature during cultivation | Float | None | Tracks thermal exposure of the crops |
| **rainfall_mm** | Cumulative rainfall in millimeters | Float | None | Tracks natural water supply to the crops |
| **humidity_%** | Average relative humidity percentage | Float | None | Climatic factor affecting transpiration and disease risks |
| **sunlight_hours** | Total daily sunlight exposure hours | Float | None | Crucial factor for crop photosynthesis and development |
| **irrigation_type** | Method used to supply water | String | None | Tracks water delivery technology (Drip, Sprinkler, Manual, None) |
| **fertilizer_type** | Main fertilizing method applied | String | None | Key segment variable: Organic, Inorganic, or Mixed |
| **pesticide_usage_ml** | Volume of chemical or bio-pesticide applied | Float | None | Resource input quantity |
| **sowing_date** | Date when seed sowing began | Datetime | None | Sowing timeline |
| **harvest_date** | Date when harvesting occurred | Datetime | None | Harvesting timeline |
| **total_days** | Total lifespan of the crop in days | Integer | None | Cultivation duration |
| **yield_kg_per_hectare** | Crop yield in kilograms per hectare | Float | None | Core productivity metric |
| **yield_per_acre** | Crop yield in kilograms per acre | Float | None | U.S. customary equivalent of productivity |
| **price_per_kg** | Selling price of the crop per kilogram in USD | Float | None | Base price plus organic premium when applicable |
| **revenue_per_hectare** | Crop revenue per hectare (Yield * Price) | Float | None | Gross earnings |
| **revenue_per_acre** | Crop revenue per acre | Float | None | U.S. customary gross earnings |
| **cost_per_hectare** | Total production cost per hectare in USD | Float | None | Combined cost of seeds, fertilizers, pesticides, labor, and irrigation |
| **cost_per_acre** | Total production cost per acre in USD | Float | None | U.S. customary cost of cultivation |
| **profit_per_hectare** | Net profit generated per hectare in USD | Float | None | Net financial margin of the farm |
| **profit_margin_percent** | Profit as a percentage of gross revenue | Float | None | Financial efficiency metric |
| **roi_percent** | Return on investment percentage (Profit / Cost) | Float | None | Capital efficiency metric |
| **production_efficiency_score** | Yield per unit of production cost | Float | None | Efficiency of input conversion (0-100 score) |
| **sustainability_score** | Multi-factor environmental sustainability index | Float | None | Consolidated sustainability score based on inputs (0-100) |
