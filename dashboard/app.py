import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os

st.set_page_config(
    page_title="Farming Performance Analytics",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load data
PROCESSED_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'processed')
df_crop = pd.read_csv(os.path.join(PROCESSED_DIR, 'crop_performance_processed.csv'))
df_trends = pd.read_csv(os.path.join(PROCESSED_DIR, 'usda_state_organic_trends_clean.csv'))

# Sidebar navigation
st.sidebar.markdown("# 🌱 Navigation")
page = st.sidebar.radio("Go to:", [
    "Executive Overview", 
    "Yield Analytics", 
    "Profitability Analytics", 
    "Sustainability Analytics", 
    "Geographic Analysis",
    "Predictive Analytics"
])

# Sidebar filter
st.sidebar.markdown("---")
st.sidebar.markdown("### 🎛️ Filters")
selected_crops = st.sidebar.multiselect("Select Crops:", df_crop['crop_type'].unique(), default=list(df_crop['crop_type'].unique()))
selected_methods = st.sidebar.multiselect("Select Farming Methods:", df_crop['fertilizer_type'].unique(), default=list(df_crop['fertilizer_type'].unique()))

# Filter dataset
df_filtered = df_crop[(df_crop['crop_type'].isin(selected_crops)) & (df_crop['fertilizer_type'].isin(selected_methods))]

# ----------------------------------------------------
# PAGE 1: EXECUTIVE OVERVIEW
# ----------------------------------------------------
if page == "Executive Overview":
    st.title("🌱 Organic vs Conventional Farming Performance Analytics")
    st.markdown("### Yield, Cost, Profitability and Sustainability Analysis")
    st.markdown("---")
    
    # KPIs
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Farms Analyzed", f"{len(df_filtered)}")
    with col2:
        st.metric("Average Yield", f"{df_filtered['yield_kg_per_hectare'].mean():.1f} kg/ha")
    with col3:
        st.metric("Average Profit", f"${df_filtered['profit_per_hectare'].mean():.2f}/ha")
    with col4:
        st.metric("Average ROI", f"{df_filtered['roi_percent'].mean():.1f}%")
        
    st.markdown("---")
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("### Yield vs Profitability Trade-off")
        fig = px.scatter(
            df_filtered, 
            x='yield_kg_per_hectare', 
            y='profit_per_hectare', 
            color='fertilizer_type',
            hover_data=['crop_type', 'region'],
            title="Yield vs Profit per Hectare",
            labels={'yield_kg_per_hectare': 'Yield (kg/ha)', 'profit_per_hectare': 'Profit (USD/ha)'}
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with col_b:
        st.markdown("### Sustainability Distribution")
        fig2 = px.box(
            df_filtered,
            x='fertilizer_type',
            y='sustainability_score',
            color='fertilizer_type',
            title="Sustainability Score by Farming Method"
        )
        st.plotly_chart(fig2, use_container_width=True)

# ----------------------------------------------------
# PAGE 2: YIELD ANALYTICS
# ----------------------------------------------------
elif page == "Yield Analytics":
    st.title("🌾 Yield Comparison & Regional Performance")
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Average Yield by Crop Type")
        fig = px.bar(
            df_filtered.groupby(['crop_type', 'fertilizer_type'])['yield_kg_per_hectare'].mean().reset_index(),
            x='crop_type',
            y='yield_kg_per_hectare',
            color='fertilizer_type',
            barmode='group',
            title="Yield Comparison (kg/ha)",
            labels={'yield_kg_per_hectare': 'Yield (kg/ha)', 'crop_type': 'Crop'}
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with col2:
        st.markdown("### Yield Distribution by Farming Method")
        fig2 = px.violin(
            df_filtered,
            x='fertilizer_type',
            y='yield_kg_per_hectare',
            color='fertilizer_type',
            box=True,
            title="Yield Spread by Method"
        )
        st.plotly_chart(fig2, use_container_width=True)
        
    st.markdown("### Regional Yield Comparison")
    fig3 = px.bar(
        df_filtered.groupby(['region', 'fertilizer_type'])['yield_kg_per_hectare'].mean().reset_index(),
        x='region',
        y='yield_kg_per_hectare',
        color='fertilizer_type',
        barmode='group',
        title="Regional Average Yields"
    )
    st.plotly_chart(fig3, use_container_width=True)

# ----------------------------------------------------
# PAGE 3: PROFITABILITY ANALYTICS
# ----------------------------------------------------
elif page == "Profitability Analytics":
    st.title("💰 Profitability, ROI & Cost breakdown")
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Average Profit per Hectare")
        fig = px.bar(
            df_filtered.groupby(['crop_type', 'fertilizer_type'])['profit_per_hectare'].mean().reset_index(),
            x='crop_type',
            y='profit_per_hectare',
            color='fertilizer_type',
            barmode='group',
            title="Net Profit Comparison ($/ha)",
            labels={'profit_per_hectare': 'Profit (USD/ha)', 'crop_type': 'Crop'}
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with col2:
        st.markdown("### Return on Investment (ROI %)")
        fig2 = px.bar(
            df_filtered.groupby(['crop_type', 'fertilizer_type'])['roi_percent'].mean().reset_index(),
            x='crop_type',
            y='roi_percent',
            color='fertilizer_type',
            barmode='group',
            title="Average ROI % Comparison",
            labels={'roi_percent': 'ROI %', 'crop_type': 'Crop'}
        )
        st.plotly_chart(fig2, use_container_width=True)
        
    st.markdown("### Cost Component breakdown")
    cost_data = df_filtered.groupby('fertilizer_type')[['cost_per_hectare', 'pesticide_usage_ml']].mean().reset_index()
    fig3 = px.bar(
        cost_data,
        x='fertilizer_type',
        y='cost_per_hectare',
        color='fertilizer_type',
        title="Average Cost per Hectare Comparison"
    )
    st.plotly_chart(fig3, use_container_width=True)

# ----------------------------------------------------
# PAGE 4: SUSTAINABILITY ANALYTICS
# ----------------------------------------------------
elif page == "Sustainability Analytics":
    st.title("🍀 Sustainability & Resource Usage")
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Water Usage (Soil Moisture & Irrigation)")
        fig = px.box(
            df_filtered,
            x='fertilizer_type',
            y='soil_moisture_%',
            color='fertilizer_type',
            title="Soil Moisture (%) Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with col2:
        st.markdown("### Chemical Pesticide Dependencies")
        fig2 = px.bar(
            df_filtered.groupby('fertilizer_type')['pesticide_usage_ml'].mean().reset_index(),
            x='fertilizer_type',
            y='pesticide_usage_ml',
            color='fertilizer_type',
            title="Average Pesticide Usage (ml/ha)"
        )
        st.plotly_chart(fig2, use_container_width=True)
        
    st.markdown("### Environmental Performance & Sustainability Score")
    fig3 = px.violin(
        df_filtered,
        x='crop_type',
        y='sustainability_score',
        color='fertilizer_type',
        box=True,
        title="Sustainability Scores Across Crops"
    )
    st.plotly_chart(fig3, use_container_width=True)

# ----------------------------------------------------
# PAGE 5: GEOGRAPHIC ANALYSIS
# ----------------------------------------------------
elif page == "Geographic Analysis":
    st.title("🗺️ Geographic Analysis & Organic Adoption")
    st.markdown("---")
    
    st.markdown("### U.S. Organic Farming Adoption Over Time")
    st.markdown("This animated map displays the growth of certified organic farm land area (in thousands of hectares) across the United States from 2008 to 2019.")
    
    # State mapping codes to standard 2-letter postal codes (Plotly choropleth needs state codes)
    state_codes = {
        'Alabama': 'AL', 'Alaska': 'AK', 'Arizona': 'AZ', 'Arkansas': 'AR', 'California': 'CA',
        'Colorado': 'CO', 'Connecticut': 'CT', 'Delaware': 'DE', 'Florida': 'FL', 'Georgia': 'GA',
        'Hawaii': 'HI', 'Idaho': 'ID', 'Illinois': 'IL', 'Indiana': 'IN', 'Iowa': 'IA',
        'Kansas': 'KS', 'Kentucky': 'KY', 'Louisiana': 'LA', 'Maine': 'ME', 'Maryland': 'MD',
        'Massachusetts': 'MA', 'Michigan': 'MI', 'Minnesota': 'MN', 'Mississippi': 'MS',
        'Missouri': 'MO', 'Montana': 'MT', 'Nebraska': 'NE', 'Nevada': 'NV', 'New Hampshire': 'NH',
        'New Jersey': 'NJ', 'New Mexico': 'NM', 'New York': 'NY', 'North Carolina': 'NC',
        'North Dakota': 'ND', 'Ohio': 'OH', 'Oklahoma': 'OK', 'Oregon': 'OR', 'Pennsylvania': 'PA',
        'Rhode Island': 'RI', 'South Carolina': 'SC', 'South Dakota': 'SD', 'Tennessee': 'TN',
        'Texas': 'TX', 'Utah': 'UT', 'Vermont': 'VT', 'Virginia': 'VA', 'Washington': 'WA',
        'West Virginia': 'WV', 'Wisconsin': 'WI', 'Wyoming': 'WY'
    }
    
    df_trends_map = df_trends.copy()
    df_trends_map['state_code'] = df_trends_map['state'].map(state_codes)
    # Filter out states that didn't map correctly (if any)
    df_trends_map = df_trends_map.dropna(subset=['state_code'])
    df_trends_map = df_trends_map.sort_values('year')
    
    # Animated choropleth map
    fig = px.choropleth(
        df_trends_map,
        locations="state_code",
        locationmode="USA-states",
        color="farm_kha",
        hover_name="state",
        animation_frame="year",
        scope="usa",
        color_continuous_scale="Viridis",
        title="U.S. Organic Farmland Area (1,000 Hectares)",
        labels={'farm_kha': 'Area (1,000 ha)', 'year': 'Year'}
    )
    fig.update_layout(
        geo_scope='usa',
        height=600
    )
    st.plotly_chart(fig, use_container_width=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Total Sales Trend ($ Millions)")
        fig2 = px.choropleth(
            df_trends_map[df_trends_map['year'] == df_trends_map['year'].max()],
            locations="state_code",
            locationmode="USA-states",
            color="farm_msales",
            hover_name="state",
            scope="usa",
            color_continuous_scale="YlOrRd",
            title=f"Organic Sales Distribution in {df_trends_map['year'].max()} ($ Millions)",
            labels={'farm_msales': 'Sales ($M)'}
        )
        fig2.update_layout(geo_scope='usa')
        st.plotly_chart(fig2, use_container_width=True)
        
    with col2:
        st.markdown("### Top 10 States by Organic Sales")
        top_states = df_trends_map[df_trends_map['year'] == df_trends_map['year'].max()].sort_values('farm_msales', ascending=False).head(10)
        st.dataframe(
            top_states[['state', 'farm_knumber', 'farm_kha', 'farm_msales']].rename(
                columns={
                    'state': 'State', 
                    'farm_knumber': 'Farms (Thousands)', 
                    'farm_kha': 'Area (1,000 ha)', 
                    'farm_msales': 'Sales ($ Millions)'
                }
            ),
            use_container_width=True
        )

# ----------------------------------------------------
# PAGE 6: PREDICTIVE ANALYTICS
# ----------------------------------------------------
elif page == "Predictive Analytics":
    st.title("🔮 Profit Prediction & Feature Importance")
    st.markdown("---")
    
    st.markdown("### Random Forest Feature Importance")
    # Load feature importances
    try:
        feat_imp = pd.read_csv(os.path.join(PROCESSED_DIR, 'ml_feature_importances.csv'))
        fig = px.bar(
            feat_imp,
            x='Importance',
            y='Feature',
            orientation='h',
            title="Top Predictors of Profitability",
            labels={'Importance': 'Relative Importance', 'Feature': 'Model Feature'}
        )
        st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error(f"Could not load feature importances: {e}")
        
    st.markdown("---")
    st.markdown("### 🧮 Interactive Profit Calculator")
    st.markdown("Input agronomic parameters to estimate crop profit based on historical distributions:")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        crop_sel = st.selectbox("Crop Type", df_crop['crop_type'].unique())
        method_sel = st.selectbox("Farming Method", df_crop['fertilizer_type'].unique())
    with col2:
        yield_sel = st.slider("Yield (kg/ha)", int(df_crop['yield_kg_per_hectare'].min()), int(df_crop['yield_kg_per_hectare'].max()), int(df_crop['yield_kg_per_hectare'].mean()))
    with col3:
        soil_moisture = st.slider("Soil Moisture %", int(df_crop['soil_moisture_%'].min()), int(df_crop['soil_moisture_%'].max()), int(df_crop['soil_moisture_%'].mean()))
        
    # Simple heuristic predictor showing estimated cost and revenue
    # In a full app, this would query the loaded scikit-learn model pkl
    # For speed and portability, we use the cost/revenue parameters computed earlier
    prices = {
        'Wheat': {'base_price': 0.25, 'organic_premium': 1.50, 'mixed_premium': 1.20},
        'Soybean': {'base_price': 0.40, 'organic_premium': 1.60, 'mixed_premium': 1.30},
        'Maize': {'base_price': 0.18, 'organic_premium': 1.80, 'mixed_premium': 1.35},
        'Cotton': {'base_price': 1.60, 'organic_premium': 1.40, 'mixed_premium': 1.20},
        'Rice': {'base_price': 0.35, 'organic_premium': 1.70, 'mixed_premium': 1.30}
    }
    base_p = prices.get(crop_sel, {'base_price': 0.30, 'organic_premium': 1.50, 'mixed_premium': 1.25})['base_price']
    prem = prices.get(crop_sel, {'base_price': 0.30, 'organic_premium': 1.50, 'mixed_premium': 1.25})
    if method_sel == 'Organic':
        price = base_p * prem['organic_premium']
        base_c = 650
        fert_c = 0.05 * soil_moisture * 5
        pest_c = 0
        labor_c = 150
    elif method_sel == 'Mixed':
        price = base_p * prem['mixed_premium']
        base_c = 550
        fert_c = 0.10 * soil_moisture * 8
        pest_c = 50
        labor_c = 80
    else:
        price = base_p
        base_c = 550
        fert_c = 0.15 * soil_moisture * 10
        pest_c = 120
        labor_c = 50
        
    est_rev = yield_sel * price
    est_cost = base_c + fert_c + pest_c + labor_c
    est_profit = est_rev - est_cost
    est_roi = (est_profit / est_cost) * 100
    
    st.markdown(f"#### Estimated Financial Metrics:")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Estimated Revenue", f"${est_rev:.2f}/ha")
    c2.metric("Estimated Cost", f"${est_cost:.2f}/ha")
    c3.metric("Estimated Net Profit", f"${est_profit:.2f}/ha")
    c4.metric("Estimated ROI", f"{est_roi:.1f}%")
