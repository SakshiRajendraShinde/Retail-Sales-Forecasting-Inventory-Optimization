import sys
import os

# Add project root directory to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
import numpy as np

from src.data_preprocessing import load_data, clean_data
from src.feature_engineering import create_features
from src.forecasting import train_model, predict
from src.inventory import calculate_inventory_advanced

ss, rop, eoq, oq = calculate_inventory_advanced(predictions, lead_time) 


# ----------------------------------
# 🛒 APP TITLE
# ----------------------------------
st.set_page_config(page_title="Retail Forecasting System", layout="wide")

st.title("🛒 Smart Retail Forecast & Inventory System")

# ----------------------------------
# 📥 LOAD DATA
# ----------------------------------
df = load_data("data/raw/sales.csv")
df = clean_data(df)

# ----------------------------------
# 🎛️ SIDEBAR INPUTS
# ----------------------------------
st.sidebar.header("⚙️ User Inputs")

product_id = st.sidebar.selectbox(
    "Select Product ID",
    sorted(df["product_id"].unique())
)

lead_time = st.sidebar.slider(
    "Lead Time (days)",
    min_value=1,
    max_value=30,
    value=7
)

# ----------------------------------
# 🔍 FILTER DATA
# ----------------------------------
df_product = df[df["product_id"] == product_id]

# ----------------------------------
# ⚙️ FEATURE ENGINEERING
# ----------------------------------
df_feat = create_features(df_product)

# Safety check
if df_feat.empty:
    st.warning("⚠️ Not enough data after feature engineering. Try another product.")
    st.stop()

X = df_feat[["lag_1", "lag_7", "rolling_mean"]]
y = df_feat["sales"]

# ----------------------------------
# 🤖 MODEL TRAINING
# ----------------------------------
model = train_model(X, y)

# ----------------------------------
# 📈 PREDICTIONS
# ----------------------------------
predictions = predict(model, X)

# ----------------------------------
# 📦 INVENTORY CALCULATION
# ----------------------------------
# graphs
st.line_chart(...)

# ----------------------------------
# 📊 DASHBOARD LAYOUT
# ----------------------------------

# ===== ROW 1: SALES TREND =====
st.subheader("📈 Sales Trend")
st.line_chart(df_product.set_index("date")["sales"])

# ----------------------------------
# 📦 ADVANCED INVENTORY SECTION
# ----------------------------------

from src.inventory import calculate_inventory_advanced

ss, rop, eoq, oq = calculate_inventory_advanced(predictions, lead_time)

st.subheader("📦 Advanced Inventory Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Safety Stock", f"{round(ss,2)}")

with col2:
    st.metric("Reorder Point", f"{round(rop,2)}")

with col3:
    st.metric("EOQ", f"{round(eoq,2)}")

with col4:
    st.metric("Order Quantity", f"{round(oq,2)}")

# ----------------------------------
# 📊 BUSINESS KPIs
# ----------------------------------

st.subheader("📊 Business KPIs")

avg_demand = np.mean(predictions)
demand_variability = np.std(predictions)

col1, col2 = st.columns(2)

with col1:
    st.metric("Avg Demand", round(avg_demand,2))

with col2:
    st.metric("Demand Variability", round(demand_variability,2))

# ----------------------------------
# 📦 PRODUCT COMPARISON
# ----------------------------------

st.subheader("📦 Product Comparison")

summary = df.groupby("product_id")["sales"].mean().reset_index()

st.bar_chart(summary.set_index("product_id"))

# ===== ROW 2: PREDICTIONS =====
st.subheader("🤖 Actual vs Predicted")

pred_df = pd.DataFrame({
    "Actual": y.values,
    "Predicted": predictions
})

st.line_chart(pred_df)

# ----------------------------------
# 📦 INVENTORY SECTION (UPDATED)
# ----------------------------------
st.subheader("📦 Inventory Metrics")

col1, col2 = st.columns(2)

with col1:
    st.metric("Safety Stock", f"{round(ss, 2)} units")

with col2:
    st.metric("Reorder Point", f"{round(rop, 2)} units")

# ----------------------------------
# 📊 DETAILED TABLE
# ----------------------------------
result_df = pd.DataFrame({
    "Metric": ["Safety Stock", "Reorder Point"],
    "Value": [round(ss, 2), round(rop, 2)]
})

st.subheader("📊 Detailed Inventory Table")
st.dataframe(result_df)

# ----------------------------------
# 📥 DOWNLOAD BUTTON
# ----------------------------------
csv = result_df.to_csv(index=False).encode('utf-8')

st.download_button(
    label="📥 Download Inventory Report",
    data=csv,
    file_name='inventory_report.csv',
    mime='text/csv',
)

# ----------------------------------
# ✅ SUCCESS MESSAGE
# ----------------------------------
st.success("✅ Recommendation Generated Successfully!")
 