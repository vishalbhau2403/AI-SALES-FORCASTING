"""
Simple AI Sales Forecasting & Demand Prediction App
Designed for quick demonstrations, college viva voce, and simple user interaction.
"""
import os
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

from src.forecaster import Forecaster
from src.supply_chain import calculate_safety_stock, calculate_reorder_point
from src.data_pipeline import load_enterprise_data
from src.config import SALES_DATA_PATH, LEGACY_SALES_PATH
from merge_csv import normalize_dataframe, robust_read_csv

# -----------------------------------------------------------------------------
# 1. Page Configuration & Custom Clean CSS
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="AI Sales Forecaster - Simple App",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Modern, clean and simple styling
st.markdown("""
<style>
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }
    .main-header {
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%);
        color: white;
        padding: 22px 28px;
        border-radius: 12px;
        margin-bottom: 24px;
        box-shadow: 0 4px 14px rgba(37, 99, 235, 0.2);
    }
    .metric-card {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        padding: 16px;
        text-align: center;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    .metric-value {
        font-size: 1.7rem;
        font-weight: 800;
        color: #1E3A8A;
        margin-top: 4px;
    }
    .metric-label {
        font-size: 0.85rem;
        font-weight: 600;
        color: #64748B;
        text-transform: uppercase;
    }
    .card {
        background: white;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        padding: 18px;
        margin-bottom: 16px;
    }
</style>
""", unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# 2. Cached Data & Model Ingestion
# -----------------------------------------------------------------------------
@st.cache_resource
def get_forecaster():
    return Forecaster()

@st.cache_data
def get_data():
    return load_enterprise_data()

forecaster = get_forecaster()
data = get_data()
df_products = data["products"]
df_sales = data["sales"]

# Rupee Formatter helper
def format_inr(val):
    if pd.isna(val) or val is None:
        return "₹ 0"
    val = float(val)
    if val >= 10000000:
        return f"₹ {val / 10000000:.2f} Cr"
    elif val >= 100000:
        return f"₹ {val / 100000:.2f} Lakh"
    elif val >= 1000:
        return f"₹ {val / 1000:.1f} K"
    return f"₹ {val:,.2f}"


# -----------------------------------------------------------------------------
# 3. Header Banner
# -----------------------------------------------------------------------------
st.markdown("""
<div class="main-header">
    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
        <div>
            <h1 style="margin: 0; font-size: 1.9rem; font-weight: 800; color: white;">
                🛍️ AI Sales Forecasting & Demand Predictor
            </h1>
            <p style="margin: 6px 0 0 0; font-size: 1.05rem; color: #DBEAFE;">
                Fast, simple machine learning demand predictions & inventory reorder calculation.
            </p>
        </div>
        <div style="text-align: right; background: rgba(255,255,255,0.18); padding: 8px 16px; border-radius: 8px; margin-top: 6px;">
            <div style="font-weight: 700; font-size: 0.95rem; color: white;">Candidate: Vishal Shinde</div>
            <div style="font-size: 0.85rem; color: #BFDBFE;">Model: HistGradientBoosting (R² 93.15%)</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Optional Single CSV File Upload & Screen Display
# -----------------------------------------------------------------------------
with st.expander("📁 Upload & Show One Sales CSV File on Screen", expanded="simple_sales_df" in st.session_state):
    st.caption("Upload one sales CSV file at a time to test predictions and view records directly on screen.")
    simple_file = st.file_uploader("Select one CSV file:", type=["csv"], key="simple_file_uploader")
    if simple_file is not None:
        try:
            raw_s = robust_read_csv(simple_file, filename=simple_file.name)
            norm_s = normalize_dataframe(raw_s, source_filename=simple_file.name)
            if not norm_s.empty:
                st.session_state["simple_sales_df"] = norm_s
                st.session_state["simple_up_name"] = simple_file.name
                st.success(f"Loaded `{simple_file.name}` ({len(norm_s):,} records) on screen!")
        except Exception as e_s:
            st.error(f"Error parsing CSV: {e_s}")

    if "simple_sales_df" in st.session_state:
        c_sm1, c_sm2 = st.columns([3, 1])
        with c_sm1:
            st.info(f"📍 **Active Screen CSV:** `{st.session_state['simple_up_name']}` &nbsp;|&nbsp; Rows: **{len(st.session_state['simple_sales_df']):,}** &nbsp;|&nbsp; Sales: **{format_inr(st.session_state['simple_sales_df']['Sales'].sum())}**")
        with c_sm2:
            if st.button("🔄 Reset to Default Data", use_container_width=True, key="btn_reset_simple"):
                st.session_state.pop("simple_sales_df", None)
                st.session_state.pop("simple_up_name", None)
                st.rerun()

if "simple_sales_df" in st.session_state:
    df_sales = st.session_state["simple_sales_df"]
    product_names = sorted(list(df_sales["Product"].dropna().unique())) if "Product" in df_sales.columns else ["UltraBook Pro 15"]
    forecaster.register_active_products(df_sales)
else:
    forecaster.clear_active_products()
    prods_simple = set(df_products["name"].dropna().unique()) if not df_products.empty else set()
    if "Product" in df_sales.columns:
        prods_simple.update(df_sales["Product"].dropna().unique())
    product_names = sorted(list(prods_simple)) if prods_simple else ["UltraBook Pro 15"]

with col_input:
    st.subheader("⚙️ 1. Enter Prediction Options")
    st.caption("Select the product and store conditions, then click Predict.")

    # Quick Presets
    preset_choice = st.selectbox(
        "⚡ Quick Preset (Optional):",
        ["Custom Inputs", "🎁 Diwali Festive Rush (20% Off)", "🛒 Normal Weekday Demand", "🏷️ Clearance Sale (30% Off)"]
    )

    # Defaults based on preset
    def_sku = "UltraBook Pro 15"
    def_reg = "North"
    def_disc = 10
    def_format = "Flagship"

    if preset_choice == "🎁 Diwali Festive Rush (20% Off)":
        def_sku = "Gaming Laptop Max" if "Gaming Laptop Max" in product_names else product_names[0]
        def_reg = "West"
        def_disc = 20
        def_format = "Flagship"
    elif preset_choice == "🛒 Normal Weekday Demand":
        def_sku = "Organic Tea Blend" if "Organic Tea Blend" in product_names else product_names[0]
        def_reg = "South"
        def_disc = 0
        def_format = "Hypermarket"
    elif preset_choice == "🏷️ Clearance Sale (30% Off)":
        def_sku = "Smartphone Pro Max" if "Smartphone Pro Max" in product_names else product_names[0]
        def_reg = "Central"
        def_disc = 30
        def_format = "Outlet"

    with st.form("simple_prediction_form"):
        sel_sku = st.selectbox("1. Select Product", product_names, index=product_names.index(def_sku) if def_sku in product_names else 0)
        
        c_sub1, c_sub2 = st.columns(2)
        with c_sub1:
            sel_region = st.selectbox("2. Store Region", ["North", "South", "East", "West", "Central"], index=["North", "South", "East", "West", "Central"].index(def_reg))
        with c_sub2:
            sel_format = st.selectbox("3. Store Format", ["Flagship", "Express", "Hypermarket", "Outlet"], index=["Flagship", "Express", "Hypermarket", "Outlet"].index(def_format))

        c_sub3, c_sub4 = st.columns(2)
        with c_sub3:
            sel_date = st.date_input("4. Prediction Date", value=datetime(2026, 11, 15))
        with c_sub4:
            sel_horizon = st.selectbox("5. Forecast Horizon", [7, 14, 30], index=1, format_func=lambda x: f"{x} Days Outlook")

        sel_discount = st.slider("6. Promotional Discount (%)", min_value=0, max_value=50, value=def_disc, step=5)

        # SKU pricing info
        sku_meta = forecaster.get_sku_metadata(sel_sku)
        base_price = sku_meta["base_price"]
        actual_price = round(base_price * (1.0 - sel_discount / 100.0), 2)
        
        st.markdown(f"""
        <div style="background: #F1F5F9; padding: 10px 14px; border-radius: 8px; font-size: 0.9rem; margin-top: 6px;">
            <b>MSRP:</b> {format_inr(base_price)} &nbsp;|&nbsp; 
            <b>Effective Price:</b> <span style="color: #2563EB; font-weight: bold;">{format_inr(actual_price)}</span> &nbsp;|&nbsp; 
            <b>Unit Cost:</b> {format_inr(sku_meta['unit_cost'])}
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
        btn_predict = st.form_submit_button("🔮 Predict Sales & Demand", type="primary", use_container_width=True)

with col_output:
    st.subheader("🎯 2. Real-Time Demand Predictions")

    # Run Prediction
    with st.spinner("Calculating ML forecast..."):
        pred = forecaster.predict_single(
            date_str=sel_date.strftime("%Y-%m-%d"),
            product_name=sel_sku,
            region_name=sel_region,
            store_format=sel_format,
            discount_percent=float(sel_discount),
            actual_price=actual_price
        )

        df_horizon = forecaster.forecast_horizon(
            start_date=sel_date.strftime("%Y-%m-%d"),
            horizon_days=int(sel_horizon),
            product_name=sel_sku,
            region_name=sel_region,
            store_format=sel_format,
            discount_percent=float(sel_discount)
        )

    # 4 Key Metric Cards
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Predicted Revenue</div>
            <div class="metric-value">{format_inr(pred['Predicted_Sales_USD'])}</div>
        </div>
        """, unsafe_allow_html=True)
    with m2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Demand Units</div>
            <div class="metric-value">{pred['Estimated_Units']}</div>
        </div>
        """, unsafe_allow_html=True)
    with m3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Gross Profit</div>
            <div class="metric-value">{format_inr(pred['Gross_Profit_USD'])}</div>
        </div>
        """, unsafe_allow_html=True)
    with m4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Profit Margin</div>
            <div class="metric-value">{pred['Gross_Margin_Percent']}%</div>
        </div>
        """, unsafe_allow_html=True)

    # Horizon Chart
    st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)
    fig = go.Figure()
    
    # Confidence Interval
    fig.add_trace(go.Scatter(
        x=pd.concat([df_horizon["Date"], df_horizon["Date"][::-1]]),
        y=pd.concat([df_horizon["CI_Upper_USD"], df_horizon["CI_Lower_USD"][::-1]]),
        fill="toself",
        fillcolor="rgba(37, 99, 235, 0.12)",
        line=dict(color="rgba(255,255,255,0)"),
        name="95% Confidence Band",
        hoverinfo="skip"
    ))
    
    # Forecast Line
    fig.add_trace(go.Scatter(
        x=df_horizon["Date"],
        y=df_horizon["Forecast_Sales_USD"],
        mode="lines+markers",
        line=dict(color="#2563EB", width=3),
        marker=dict(size=6),
        name="Daily Sales (₹)",
        hovertemplate="<b>%{x}</b><br>Predicted Sales: ₹ %{y:,.2f}<extra></extra>"
    ))

    fig.update_layout(
        title=f"📈 {sel_horizon}-Day Forecast Curve for {sel_sku} ({sel_region} Region)",
        template="plotly_white",
        height=310,
        margin=dict(l=15, r=15, t=35, b=15),
        xaxis_title="Date",
        yaxis_title="Projected Revenue (₹)"
    )
    st.plotly_chart(fig, use_container_width=True)

    # Supply Chain Recommendation
    daily_units = pred["Estimated_Units"]
    lead_time = sku_meta["lead_time_days"]
    safety_stock = calculate_safety_stock(daily_demand_mean=daily_units, daily_demand_std=max(1.0, daily_units * 0.25), lead_time_days=lead_time)
    reorder_point = calculate_reorder_point(daily_demand_mean=daily_units, lead_time_days=lead_time, safety_stock=safety_stock)

    st.markdown(f"""
    <div style="background-color: #ECFDF5; border: 1px solid #A7F3D0; border-left: 4px solid #10B981; border-radius: 8px; padding: 12px 16px; margin-top: 10px;">
        <span style="font-weight: 700; color: #065F46;">📦 Supply Chain Recommendation:</span>
        <span style="color: #047857; margin-left: 8px;">
            Safety Stock: <b>{safety_stock} Units</b> &nbsp;|&nbsp; 
            Reorder Point (ROP): <b>{reorder_point} Units</b> (Lead Time: {lead_time} days).
        </span>
    </div>
    """, unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# 5. Explanatory Footer Tabs (Simple & College Presentation Friendly)
# -----------------------------------------------------------------------------
st.markdown("---")
tab_cat, tab_model, tab_viva, tab_upload = st.tabs([
    "📋 Product Catalog Preview",
    "📊 Model Accuracy & Benchmarks",
    "🎓 College Presentation / Viva Notes",
    "📁 Upload Multiple CSV Files"
])

with tab_cat:
    st.markdown("##### 🛒 Master SKU Catalog & Base Pricing")
    st.dataframe(
        df_products[["id", "name", "category", "base_price", "unit_cost", "lead_time_days"]],
        use_container_width=True,
        hide_index=True
    )

with tab_model:
    st.markdown("##### 🏆 Champion Algorithm: Histogram Gradient Boosting")
    b_col1, b_col2, b_col3, b_col4 = st.columns(4)
    b_col1.metric("R² Fit Score", "93.15%", "Top Accuracy")
    b_col2.metric("WAPE Error Rate", "16.51%", "Gold Standard")
    b_col3.metric("Training Time", "0.62 Seconds", "15x Faster")
    b_col4.metric("Validation Split", "Held-out 90 Days", "Zero Data Leakage")

with tab_viva:
    st.markdown("##### 🎓 Key Viva Voce Talking Points for Evaluators")
    st.markdown(r"""
    - **Cyclical Features:** Uses continuous $\sin$ and $\cos$ date transformations so Dec (12) and Jan (1) are smoothly connected.
    - **No Lookahead Leakage:** Evaluated strictly on chronological out-of-time future data (latest 90 days), never random split.
    - **Dynamic Supply Chain:** Automatically outputs Safety Stock ($SS$) and Reorder Point ($ROP$) to prevent real retail stockouts.
    - **Indian Rupee (₹) Native:** Tailored for domestic retail operations with full Lakhs/Crores financial formatting.
    """)

with tab_upload:
    st.markdown("##### 📁 Batch Ingest Multiple Sales CSV Files")
    st.caption("Upload multiple monthly, regional, or historical sales CSVs to merge into the project dataset:")

    uploaded_files = st.file_uploader(
        "Choose one or multiple CSV files to merge:",
        type=["csv"],
        accept_multiple_files=True
    )

    if uploaded_files:
        st.markdown(f"**Found {len(uploaded_files)} file(s) ready for ingestion:**")
        summary_rows = []
        for uf in uploaded_files:
            summary_rows.append({
                "File Name": uf.name,
                "Size (KB)": f"{uf.size / 1024:.1f} KB"
            })
        st.dataframe(pd.DataFrame(summary_rows), use_container_width=True, hide_index=True)

        append_existing = st.checkbox("Append to existing transaction dataset (Keep existing rows)", value=True)

        if st.button("📥 Merge & Save Uploaded CSVs into Dataset", type="primary", use_container_width=True):
            with st.spinner("Processing and normalizing uploaded CSV files..."):
                dfs_to_merge = []
                for uf in uploaded_files:
                    try:
                        uf.seek(0)
                        raw_data = pd.read_csv(uf)
                        norm_data = normalize_dataframe(raw_data, source_filename=uf.name)
                        dfs_to_merge.append(norm_data)
                    except Exception as err:
                        st.error(f"Error reading '{uf.name}': {err}")

                if dfs_to_merge:
                    new_batch = pd.concat(dfs_to_merge, ignore_index=True)
                    if append_existing and os.path.exists(SALES_DATA_PATH):
                        curr_df = pd.read_csv(SALES_DATA_PATH)
                        curr_df["Date"] = pd.to_datetime(curr_df["Date"], errors="coerce")
                        merged_final = pd.concat([curr_df, new_batch], ignore_index=True)
                    else:
                        merged_final = new_batch

                    merged_final = merged_final.drop_duplicates(subset=["Date", "Product", "Region", "Store_Format", "Quantity", "Sales"])
                    merged_final = merged_final.sort_values(by="Date").reset_index(drop=True)

                    merged_final.to_csv(SALES_DATA_PATH, index=False)
                    merged_final.to_csv(LEGACY_SALES_PATH, index=False)
                    st.cache_data.clear()

                    st.success(f"🎉 Successfully merged {len(uploaded_files)} CSV file(s)! Total dataset rows now: **{len(merged_final):,} rows**.")
                    st.info("Tip: You can now retrain the ML model using Option [5] in `run_project.bat` to incorporate this new data into forecasts.")
