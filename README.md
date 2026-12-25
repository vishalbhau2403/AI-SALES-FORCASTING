# 📈 AI Sales Forecasting & Demand Intelligence Platform

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Machine Learning](https://img.shields.io/badge/ML-Scikit--learn-orange.svg)](https://scikit-learn.org/)
[![UI](https://img.shields.io/badge/Dashboard-Streamlit-red.svg)](https://streamlit.io/)
[![Interactive Charts](https://img.shields.io/badge/Charts-Plotly-blueviolet.svg)](https://plotly.com/)
[![REST API](https://img.shields.io/badge/API-Flask%203.0-lightgrey.svg)](https://flask.palletsprojects.com/)
[![Multi-CSV Website](https://img.shields.io/badge/Multi--CSV-Ingestion%20Portal-blue.svg)](#-multi-csv-dataset-ingestion--website-portal)
[![Tests](https://img.shields.io/badge/Tests-34%20Passing-brightgreen.svg)](#)
[![Accuracy](https://img.shields.io/badge/Accuracy-93.15%25%20R%C2%B2%20%7C%2016.5%25%20WAPE-brightgreen.svg)](#)

> **Enterprise Production System:** Multi-Store Retail Demand Forecasting, Dynamic Inventory Optimization (Safety Stock, ROP, EOQ), What-If Pricing Elasticity Simulation, and MLOps Chronological Backtesting.

---

## 📌 Executive Summary

The **AI Sales Forecasting & Demand Intelligence Platform** is an enterprise-grade predictive analytics and supply chain optimization system engineered to solve the three most critical challenges in modern retail and commerce:
1. **Stockouts & Lost Revenue:** Predicting customer demand surges before they trigger inventory depletion.
2. **Excess Holding Costs & Working Capital Lockup:** Calculating dynamic Economic Order Quantities (EOQ) and statistical Safety Stock to avoid costly overstocking.
3. **Promotional & Price Elasticity Uncertainty:** Simulating the impact of discounts and marketing spend on unit velocity and gross margin before launching campaigns.

The platform processes multi-year transaction streams across **12 retail store outlets**, **20 commercial SKUs** across 5 categories, and **18 annual marketing campaigns**. It applies strict **chronological out-of-time backtesting (zero future-data leakage)** and cyclical trigonometric encoding ($\sin/\cos$), benchmarking 6 machine learning models to deploy the top-performing **Histogram Gradient Boosting Regressor ($R^2 = 0.9315$, $\text{WAPE} = 16.51\%$)**.

---

## 🌟 Key Features & Architectural Capabilities

### 1. Zero-Leakage Time-Series Feature Engineering
- **Strict Chronological Splitting:** Validates models strictly on unseen out-of-time future data (latest 90 days), avoiding the data-leakage flaws of random row splitting.
- **Cyclical Trigonometric Transformations:** Encodes `Month`, `DayOfWeek`, and `DayOfYear` using continuous $\sin(2\pi t / T)$ and $\cos(2\pi t / T)$ waveforms so calendar boundaries remain continuous.
- **Commercial Retail Calendar Flags:** Models weekend footfall lifts, month-end/month-start surges, and payday purchasing cycles (days 28–31 and 1–4).
- **Price Elasticity & Marketing Indicators:** Logarithmic marketing spend transforms ($\log(1 + \text{spend})$) and relative discount depth ratios ($\text{Price} / \text{Base Price}$).

### 2. Multi-Model MLOps Benchmarking Leaderboard
Benchmarks 6 machine learning architectures across industry-standard supply chain metrics:
- **Weighted Absolute Percentage Error (WAPE):** $\frac{\sum |y - \hat{y}|}{\sum y} \times 100\%$ (volume-weighted, avoids division by zero).
- **Mean Absolute Error (MAE)** & **Root Mean Squared Error (RMSE)**.
- **Coefficient of Determination ($R^2$)**.
- **Forecast Tracking Signal / Bias (%):** Measures whether the model systematically over-forecasts or under-forecasts.

### 3. Supply Chain & Inventory Optimization Engine
Translates predictive demand into automated warehouse replenishment decisions:
- **Dynamic Safety Stock ($SS$):**
  $$SS = Z_{\alpha} \times \sqrt{L \cdot \sigma_d^2 + d^2 \cdot \sigma_L^2}$$
  *(Considers both daily demand variance $\sigma_d$ and vendor delivery lead time volatility $\sigma_L$ at 90%, 95%, 98%, or 99% service levels).*
- **Dynamic Reorder Point ($ROP$):**
  $$ROP = (d_{\text{daily}} \times L) + SS$$
- **Economic Order Quantity ($EOQ$ - Wilson Formula):**
  $$EOQ = \sqrt{\frac{2 \cdot D \cdot S}{H}}$$
- **ABC Inventory Classification:** Automated Pareto 80/20 stratification (Class A: Top 80% revenue, Class B: 15%, Class C: 5%).
- **Automated Purchase Order (PO) Generator:** Flags critical stockouts and generates exportable procurement orders with estimated capital requirements.

### 4. 🔮 5 Distinct Operational Prediction & Forecast Methods
The system provides five distinct methods for business decision-makers:
- **Way 1: 📈 Multi-Horizon Recursive Trajectory (7 to 90 Days):** Full recursive time-series curves with 95% shaded confidence intervals, peak velocity day, cumulative sales, and daily CSV export.
- **Way 2: 🎯 Single-Date Point & Sensitivity Prediction:** Instant point forecast for a target calendar date evaluating promotional discount depth (0%–50%), marketing spend, weekend lifts, and Q4 festive seasonality.
- **Way 3: ⚖️ Multi-Strategy Commercial Price Elasticity Comparison:** Side-by-side evaluation of 4 strategies (Baseline MSRP, 15% Promo, 30% Flash Sale, +10% Markup) with an AI Commercial Recommendation identifying the profit-maximizing option.
- **Way 4: 🏬 Cross-Store & Regional Comparative Forecast:** Simultaneous demand projection across all stores and territories in the active CSV dataset, with revenue share % ranking.
- **Way 5: 📦 Supply Chain Replenishment & Stockout Horizon:** Calculates dynamic Safety Stock, Reorder Point (ROP), and Economic Order Quantity (EOQ), outputting automated Purchase Orders (PO).

### 5. "What-If" Business & Price Elasticity Simulator
- Side-by-side scenario simulation comparing **Standard Baseline**, **Moderate Promotion (15% Off)**, **Aggressive Flash Sale (30% Off)**, and **Premium Pricing (+10%)**.
- Estimates resulting unit velocity, gross revenue, cost of goods sold (COGS), and net profit margin.

### 6. Dynamic Scoping for 9 Diverse Regional & Sector CSV Datasets
When any uploaded or pre-loaded CSV file is selected, the platform dynamically derives products, stores, and inventory specifically for that file, completely preventing catalog bleeding:
- `delhi_appliances_q2.csv` (North Region – Appliances: ₹129–₹349)
- `mumbai_electronics_q1.csv` (West Region – Laptops & Tech: ₹49–₹1,299)
- `bangalore_fashion_q3.csv` (South Region – Apparel: ₹29–₹129)
- `west_mumbai_flagship_premium_tech.csv` (West Region – Premium Tech: ₹8,499–₹1,45,000)
- `north_delhi_hypermarket_smart_home.csv` (North Region – Smart Home: ₹16,500–₹78,000)
- `south_bengaluru_express_apparel_wear.csv` (South Region – Athleisure: ₹1,899–₹12,499)
- `central_indore_superstore_lifestyle_home.csv` (Central Region – Furniture: ₹3,499–₹36,000)
- `east_kolkata_retail_organic_gourmet.csv` (East Region – Gourmet: ₹450–₹5,200)
- `festive_diwali_mega_surge_sales.csv` (Pan-India – Festive Surge: ₹6,999–₹1,19,999)

### 7. Enterprise REST API Microservice
Standardized REST endpoints for ERP (SAP, Oracle, NetSuite) and CRM integrations:
- `GET /health` • `GET /api/v1/model-info` • `GET /api/v1/leaderboard`
- `GET /api/v1/products` • `GET /api/v1/stores` • `GET /api/v1/inventory`
- `POST /api/v1/predict` • `POST /api/v1/forecast` • `POST /api/v1/inventory/alerts` • `POST /api/v1/simulate`

---

## 📊 Model Leaderboard (Out-of-Time Backtesting)

Evaluated on held-out **1,092 out-of-time test transactions** spanning the most recent 90-day horizon:

| Algorithm | WAPE (%) | MAE ($) | RMSE ($) | $R^2$ Score | Forecast Bias (%) | Training Time | Status |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **HistGradientBoosting** | **16.51%** | **\$3,313.18** | **\$6,301.58** | **0.9315** | -9.03% | 0.62s | **Rank 1 (Production)** |
| **Random Forest** | 17.15% | \$3,440.31 | \$6,248.92 | 0.9326 | -3.93% | 2.62s | Rank 2 |
| **Extra Trees** | 17.01% | \$3,412.25 | \$6,282.37 | 0.9319 | -6.38% | 1.76s | Rank 3 |
| **Gradient Boosting** | 17.15% | \$3,439.87 | \$6,757.26 | 0.9212 | -10.94% | 9.83s | Rank 4 |
| **Decision Tree** | 22.56% | \$4,525.96 | \$9,317.66 | 0.8502 | -2.69% | 0.17s | Rank 5 |
| **Ridge Regression** | 35.99% | \$7,220.19 | \$13,929.73 | 0.6651 | -10.75% | 0.03s | Rank 6 |

---

## 📁 Relational Enterprise Datasets & CSV File Locations

All datasets are stored in the project's [`dataset/`](file:///c:/Users/visha/OneDrive/Desktop/AI_Sales_Forecasting/dataset) folder:

| Dataset File | Physical File Path on PC | Scope & Attributes | Records |
|:---|:---|:---|:---:|
| `sales_transactions.csv` | `C:\Users\visha\OneDrive\Desktop\AI_Sales_Forecasting\dataset\sales_transactions.csv` | Multi-year retail order streams across stores, products, prices, discounts, and regional distribution | **16,430 rows** |
| `products.csv` | `C:\Users\visha\OneDrive\Desktop\AI_Sales_Forecasting\dataset\products.csv` | Master SKU catalog with base MSRP, unit costs, supplier lead times, volatility, and MOQ | **20 SKUs** |
| `stores.csv` | `C:\Users\visha\OneDrive\Desktop\AI_Sales_Forecasting\dataset\stores.csv` | Retail store network across North, South, East, West, Central with square footage & format multipliers | **12 Outlets** |
| `inventory_levels.csv` | `C:\Users\visha\OneDrive\Desktop\AI_Sales_Forecasting\dataset\inventory_levels.csv` | Current stock, safety buffers, dynamic ROP, EOQ, holding costs, and health status | **20 SKUs** |
| `marketing_campaigns.csv` | `C:\Users\visha\OneDrive\Desktop\AI_Sales_Forecasting\dataset\marketing_campaigns.csv` | Multi-channel advertising campaigns, discount depth, media channel, and lift expectations | **18 Campaigns** |
| `sales.csv` | `C:\Users\visha\OneDrive\Desktop\AI_Sales_Forecasting\dataset\sales.csv` | Synchronized backward-compatible sales dataset | **16,430 rows** |

### 📂 How to Load a Custom CSV File Location

You can supply your own custom sales CSV from any folder on your computer in 3 ways:
1. **From the Web Dashboard Sidebar:** Select **"Custom CSV Path on PC"** and enter the full path to your CSV file (e.g., `D:\MyData\sales.csv` or `C:\Users\visha\Downloads\sales.csv`), then click **"📂 Load CSV from Path"**.
2. **Drag-and-Drop Uploader:** Select **"Upload New CSV"** in the sidebar to upload any sales CSV file directly. You can inspect it immediately or click **"💾 Save as Default Project Dataset"**.
3. **Multi-CSV Ingestion Tab:** Use the Multi-CSV Ingestion Tab to drop multiple regional or monthly CSV files and merge them together automatically.

---

## 🏗️ Repository Architecture

```text
AI_Sales_Forecasting/
│
├── dataset/                                # 5 Multi-Table Enterprise Relational CSVs
│   ├── sales_transactions.csv             # 16,428 Retail transaction records
│   ├── products.csv                       # Master SKU catalog with unit costs & lead times
│   ├── stores.csv                         # Store network directory with format multipliers
│   ├── inventory_levels.csv               # Live stock, safety stock buffers, ROP & EOQ
│   └── marketing_campaigns.csv            # Annual promotional calendar & budgets
│
├── src/                                   # Core Production Engine Package
│   ├── __init__.py                        # Package initialization
│   ├── config.py                          # Global paths, constants, and hyperparameters
│   ├── data_pipeline.py                   # Ingestion, validation, and realistic data generator
│   ├── feature_engineering.py             # Cyclical sin/cos, pricing elasticity, calendar flags
│   ├── model_trainer.py                   # Chronological CV, benchmarking, and serialization
│   ├── forecaster.py                      # Multi-horizon inference & prediction intervals
│   ├── supply_chain.py                    # Safety stock, ROP, EOQ, ABC analysis & stockout alerts
│   └── api_service.py                     # Flask REST API microservice implementation
│
├── model/                                 # Serialized Production Artifacts
│   ├── model.pkl                          # Serialized top model (HistGradientBoosting)
│   ├── model_comparison.csv & .json       # Multi-model benchmarking leaderboard
│   ├── feature_importance.csv             # Explainable AI (XAI) feature importance rankings
│   └── categorical_encoders.pkl           # Robust categorical encoders with unknown handlers
│
├── tests/                                 # Automated Test Suite (100% Passing)
│   ├── test_pipeline.py                   # Data pipeline, feature engineering, and math tests
│   └── test_api.py                        # REST API endpoint integration tests
│
├── archive_college/                       # Safely archived previous academic synopsis/report files
│
├── app.py                                 # Streamlit 6-Tab Executive Web Dashboard (Enterprise)
├── college_dashboard.py                   # Simple College Presentation & Viva Mode Dashboard
├── api.py                                 # REST API CLI entrypoint
├── train_model.py                         # Retraining CLI entrypoint
├── predict.py                             # Modular inference interface
├── preprocessing.py                       # Backwards-compatible preprocessing wrapper
├── requirements.txt                       # Project dependencies
├── run_project.bat                        # 1-Click interactive batch runner
└── README.md                              # Enterprise documentation
```

---

## 🚀 Quick Start Guide

### 1. Installation
Clone or open the project folder in your terminal:
```bash
python -m pip install -r requirements.txt
```

### 2. 1-Click Interactive Batch Launcher (Windows)
Double-click `run_project.bat` or run:
```cmd
run_project.bat
```
Menu options:
- `[1]` Launch Simple Forecaster App (`simple_app.py`) **[Fast, Clean UI]**
- `[2]` Launch College Presentation Dashboard (`college_dashboard.py`) **[College Viva Defense Mode]**
- `[3]` Launch Enterprise Executive Web Dashboard (`app.py`) **[Full Platform]**
- `[4]` Start Enterprise REST API Server (`http://127.0.0.1:5000`)
- `[5]` Retrain & Benchmark ML Models
- `[6]` Run Automated Unit & Integration Tests (pytest)
- `[7]` **Launch Multi-CSV Ingestion Web Portal (`csv_upload_portal.py`) [NEW WEBSITE]**
- `[8]` Run CLI Tool for Merging CSV Files (`merge_csv.py`)
- `[9]` Regenerate Enterprise Multi-Store Datasets

---

## 📁 Multi-CSV Dataset Ingestion Website Portal

A dedicated, comprehensive web application designed specifically for batch uploading, schema-validating, deduplicating, and merging multiple sales CSV files.

### 🌟 Features of the Multi-CSV Website:
1. **Multi-File Drag & Drop Upload:** Select or drag multiple CSV transaction files at once.
2. **Change CSV File Name Live:** Rename any uploaded CSV file directly on screen before merging (e.g. rename to `mumbai_q4_custom.csv`).
3. **Interactive Cell Editor (`st.data_editor`):** Click any cell on screen to modify product names, prices, quantities, dates, or add/delete rows.
4. **Different & Unique Values Tool:** Click **"🎲 Add Unique Value Variance"** to apply realistic jitter so no two rows or files have identical/repetitive values.
5. **Dynamic Multi-CSV Generator:** Automatically synthesize 2 to 6 distinct CSV files with unique filenames and different product/pricing/demand values.
6. **Pre-Packaged Diverse Real-World CSVs:** Bundled ready-to-test CSV files in `dataset/sample_uploads/` with completely distinct product lines, varied price tiers (₹450 to ₹1,45,000), and different demand quantities.
7. **Smart Column Alias Mapping:** Normalizes any variations in raw headers (e.g., `order_date` $\rightarrow$ `Date`, `units` / `qty` $\rightarrow$ `Quantity`, `selling_price` $\rightarrow$ `Actual_Price`, `revenue` $\rightarrow$ `Sales`).
8. **Missing Field Auto-Imputation:** Gracefully computes missing `Unit_Cost`, `Cost`, `Profit`, `Month`, `Quarter`, `Year`, `Holiday_Season`, and `Weekend_Flag`.
9. **Zero Data Loss Deduplication:** Deduplicates on `(Date, Product, Region, Store_Format, Quantity, Sales)` while preserving historical transactions.
10. **Automatic Dataset Backups:** Automatically creates `.bak` copy prior to saving merged results.
11. **Live Demand Prediction for Changed / New Names:** Predict sales revenue, unit demand, and confidence intervals for any custom product.
12. **Instant ML Retraining:** One-click button right on the web portal to retrain the HistGradientBoosting ML model on the newly ingested data!

### 🚀 How to Launch the Multi-CSV Website:
- **Method 1 (Dedicated Batch File):**
  Double-click `run_csv_website.bat`
- **Method 2 (Interactive Menu):**
  Run `run_project.bat` and select Option `[7]`
- **Method 3 (Direct Terminal Command):**
  ```bash
  python -m streamlit run csv_upload_portal.py
  ```
- **Method 4 (Flask HTML Web Portal):**
  Run `python api.py` and open `http://127.0.0.1:5000/upload` in any browser!
- **Method 5 (Integrated in All Dashboards):**
  - In `app.py`: Navigate to Tab 7 (`📥 Multi-CSV Data Ingestion Portal`)
  - In `college_dashboard.py`: Select View Option 6 (`📁 Multi-CSV Dataset Ingestion Portal`)
  - In `simple_app.py`: Navigate to Tab 4 (`📁 Upload Multiple CSV Files`)

### 3. Manual Command-Line Execution
- **Launch Simple College Presentation Dashboard (Slide-by-Slide Viva Mode):**
  ```bash
  python -m streamlit run college_dashboard.py
  ```

- **Launch Streamlit Executive Enterprise Dashboard:**
  ```bash
  python -m streamlit run app.py
  ```
  python -m streamlit run app.py
  ```
  *Open your browser at `http://localhost:8501`*

- **Start REST API Microservice:**
  ```bash
  python api.py
  ```
  *API available at `http://127.0.0.1:5000`*

- **Run Automated Test Suite:**
  ```bash
  python -m pytest -v
  ```

- **Retrain All ML Models:**
  ```bash
  python train_model.py
  ```

---

## 📡 REST API Documentation & Endpoints

### 1. Health Check
`GET /health`
```json
{
  "status": "healthy",
  "service": "AI Sales Forecasting & Demand Intelligence API",
  "version": "2.0.0"
}
```

### 2. Single-Date Sales Prediction
`POST /api/v1/predict`
```json
// Request
{
  "date": "2026-11-15",
  "product": "UltraBook Pro 15",
  "region": "North",
  "store_format": "Flagship",
  "discount_percent": 10.0,
  "marketing_spend": 200.0
}

// Response
{
  "status": "success",
  "prediction": {
    "Date": "2026-11-15",
    "Product": "UltraBook Pro 15",
    "Predicted_Sales_USD": 97840.50,
    "Estimated_Units": 84,
    "Unit_Price_USD": 1169.10,
    "Gross_Profit_USD": 23080.50,
    "Gross_Margin_Percent": 23.59
  }
}
```

### 3. Multi-Horizon Demand Forecast
`POST /api/v1/forecast`
```json
// Request
{
  "start_date": "2026-11-01",
  "horizon_days": 14,
  "product": "UltraBook Pro 15",
  "region": "North"
}

// Response
{
  "status": "success",
  "product": "UltraBook Pro 15",
  "horizon_days": 14,
  "total_projected_sales": 1385420.00,
  "total_projected_units": 1066,
  "daily_forecast": [...]
}
```

### 4. Inventory Alerts & Reorder Assessment
`POST /api/v1/inventory/alerts`
```json
// Request
{
  "demand_multiplier": 1.25,
  "lead_time_delay_days": 3
}

// Response
{
  "status": "success",
  "total_skus": 20,
  "critical_skus_count": 4,
  "total_replenishment_cost_usd": 482150.00,
  "critical_alerts": [...]
}
```

---

## 🛍️ Simple Forecaster Web App (`simple_app.py`)

A clean, fast, lightweight 1-page Streamlit application designed for quick live demonstrations and non-technical users:
- **Clean 2-Column Interface:** Input parameters on the left, instant live AI predictions on the right.
- **Real-Time Economics:** Shows Predicted Revenue in Indian Rupees (₹), Estimated Unit Demand, Gross Profit (₹), and Margin %.
- **Multi-Day Horizon Curve:** Interactive Plotly trend chart with 95% Confidence Intervals.
- **Dynamic Supply Chain Box:** Live Safety Stock ($SS$) and Reorder Point ($ROP$) calculation for the selected SKU.
- **Quick Demo Presets:** One-click presets for Diwali Electronics Rush, Normal Weekday Demand, and Clearance Sales.

### Launching the Simple App:
```bash
# Via interactive launcher menu (Select Option 1):
run_project.bat

# Or directly via Streamlit:
streamlit run simple_app.py
```

---

## 🎓 College Presentation & Viva Voce Dashboard (`college_dashboard.py`)

A specialized, simple, high-contrast academic dashboard designed for project seminars, college defense, and submission to evaluators:

### 6 Selectable View Options:
1. **🎓 View 1: Slide Presentation View (Step-by-Step Seminar Mode)**
   - Formatted like clean projector slides: Problem Statement, Cyclical Sin/Cos Trigonometric Waves, 6-Algorithm Benchmarking, Supply Chain Equations, and Viva Voce Q&A Cheat Sheet.
2. **🔮 View 2: Live Forecast & Submit Sandbox (3 Form Options)**
   - **Option A:** Single Day Demand & Margin Prediction Form (`st.form` with Submit button).
   - **Option B:** Multi-Day Horizon Demand Curve Form (7 to 60-day forecasts with 95% Confidence Bounds).
   - **Option C:** Pricing Elasticity & Discount Simulator Form (Side-by-side revenue vs gross profit trade-offs).
3. **📦 View 3: Supply Chain & ROP Optimizer Form**
   - Real-time calculation submit form for Dynamic Safety Stock ($SS$), Reorder Point ($ROP$), and Economic Order Quantity ($EOQ$).
4. **📊 View 4: ML Model Benchmarking Leaderboard**
   - Direct comparison of 6 algorithms (WAPE %, $R^2$, MAE) and explainable AI feature importance.
5. **📋 View 5: College Submission Dossier & Printable Report**
   - Custom student/candidate submission form (Student Name, Roll No, Guide, College) that generates a formal College Submission Dossier with 1-click **Downloadable HTML** (Ctrl+P print friendly) and **Markdown** reports.
6. **📁 View 6: Multi-CSV Dataset Ingestion & Merging Portal**
   - Drag-and-drop batch upload for multiple sales CSV files simultaneously without crashes.
   - **One-File-at-a-Time Screen View:** Interactive selectbox allows inspecting individual uploaded CSV files one by one with distinct metrics, record tables, and daily revenue charts.
   - Resilient against mixed encodings (`UTF-8`, `UTF-8-SIG`, `CP1252`, `Latin-1`), delimiters (`,`, `;`, `\t`), messy currency symbols (`₹`, `Rs.`, `INR`, `$`, commas, percent signs), and mixed date formats (`DD/MM/YYYY`, `YYYY-MM-DD`).
   - One-click master merge with composite deduplication and 1-click **Download Consolidated Master CSV** button.

### Launching the Presentation Dashboard:
```bash
# Via interactive launcher menu (Select Option 2):
run_project.bat

# Or directly via Streamlit:
streamlit run college_dashboard.py
```

---

## 🏛️ System Architecture

```mermaid
flowchart TD
    subgraph Data Tier
        A1[sales_transactions.csv<br/>16,428 Records]
        A2[products.csv<br/>20 SKUs & Costs]
        A3[stores.csv<br/>12 Outlets]
        A4[inventory_levels.csv<br/>Buffers & Lead Times]
    end

    subgraph Feature Engineering
        B1[Calendar & Payday Flags]
        B2[Trigonometric Sin/Cos Waves]
        B3[Price Elasticity Ratios]
        B4[Categorical Encoders]
    end

    subgraph MLOps Backtesting
        C1[Chronological Out-of-Time Split]
        C2[TimeSeriesSplit 5-Fold CV]
        C3[6-Model Benchmarking]
        C4[Winner: HistGradientBoosting<br/>R²=0.9315 | WAPE=16.51%]
    end

    subgraph Operational Engines
        D1[Multi-Horizon Forecaster<br/>95% Confidence Intervals]
        D2[Dynamic Safety Stock & ROP<br/>EOQ Wilson Formula]
        D3[What-If Price Elasticity Simulator]
    end

    subgraph Presentation & Integration
        E1[Streamlit Executive Dashboard<br/>6 Interactive Tabs & Plotly]
        E2[Flask REST API Microservices<br/>11 Enterprise Endpoints]
    end

    Data Tier --> Feature Engineering
    Feature Engineering --> MLOps Backtesting
    MLOps Backtesting --> Operational Engines
    Operational Engines --> E1
    Operational Engines --> E2
```

---

## 📦 Academic Artifacts Archive Notice
The previous college synopsis and project report documents have been preserved in the [`archive_college/`](file:///c:/Users/visha/OneDrive/Desktop/AI_Sales_Forecasting/archive_college) folder.
