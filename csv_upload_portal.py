"""
Enterprise Multi-CSV Ingestion & Dataset Merger Web Portal
AI Sales Forecasting & Demand Intelligence Platform
Allows uploading, validating, inspecting, and merging multiple CSV sales transaction files.
"""

import os
import sys
import glob
from pathlib import Path
from datetime import datetime
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config import (
    DATASET_DIR,
    SALES_DATA_PATH,
    LEGACY_SALES_PATH,
    PRODUCTS_PATH,
    STORES_PATH,
    BENCHMARKS_CSV_PATH
)
from merge_csv import (
    normalize_dataframe,
    merge_dataframes_list,
    batch_process_multiple_csvs,
    robust_read_csv,
    rename_products_in_dataframe,
    adjust_values_in_dataframe,
    add_custom_product_records,
    sync_catalogs_from_transactions,
    apply_unique_variance,
    generate_distinct_csv_files,
    derive_products_from_sales,
    derive_inventory_from_sales,
    COLUMN_ALIASES
)
from src.forecaster import Forecaster
from src.model_trainer import train_and_benchmark
from src.supply_chain import calculate_safety_stock, calculate_reorder_point

# -----------------------------------------------------------------------------
# 1. Page Configuration & Custom CSS Styling
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Multi-CSV Dataset Ingestion Portal",
    page_icon="📁",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2.5rem;
        max-width: 1350px;
    }
    .portal-header {
        background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 50%, #2563EB 100%);
        color: white;
        padding: 24px 30px;
        border-radius: 12px;
        margin-bottom: 22px;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.25);
    }
    .metric-box {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #2563EB;
        border-radius: 8px;
        padding: 14px 18px;
        margin-bottom: 12px;
    }
    .metric-val {
        font-size: 1.6rem;
        font-weight: 800;
        color: #1E3A8A;
        margin-top: 2px;
    }
    .metric-lbl {
        font-size: 0.82rem;
        font-weight: 700;
        color: #64748B;
        text-transform: uppercase;
    }
    .upload-card {
        background: #FFFFFF;
        border: 2px dashed #93C5FD;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        background-color: #F0F9FF;
        margin-bottom: 20px;
    }
    .status-badge-ok {
        background-color: #DEF7EC;
        color: #03543F;
        padding: 3px 8px;
        border-radius: 6px;
        font-size: 0.82rem;
        font-weight: 600;
    }
    .status-badge-warn {
        background-color: #FEF08A;
        color: #854D0E;
        padding: 3px 8px;
        border-radius: 6px;
        font-size: 0.82rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# 2. Helpers & Currency Formatter
# -----------------------------------------------------------------------------
def fmt_inr(amount):
    if pd.isna(amount) or amount is None:
        return "₹ 0"
    amount = float(amount)
    neg = "-" if amount < 0 else ""
    amount = abs(amount)
    if amount >= 10_000_000:
        return f"₹ {neg}{amount / 10_000_000:.2f} Cr"
    elif amount >= 100_000:
        return f"₹ {neg}{amount / 100_000:.2f} Lakh"
    elif amount >= 1_000:
        return f"₹ {neg}{amount / 1_000:.1f} K"
    return f"₹ {neg}{amount:,.2f}"


def get_current_dataset_stats():
    if os.path.exists(SALES_DATA_PATH):
        try:
            df = pd.read_csv(SALES_DATA_PATH)
            df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
            min_d = df["Date"].min()
            max_d = df["Date"].max()
            return {
                "exists": True,
                "rows": len(df),
                "products": df["Product"].nunique() if "Product" in df.columns else 0,
                "regions": df["Region"].nunique() if "Region" in df.columns else 0,
                "total_sales": df["Sales"].sum() if "Sales" in df.columns else 0.0,
                "min_date": min_d.strftime("%Y-%m-%d") if pd.notna(min_d) else "N/A",
                "max_date": max_d.strftime("%Y-%m-%d") if pd.notna(max_d) else "N/A",
                "size_mb": round(os.path.getsize(SALES_DATA_PATH) / (1024 * 1024), 2)
            }
        except Exception:
            pass
    return {
        "exists": False,
        "rows": 0,
        "products": 0,
        "regions": 0,
        "total_sales": 0.0,
        "min_date": "N/A",
        "max_date": "N/A",
        "size_mb": 0.0
    }


# -----------------------------------------------------------------------------
# 3. Sidebar Navigation & System Information
# -----------------------------------------------------------------------------
current_stats = get_current_dataset_stats()

with st.sidebar:
    st.markdown("### 📁 Dataset Operations")
    st.caption("AI Sales Forecasting & Ingestion Manager")
    st.markdown("---")

    st.markdown("#### 📊 Master Dataset Status")
    if current_stats["exists"]:
        st.write(f"• **Records:** `{current_stats['rows']:,}` rows")
        st.write(f"• **Date Span:** `{current_stats['min_date']}` to `{current_stats['max_date']}`")
        st.write(f"• **SKUs:** `{current_stats['products']}` unique products")
        st.write(f"• **Regions:** `{current_stats['regions']}` active territories")
        st.write(f"• **File Size:** `{current_stats['size_mb']} MB`")
        st.write(f"• **Revenue:** `{fmt_inr(current_stats['total_sales'])}`")
    else:
        st.warning("No existing sales dataset found on disk.")

    st.markdown("---")
    st.markdown("#### 💡 Schema Requirements")
    st.caption("Upload CSVs with any variation of these columns:")
    st.markdown("""
    - **Date / Order Date / Transaction Date**
    - **Product / SKU / Item Name**
    - **Category / Dept**
    - **Region / Territory / Zone**
    - **Store Format / Format**
    - **Quantity / Units / Volume**
    - **Price / Sales / Revenue**
    *(Missing fields are auto-imputed!)*
    """)

    st.markdown("---")
    st.markdown("#### 🚀 Project Dashboards")
    st.info("Run `run_project.bat` to launch:")
    st.markdown("""
    - `[1]` Simple Forecaster UI
    - `[2]` College Viva Dashboard
    - `[3]` Enterprise KPI Dashboard
    - `[4]` REST API Microservice
    """)


# -----------------------------------------------------------------------------
# 4. Main Portal Header
# -----------------------------------------------------------------------------
st.markdown("""
<div class="portal-header">
    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
        <div>
            <h1 style="margin: 0; font-size: 1.85rem; font-weight: 800; color: white;">
                📁 Multi-CSV Dataset Ingestion & Ingestion Portal
            </h1>
            <p style="margin: 6px 0 0 0; font-size: 1.0rem; color: #E2E8F0;">
                Seamlessly upload, schema-validate, deduplicate, and merge multiple sales CSV files into your AI Forecasting Engine.
            </p>
        </div>
        <div style="text-align: right; background: rgba(255,255,255,0.15); padding: 8px 18px; border-radius: 8px; margin-top: 6px;">
            <div style="font-weight: 700; font-size: 0.95rem; color: #FFFFFF;">AI Demand Intelligence</div>
            <div style="font-size: 0.85rem; color: #93C5FD;">Enterprise Multi-CSV Pipeline</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# 5. Live Master Dataset Summary Cards
# -----------------------------------------------------------------------------
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-lbl">Active Transactions</div>
        <div class="metric-val">{current_stats['rows']:,}</div>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-lbl">Historical Revenue</div>
        <div class="metric-val">{fmt_inr(current_stats['total_sales'])}</div>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-lbl">Cataloged Products</div>
        <div class="metric-val">{current_stats['products']} SKUs</div>
    </div>
    """, unsafe_allow_html=True)
with c4:
    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-lbl">Chronological Coverage</div>
        <div class="metric-val" style="font-size: 1.15rem; margin-top: 6px;">{current_stats['min_date']} → {current_stats['max_date']}</div>
    </div>
    """, unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# 6. Upload Area (Multiple CSV Files)
# -----------------------------------------------------------------------------
st.markdown("### 📤 Step 1: Select or Drop Multiple CSV Files")

col_upload, col_sample = st.columns([3, 1])

with col_upload:
    uploaded_files = st.file_uploader(
        "Drop multiple CSV files here (Hold Ctrl/Shift to pick multiple files):",
        type=["csv"],
        accept_multiple_files=True,
        help="Upload regional sales exports, quarterly transaction batches, or retail outlet CSVs."
    )

with col_sample:
    st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
    sample_btn = st.button("📦 Load Diverse Sample CSVs (Different Names & Values)", use_container_width=True, help="Load bundled Mumbai, Delhi, Bengaluru, Indore & Kolkata diverse CSVs")

# Multi-CSV Generator Tool for creating completely distinct CSVs with different values
with st.expander("🎲 Need Multiple Distinct CSVs? Generate Custom Files with Varied Names & Values", expanded=False):
    st.caption("Automatically synthesizes multiple unique CSV files where each file has a distinct filename, different products, and varied pricing/quantity values (no duplicate values).")
    c_g1, c_g2, c_g3 = st.columns(3)
    with c_g1:
        gen_num_files = st.slider("Number of Distinct CSV Files to Generate:", min_value=2, max_value=6, value=4, key="gen_num_files_sl")
    with c_g2:
        gen_rows = st.slider("Rows Per CSV File:", min_value=10, max_value=50, value=25, key="gen_rows_sl")
    with c_g3:
        st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
        if st.button("🚀 Generate Multiple Distinct CSV Files", type="primary", use_container_width=True, key="btn_gen_distinct_csvs"):
            with st.spinner("Generating distinct CSV files with unique names and varied values..."):
                gen_results = generate_distinct_csv_files(DATASET_DIR / "sample_uploads", num_files=gen_num_files, rows_per_file=gen_rows)
                st.session_state["sample_paths"] = [r["path"] for r in gen_results]
                st.success(f"🎉 Successfully created {len(gen_results)} distinct CSV files with different names and values! Ingestion queue updated.")
                st.rerun()

# Handle sample button loading
sample_files_data = []
if sample_btn:
    sample_dir = DATASET_DIR / "sample_uploads"
    if sample_dir.exists():
        s_paths = list(sample_dir.glob("*.csv"))
        if s_paths:
            st.session_state["sample_paths"] = s_paths
            st.success(f"Loaded {len(s_paths)} sample CSV files from `dataset/sample_uploads/`!")
        else:
            st.warning("No sample files found in `dataset/sample_uploads/`.")

# Determine files to process
files_to_process = []
if uploaded_files:
    for uf in uploaded_files:
        files_to_process.append({"name": uf.name, "source": uf, "type": "uploaded", "size": uf.size})
elif "sample_paths" in st.session_state and st.session_state["sample_paths"]:
    for sp in st.session_state["sample_paths"]:
        files_to_process.append({"name": sp.name, "source": sp, "type": "filepath", "size": sp.stat().st_size})

# -----------------------------------------------------------------------------
# 7. File Inspection & Schema Mapping Preview
# -----------------------------------------------------------------------------
if files_to_process:
    st.markdown("---")
    st.markdown(f"### 🔍 Step 2: Validate & Inspect Uploaded CSV Files ({len(files_to_process)} Files Detected)")

    parsed_dfs = []
    file_overview = []

    for item in files_to_process:
        try:
            raw_df = robust_read_csv(item["source"], filename=item["name"])
            if raw_df is None or len(raw_df) == 0:
                file_overview.append({
                    "File Name": item["name"],
                    "File Size": f"{item['size'] / 1024:.1f} KB",
                    "Raw Columns": 0,
                    "Rows Ingested": 0,
                    "Schema Alignment": "0%",
                    "Date Span": "Empty File"
                })
                continue

            norm_df = normalize_dataframe(raw_df, source_filename=item["name"])
            parsed_dfs.append({"name": item["name"], "raw_df": raw_df, "norm_df": norm_df})

            # Check recognized columns
            recognized_cols = [c for c in raw_df.columns if str(c).strip().lower().replace(" ", "_") in COLUMN_ALIASES or str(c).title() in norm_df.columns]
            score = int((len(recognized_cols) / max(1, len(raw_df.columns))) * 100)

            file_overview.append({
                "File Name": item["name"],
                "File Size": f"{item['size'] / 1024:.1f} KB",
                "Raw Columns": len(raw_df.columns),
                "Rows Ingested": len(norm_df),
                "Schema Alignment": f"{score}% Matched",
                "Date Span": f"{norm_df['Date'].min().strftime('%Y-%m-%d')} → {norm_df['Date'].max().strftime('%Y-%m-%d')}" if not norm_df.empty and "Date" in norm_df else "N/A"
            })
        except Exception as e:
            st.error(f"Failed to parse '{item['name']}': {e}")

    # Overview table
    if file_overview:
        st.dataframe(pd.DataFrame(file_overview), use_container_width=True, hide_index=True)

    # -------------------------------------------------------------------------
    # Screen View: Inspect, Rename File & Edit Data Values Live
    # -------------------------------------------------------------------------
    if parsed_dfs:
        st.markdown("---")
        st.markdown("### 👁️ Screen View: Inspect, Rename File & Edit Data Values Live")
        st.caption("Change the CSV file name, edit cells, or add random variance so each file contains unique, different values before merging:")

        file_opts = [p["name"] for p in parsed_dfs]
        sel_portal_file = st.selectbox("Select CSV File to Display & Edit on Screen:", options=file_opts, key="portal_single_file_sel")
        chosen_item = next(p for p in parsed_dfs if p["name"] == sel_portal_file)

        # 1. Rename the CSV file
        c_rf1, c_rf2 = st.columns([2, 1])
        with c_rf1:
            edited_file_name = st.text_input(
                "✏️ Change CSV File Name:",
                value=chosen_item["name"],
                key=f"rename_file_{chosen_item['name']}",
                help="Type a new filename for this uploaded CSV (e.g. west_mumbai_q4_custom.csv)"
            )
        with c_rf2:
            st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
            if st.button("💾 Apply File Name Change", key=f"btn_apply_name_{chosen_item['name']}"):
                if edited_file_name.strip() and edited_file_name.strip() != chosen_item["name"]:
                    old_nm = chosen_item["name"]
                    chosen_item["name"] = edited_file_name.strip() if edited_file_name.strip().endswith(".csv") else f"{edited_file_name.strip()}.csv"
                    st.success(f"Renamed '{old_nm}' to '{chosen_item['name']}'!")
                    st.rerun()

        chosen_df = chosen_item["norm_df"]

        pk1, pk2, pk3, pk4 = st.columns(4)
        pk1.metric("Total Records", f"{len(chosen_df):,} rows")
        pk2.metric("Total Sales", fmt_inr(chosen_df["Sales"].sum()))
        pk3.metric("SKUs Count", f"{chosen_df['Product'].nunique()} products")
        pk4.metric("Regions", f"{chosen_df['Region'].nunique()} territories")

        st.markdown("##### 📝 Interactive Cell Editor (Click any cell to change product names, quantities, or prices):")
        edited_table = st.data_editor(
            chosen_df,
            num_rows="dynamic",
            use_container_width=True,
            key=f"data_editor_{chosen_item['name']}"
        )

        # Actions on this single edited CSV
        c_ed1, c_ed2, c_ed3 = st.columns(3)
        with c_ed1:
            if st.button("🎲 Add Unique Value Variance (+/- 15% Different Values)", use_container_width=True, key=f"btn_var_{chosen_item['name']}", help="Ensures all rows have distinct, non-duplicate price and quantity values"):
                varied_df = apply_unique_variance(edited_table, price_jitter=0.15, qty_jitter=0.20)
                chosen_item["norm_df"] = varied_df
                st.success("🎉 Applied unique variance! Prices and quantities are now varied and different.")
                st.rerun()

        with c_ed2:
            if st.button("💾 Save Cell Edits into Ingestion Batch", type="primary", use_container_width=True, key=f"btn_save_edits_{chosen_item['name']}"):
                if "Quantity" in edited_table.columns and "Actual_Price" in edited_table.columns:
                    edited_table["Quantity"] = pd.to_numeric(edited_table["Quantity"], errors="coerce").fillna(1).astype(int)
                    edited_table["Actual_Price"] = pd.to_numeric(edited_table["Actual_Price"], errors="coerce").fillna(100.0)
                    edited_table["Sales"] = (edited_table["Quantity"] * edited_table["Actual_Price"]).round(2)
                if "Base_Price" in edited_table.columns and "Unit_Cost" in edited_table.columns:
                    edited_table["Base_Price"] = pd.to_numeric(edited_table["Base_Price"], errors="coerce").fillna(edited_table["Actual_Price"])
                    edited_table["Unit_Cost"] = (edited_table["Base_Price"] * 0.65).round(2)
                if "Quantity" in edited_table.columns and "Unit_Cost" in edited_table.columns:
                    edited_table["Cost"] = (edited_table["Quantity"] * edited_table["Unit_Cost"]).round(2)
                if "Sales" in edited_table.columns and "Cost" in edited_table.columns:
                    edited_table["Profit"] = (edited_table["Sales"] - edited_table["Cost"]).round(2)

                chosen_item["norm_df"] = edited_table
                st.success(f"🎉 Changes saved for `{chosen_item['name']}`! Ready for master merge.")
                st.rerun()

        with c_ed3:
            single_csv_data = edited_table.to_csv(index=False).encode('utf-8')
            st.download_button(
                label=f"📥 Download '{chosen_item['name']}'",
                data=single_csv_data,
                file_name=chosen_item["name"],
                mime="text/csv",
                use_container_width=True
            )

    # Detailed per-file expandable accordions
    st.markdown("#### 📋 Detailed File Inspections & Column Transformations")
    for p in parsed_dfs:
        with st.expander(f"📄 View details for: {p['name']} ({len(p['norm_df']):,} rows)"):
            c_raw, c_norm = st.columns(2)
            with c_raw:
                st.markdown("**Original Raw Columns & Sample:**")
                st.write(list(p["raw_df"].columns))
                st.dataframe(p["raw_df"].head(3), use_container_width=True)
            with c_norm:
                st.markdown("**Transformed Canonical Columns & Sample:**")
                st.write(list(p["norm_df"].columns[:10]))
                st.dataframe(p["norm_df"].head(3), use_container_width=True)

    # -------------------------------------------------------------------------
    # 8. Merge Execution & Configuration Form
    # -------------------------------------------------------------------------
    st.markdown("---")
    st.markdown("### ⚙️ Step 3: Configure Merge & Ingestion Options")

    with st.form("merge_config_form"):
        col_m1, col_m2 = st.columns(2)
        with col_m1:
            merge_mode = st.radio(
                "Ingestion Strategy:",
                [
                    "Append to Existing Dataset (Preserves historical sales and adds new records)",
                    "Replace Entire Dataset (Start fresh strictly with the newly uploaded CSVs)"
                ],
                index=0
            )
        with col_m2:
            auto_backup = st.checkbox("Create automatic backup (.bak) of previous dataset", value=True)
            remove_duplicates = st.checkbox("Automatically remove exact duplicate records", value=True)

        st.caption("ℹ️ Merging standardizes financial metrics (Base Price, Discount %, Unit Cost, Profit) and dates.")
        submit_merge = st.form_submit_button("⚡ Merge & Ingest All CSVs into Master Dataset", type="primary", use_container_width=True)

    if submit_merge:
        with st.spinner("Normalizing, deduplicating, and merging all CSV datasets..."):
            append_mode = "Append" in merge_mode
            dfs_to_combine = [p["norm_df"] for p in parsed_dfs]

            merged_df, summary = merge_dataframes_list(
                dfs_to_combine,
                append_to_existing=append_mode,
                save_to_disk=True
            )

            # Invalidate any cache so dashboards see latest data
            st.cache_data.clear()

            if summary["status"] == "success":
                st.success(f"🎉 **Ingestion Successful!** Added **{summary['incoming_rows']:,}** records from {len(parsed_dfs)} CSV file(s).")
                
                # Show result cards
                res1, res2, res3, res4 = st.columns(4)
                res1.metric("Total Dataset Records", f"{summary['total_rows']:,}", f"+{summary['incoming_rows']:,}")
                res2.metric("Duplicates Cleared", f"{summary['duplicates_removed']:,}")
                res3.metric("Total Products", f"{summary['unique_products']} SKUs")
                res4.metric("Chronological Span", f"{summary['min_date']} → {summary['max_date']}")

                st.session_state["latest_merged_df"] = merged_df
            else:
                st.error(f"Merge error: {summary.get('message', 'Unknown error')}")


# -----------------------------------------------------------------------------
# 9. Change Names & Adjust Values Tool (Interactive SKU & Price/Demand Editor)
# -----------------------------------------------------------------------------
st.markdown("---")
st.markdown("### ✏️ Step 4: Change Product Names & Adjust Pricing/Demand Values")
st.caption("Change SKU names, adjust prices or sales volume multipliers, or synthesize new products directly in the dataset — then predict live on the dashboard!")

if os.path.exists(SALES_DATA_PATH):
    try:
        df_master_file = pd.read_csv(SALES_DATA_PATH, low_memory=False)
        df_master_file["Date"] = pd.to_datetime(df_master_file["Date"], errors="coerce")

        # Select target dataset scope
        portal_target_opts = ["💾 Master Dataset on Disk (sales_transactions.csv)"]
        sample_files_p = list((DATASET_DIR / "sample_uploads").glob("*.csv")) if (DATASET_DIR / "sample_uploads").exists() else []
        for sf in sample_files_p:
            portal_target_opts.append(f"📄 Sample: {sf.name}")

        sel_p_target = st.selectbox(
            "Select Target Dataset for Product List & Name/Value Edits:",
            options=portal_target_opts,
            index=0,
            key="portal_edit_target_scope"
        )

        if sel_p_target.startswith("📄 Sample: "):
            s_name = sel_p_target.replace("📄 Sample: ", "")
            s_path = DATASET_DIR / "sample_uploads" / s_name
            df_master = pd.read_csv(s_path, low_memory=False)
            df_master = normalize_dataframe(df_master, source_filename=s_name)
            is_master_disk = False
            active_save_path = s_path
        else:
            df_master = df_master_file.copy()
            is_master_disk = True
            active_save_path = SALES_DATA_PATH

        df_master = df_master.sort_values(by="Date").reset_index(drop=True)
        all_existing_skus = sorted(list(df_master["Product"].dropna().unique()))

        # Related Dashboard Products Directory Table
        st.markdown(f"#### 📋 Related Products Directory for Dashboard: `{sel_p_target}`")
        st.caption(f"Displaying all {len(all_existing_skus)} product SKUs actively driving this dataset:")

        inv_map_p = {}
        try:
            df_inv_p = derive_inventory_from_sales(df_master)
            inv_map_p = dict(zip(df_inv_p["Product_Name"], df_inv_p["Stock_Status"]))
        except Exception:
            pass

        portal_prod_rows = []
        for p_sku in all_existing_skus:
            p_sub = df_master[df_master["Product"] == p_sku]
            p_u = int(p_sub["Quantity"].sum()) if "Quantity" in p_sub.columns else 0
            p_s = float(p_sub["Sales"].sum()) if "Sales" in p_sub.columns else 0.0
            p_c = str(p_sub["Category"].iloc[0]) if "Category" in p_sub.columns and pd.notna(p_sub["Category"].iloc[0]) else "General"
            p_price = float(p_sub["Actual_Price"].mean()) if "Actual_Price" in p_sub.columns else (p_s / max(1, p_u))
            p_cost = float(p_sub["Unit_Cost"].mean()) if "Unit_Cost" in p_sub.columns else (p_price * 0.65)
            p_mgn = round(((p_price - p_cost) / max(0.01, p_price)) * 100.0, 1) if p_price > 0 else 0.0
            p_reg = ", ".join(sorted(list(p_sub["Region"].dropna().unique()))) if "Region" in p_sub.columns else "All"

            portal_prod_rows.append({
                "Product Name": p_sku,
                "Category": p_c,
                "Avg Price": fmt_inr(p_price),
                "Total Units": f"{p_u:,}",
                "Gross Revenue": fmt_inr(p_s),
                "Gross Margin (%)": f"{p_mgn:.1f}%",
                "Active Regions": p_reg,
                "Stock Status": inv_map_p.get(p_sku, "✅ HEALTHY_OPTIMAL")
            })

        df_portal_summary = pd.DataFrame(portal_prod_rows)
        st.dataframe(df_portal_summary, use_container_width=True, hide_index=True)

        st.markdown("---")

        tab_rename, tab_vals, tab_add_sku, tab_predict = st.tabs([
            "🔄 Rename Product (Change SKU Names)",
            "💲 Adjust Values (Price & Volume Multipliers)",
            "➕ Add New Custom SKU with Values",
            "🔮 Live Demand Prediction for Changed / New Names"
        ])

        with tab_rename:
            st.markdown("##### 🔄 Rename Existing Products Across Dataset")
            st.caption("Select a product to rename it across all sales transactions, product catalog, and forecasting records.")

            c_ren1, c_ren2 = st.columns(2)
            with c_ren1:
                target_rename_sku = st.selectbox("1. Select Product to Rename:", options=all_existing_skus, key="rename_target_sel")
                match_count = (df_master["Product"] == target_rename_sku).sum()
                st.info(f"Target product `{target_rename_sku}` currently has **{match_count:,}** sales transaction records.")

            with c_ren2:
                new_sku_name = st.text_input("2. Enter New / Changed Product Name:", value="", placeholder="e.g., MacBook Pro M4 16-inch, iPhone 16 Pro Max", key="new_sku_name_input")
                st.caption("All transaction records, catalogs, and future predictions will update to this new name.")

            if st.button("✏️ Apply Name Change Across Entire Dataset", type="primary", use_container_width=True, key="apply_name_change_btn"):
                if not new_sku_name.strip():
                    st.warning("Please enter a valid new product name.")
                elif new_sku_name.strip() == target_rename_sku:
                    st.warning("The new name is identical to the current name.")
                else:
                    with st.spinner(f"Renaming '{target_rename_sku}' to '{new_sku_name.strip()}'..."):
                        rename_dict = {target_rename_sku: new_sku_name.strip()}
                        df_master = rename_products_in_dataframe(df_master, rename_dict)
                        df_master.to_csv(active_save_path, index=False)
                        if is_master_disk:
                            if str(SALES_DATA_PATH) != str(LEGACY_SALES_PATH):
                                df_master.to_csv(LEGACY_SALES_PATH, index=False)
                            sync_catalogs_from_transactions(df_master)
                        st.cache_data.clear()
                        st.success(f"🎉 Successfully renamed `{target_rename_sku}` to **`{new_sku_name.strip()}`** across **{match_count:,}** records in `{sel_p_target}`!")
                        st.info("Tip: You can now retrain the ML model or predict for this new name in the Prediction tab!")

        with tab_vals:
            st.markdown("##### 💲 Adjust Prices, Promotional Discounts & Sales Demand Multipliers")
            st.caption("Apply price changes (inflation, discounts, margin tweaks) or demand shocks (festive surge, promotion boost) directly:")

            c_v1, c_v2 = st.columns(2)
            with c_v1:
                val_target_sku = st.selectbox("1. Target SKU for Value Adjustment:", options=["All Products"] + all_existing_skus, key="val_target_sku_sel")
                curr_target_df = df_master if val_target_sku == "All Products" else df_master[df_master["Product"] == val_target_sku]
                avg_p = curr_target_df["Actual_Price"].mean() if "Actual_Price" in curr_target_df else 100.0
                avg_q = curr_target_df["Quantity"].mean() if "Quantity" in curr_target_df else 25.0
                st.markdown(f"**Current Average Price:** {fmt_inr(avg_p)} &nbsp;|&nbsp; **Current Average Daily Units:** `{avg_q:.1f}` units")

            with c_v2:
                fixed_p = st.number_input("Optional Fixed Base Price (₹ / $):", min_value=0.0, value=0.0, step=10.0, help="Set to 0 to keep relative multiplier")

            c_v3, c_v4 = st.columns(2)
            with c_v3:
                p_mult = st.slider("Price Multiplier:", min_value=0.5, max_value=2.5, value=1.0, step=0.05, format="%.2fx", help="1.15 = +15% price increase, 0.85 = -15% reduction")
            with c_v4:
                q_mult = st.slider("Quantity Demand Multiplier:", min_value=0.5, max_value=3.0, value=1.0, step=0.05, format="%.2fx", help="1.30 = +30% demand surge, 0.70 = -30% drop")

            if st.button("⚡ Apply Value Adjustments to Master Dataset", type="primary", use_container_width=True, key="apply_val_adjust_btn"):
                with st.spinner("Adjusting prices, recalculating revenues, and updating dataset..."):
                    df_master = adjust_values_in_dataframe(
                        df_master,
                        product_name=val_target_sku,
                        price_multiplier=p_mult,
                        quantity_multiplier=q_mult,
                        fixed_price=fixed_p if fixed_p > 0 else None
                    )
                    df_master.to_csv(active_save_path, index=False)
                    if is_master_disk:
                        if str(SALES_DATA_PATH) != str(LEGACY_SALES_PATH):
                            df_master.to_csv(LEGACY_SALES_PATH, index=False)
                        sync_catalogs_from_transactions(df_master)
                    st.cache_data.clear()
                    st.success(f"🎉 Value adjustments applied for `{val_target_sku}` in `{sel_p_target}`! Prices multiplied by {p_mult}x, Demand by {q_mult}x.")

        with tab_add_sku:
            st.markdown("##### ➕ Add New Custom SKU with Values Directly to Dataset")
            st.caption("Quickly inject a new commercial product and generate historical transaction records with custom pricing and demand:")

            with st.form("add_custom_sku_form"):
                ca1, ca2 = st.columns(2)
                with ca1:
                    add_name = st.text_input("Product Name:", value="AI Neural Copilot Glass", placeholder="e.g. AI Neural Copilot Glass")
                    add_cat = st.selectbox("Category:", ["Electronics", "Appliances", "Apparel", "Grocery", "Furniture"])
                    add_reg = st.selectbox("Store Region:", ["North", "South", "East", "West", "Central"])
                with ca2:
                    add_format = st.selectbox("Store Format:", ["Flagship", "Express", "Hypermarket", "Outlet"])
                    add_bp = st.number_input("Base Price (₹ / $):", min_value=1.0, value=499.0, step=25.0)
                    add_qty = st.number_input("Average Daily Demand Units:", min_value=1, value=35, step=5)

                add_days = st.slider("Historical Records Span (Days):", min_value=7, max_value=90, value=30)
                submit_add_sku = st.form_submit_button("➕ Synthesize & Ingest New Product Records", type="primary", use_container_width=True)

            if submit_add_sku:
                if not add_name.strip():
                    st.warning("Please provide a valid product name.")
                else:
                    with st.spinner(f"Generating {add_days} daily records for '{add_name}'..."):
                        df_master = add_custom_product_records(
                            base_df=df_master,
                            product_name=add_name.strip(),
                            category=add_cat,
                            region=add_reg,
                            store_format=add_format,
                            base_price=float(add_bp),
                            daily_quantity=int(add_qty),
                            days_count=int(add_days)
                        )
                        df_master.to_csv(active_save_path, index=False)
                        if is_master_disk:
                            if str(SALES_DATA_PATH) != str(LEGACY_SALES_PATH):
                                df_master.to_csv(LEGACY_SALES_PATH, index=False)
                            sync_catalogs_from_transactions(df_master)
                        st.cache_data.clear()
                        st.success(f"🎉 Successfully added **`{add_name.strip()}`** with {add_days} days of data to `{sel_p_target}`!")

        with tab_predict:
            st.markdown("##### 🔮 Real-Time Predictions for Changed Names & Values")
            st.caption("Generate instant AI demand forecasts and projected revenue for any product name and value configuration:")

            forecaster_inst = Forecaster()
            all_known_skus = forecaster_inst.get_all_products()

            cp1, cp2 = st.columns([1, 1.25], gap="large")
            with cp1:
                st.markdown("###### ⚙️ Prediction Parameters")
                with st.form("portal_predict_form"):
                    pred_sku = st.selectbox("1. Target Product / SKU:", options=all_known_skus, key="pred_portal_sku_sel")
                    meta_info = forecaster_inst.get_sku_metadata(pred_sku)

                    col_r1, col_r2 = st.columns(2)
                    with col_r1:
                        pred_reg = st.selectbox("2. Region:", ["North", "South", "East", "West", "Central"], index=0)
                    with col_r2:
                        pred_fmt = st.selectbox("3. Store Format:", ["Flagship", "Express", "Hypermarket", "Outlet"], index=0)

                    col_r3, col_r4 = st.columns(2)
                    with col_r3:
                        pred_date = st.date_input("4. Target Date:", value=datetime.today() + timedelta(days=7))
                    with col_r4:
                        pred_horiz = st.selectbox("5. Forecast Horizon:", [7, 14, 30, 60], index=1, format_func=lambda x: f"{x} Days Outlook")

                    pred_disc = st.slider("6. Promotional Discount (%):", min_value=0, max_value=50, value=10, step=5)

                    eff_p = round(meta_info["base_price"] * (1.0 - pred_disc / 100.0), 2)
                    st.markdown(f"""
                    <div style="background: #F1F5F9; padding: 10px 14px; border-radius: 8px; font-size: 0.88rem; margin: 8px 0;">
                        <b>Category:</b> {meta_info['category']} &nbsp;|&nbsp; 
                        <b>Base MSRP:</b> {fmt_inr(meta_info['base_price'])} &nbsp;|&nbsp; 
                        <b>Effective Price:</b> <span style="color: #2563EB; font-weight: bold;">{fmt_inr(eff_p)}</span>
                    </div>
                    """, unsafe_allow_html=True)

                    btn_run_pred = st.form_submit_button("🔮 Predict Sales & Demand for Selected SKU", type="primary", use_container_width=True)

            with cp2:
                st.markdown(f"###### 🎯 AI Demand Forecast Results for: **{pred_sku}**")
                with st.spinner("Calculating ML predictions..."):
                    single_pred = forecaster_inst.predict_single(
                        date_str=pred_date.strftime("%Y-%m-%d"),
                        product_name=pred_sku,
                        region_name=pred_reg,
                        store_format=pred_fmt,
                        discount_percent=float(pred_disc),
                        actual_price=eff_p
                    )

                    df_pred_horiz = forecaster_inst.forecast_horizon(
                        start_date=pred_date.strftime("%Y-%m-%d"),
                        horizon_days=int(pred_horiz),
                        product_name=pred_sku,
                        region_name=pred_reg,
                        store_format=pred_fmt,
                        discount_percent=float(pred_disc)
                    )

                # 4 KPI Cards
                km1, km2, km3, km4 = st.columns(4)
                km1.metric("Predicted Sales", fmt_inr(single_pred["Predicted_Sales_USD"]))
                km2.metric("Demand Units", f"{single_pred['Estimated_Units']:,}")
                km3.metric("Gross Profit", fmt_inr(single_pred["Gross_Profit_USD"]))
                km4.metric("Profit Margin", f"{single_pred['Gross_Margin_Percent']}%")

                # Horizon Chart
                fig_h = go.Figure()
                fig_h.add_trace(go.Scatter(
                    x=pd.concat([df_pred_horiz["Date"], df_pred_horiz["Date"][::-1]]),
                    y=pd.concat([df_pred_horiz["CI_Upper_USD"], df_pred_horiz["CI_Lower_USD"][::-1]]),
                    fill="toself",
                    fillcolor="rgba(37, 99, 235, 0.12)",
                    line=dict(color="rgba(255,255,255,0)"),
                    name="95% Confidence Band",
                    hoverinfo="skip"
                ))
                fig_h.add_trace(go.Scatter(
                    x=df_pred_horiz["Date"],
                    y=df_pred_horiz["Forecast_Sales_USD"],
                    mode="lines+markers",
                    line=dict(color="#2563EB", width=3),
                    marker=dict(size=5),
                    name="Daily Sales Revenue"
                ))
                fig_h.update_layout(
                    title=f"{pred_horiz}-Day Projected Trajectory: {pred_sku}",
                    template="plotly_white",
                    height=280,
                    margin=dict(l=10, r=10, t=35, b=10),
                    xaxis_title="Date",
                    yaxis_title="Revenue"
                )
                st.plotly_chart(fig_h, use_container_width=True)

                # ROP & Safety stock
                u_dem = single_pred["Estimated_Units"]
                lt = meta_info["lead_time_days"]
                ss_units = calculate_safety_stock(daily_demand_mean=u_dem, daily_demand_std=max(1.0, u_dem * 0.25), lead_time_days=lt)
                rop_units = calculate_reorder_point(daily_demand_mean=u_dem, lead_time_days=lt, safety_stock=ss_units)

                st.markdown(f"""
                <div style="background-color: #ECFDF5; border-left: 4px solid #10B981; border-radius: 8px; padding: 10px 14px; font-size: 0.88rem;">
                    <b>📦 Supply Chain Recommendation:</b> Safety Stock = <b>{ss_units} Units</b> &nbsp;|&nbsp; 
                    Reorder Point (ROP) = <b>{rop_units} Units</b> (Supplier Lead Time: {lt} days).
                </div>
                """, unsafe_allow_html=True)

    except Exception as e_ed:
        st.error(f"Error in SKU editor: {e_ed}")


# -----------------------------------------------------------------------------
# 10. Step 5: Master Dataset Visual Explorer & Analytics
# -----------------------------------------------------------------------------
st.markdown("---")
st.markdown("### 📈 Step 5: Explore & Analyze Master Dataset")

if os.path.exists(SALES_DATA_PATH):
    try:
        df_master = pd.read_csv(SALES_DATA_PATH, low_memory=False)
        df_master["Date"] = pd.to_datetime(df_master["Date"], errors="coerce")
        df_master = df_master.sort_values(by="Date").reset_index(drop=True)

        tab_trend, tab_breakdown, tab_table, tab_actions = st.tabs([
            "📊 Sales Over Time Trend",
            "🏬 Regional & Product Breakdown",
            "📋 Master Transactions Table",
            "🚀 Retrain ML Models on Updated Data"
        ])

        with tab_trend:
            st.markdown("##### 📈 Aggregate Sales Revenue Trajectory")
            df_monthly = df_master.set_index("Date").resample("W")["Sales"].sum().reset_index()
            fig_trend = px.line(
                df_monthly,
                x="Date",
                y="Sales",
                title="Weekly Aggregate Sales Revenue Trend (₹)",
                labels={"Sales": "Weekly Revenue (₹)", "Date": "Date"},
                template="plotly_white",
                color_discrete_sequence=["#2563EB"]
            )
            fig_trend.update_layout(height=350, margin=dict(l=10, r=10, t=40, b=10))
            st.plotly_chart(fig_trend, use_container_width=True)

        with tab_breakdown:
            st.markdown("##### 🏬 Regional & Category Performance")
            b_col1, b_col2 = st.columns(2)
            with b_col1:
                if "Region" in df_master.columns:
                    reg_sales = df_master.groupby("Region")["Sales"].sum().reset_index()
                    fig_reg = px.pie(
                        reg_sales,
                        names="Region",
                        values="Sales",
                        title="Sales Distribution by Store Region",
                        hole=0.4,
                        color_discrete_sequence=px.colors.qualitative.Bold
                    )
                    st.plotly_chart(fig_reg, use_container_width=True)
            with b_col2:
                if "Category" in df_master.columns:
                    cat_sales = df_master.groupby("Category")["Sales"].sum().reset_index()
                    fig_cat = px.bar(
                        cat_sales,
                        x="Category",
                        y="Sales",
                        title="Revenue by Product Category (₹)",
                        color="Category",
                        template="plotly_white"
                    )
                    st.plotly_chart(fig_cat, use_container_width=True)

        with tab_table:
            st.markdown(f"##### 📋 Showing latest transactions (Total: `{len(df_master):,}` records)")
            
            f1, f2 = st.columns(2)
            with f1:
                sku_filter = st.selectbox("Filter by Product:", ["All Products"] + sorted(list(df_master["Product"].dropna().unique())))
            with f2:
                reg_filter = st.selectbox("Filter by Region:", ["All Regions"] + sorted(list(df_master["Region"].dropna().unique())))

            df_disp = df_master.copy()
            if sku_filter != "All Products":
                df_disp = df_disp[df_disp["Product"] == sku_filter]
            if reg_filter != "All Regions":
                df_disp = df_disp[df_disp["Region"] == reg_filter]

            st.dataframe(df_disp.tail(150), use_container_width=True, hide_index=True)

            csv_bytes = df_master.to_csv(index=False).encode("utf-8")
            st.download_button(
                label=f"📥 Download Full Master Dataset ({len(df_master):,} records as CSV)",
                data=csv_bytes,
                file_name="sales_transactions_master.csv",
                mime="text/csv"
            )

        with tab_actions:
            st.markdown("##### 🧠 Retrain ML Forecasting Models")
            st.caption("Retrain all 6 machine learning algorithms on your newly updated dataset with changed names and values:")

            st.markdown("""
            <div style="background: #EFF6FF; border: 1px solid #BFDBFE; border-radius: 10px; padding: 18px; margin-bottom: 12px;">
                <h4 style="margin-top: 0; color: #1E40AF;">🏆 Retrain & Chronologically Backtest</h4>
                <p style="font-size: 0.92rem; color: #1E3A8A; margin-bottom: 0;">
                    Trains Histogram Gradient Boosting, Random Forest, Extra Trees, Gradient Boosting, Decision Tree, and Ridge Regression.
                    Evaluated on chronological out-of-time test data (zero leakage).
                </p>
            </div>
            """, unsafe_allow_html=True)

            if st.button("🚀 Retrain All ML Algorithms with Updated Dataset", type="primary", use_container_width=True):
                with st.spinner("Retraining forecasting algorithms on updated dataset..."):
                    try:
                        bench_df = train_and_benchmark()
                        st.success("🎉 ML Models successfully retrained and saved!")
                        st.dataframe(bench_df[["Model", "WAPE", "RMSE", "R2"]], use_container_width=True, hide_index=True)
                    except Exception as ex:
                        st.error(f"Retraining encountered an error: {ex}")

    except Exception as e_read:
        st.error(f"Error loading master dataset: {e_read}")
else:
    st.info("No master dataset exists yet. Please upload and merge CSV files above.")
