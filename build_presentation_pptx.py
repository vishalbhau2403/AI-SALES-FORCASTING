"""
Build Professional 16:9 Widescreen PowerPoint Presentation (.pptx)
College: Dr. J. J. Magdum College of Engineering, Jaysingpur (MCA Department)
Student: Vishal Raju Shinde (Roll No. 50)
Guide: Prof. V. A. Landage | Project Coordinator: Prof. S. A. Bhagwat
"""

import os
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation_pptx(output_path: str):
    prs = Presentation()
    # Set to 16:9 widescreen: 13.33 x 7.5 inches
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    blank_layout = prs.slide_layouts[6]
    img_dir = Path("college_deliverables/images")

    # Colors
    c_navy = RGBColor(30, 58, 138)
    c_gold = RGBColor(217, 119, 6)
    c_slate = RGBColor(71, 85, 105)
    c_white = RGBColor(255, 255, 255)
    c_dark = RGBColor(15, 23, 42)
    c_light_bg = RGBColor(248, 250, 252)

    def add_slide_frame(slide, title_text, subtitle_text):
        # Top banner
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.55))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = c_navy
        top_bar.line.fill.background()

        gold_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.55), Inches(13.333), Inches(0.06))
        gold_line.fill.solid()
        gold_line.fill.fore_color.rgb = c_gold
        gold_line.line.fill.background()

        # Header text
        tf = top_bar.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = "Dr. J. J. Magdum College of Engineering, Jaysingpur  |  Department of MCA  |  Academic Year 2026–27"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_white
        p.alignment = PP_ALIGN.LEFT

        # Slide Title & Subtitle box
        t_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.72), Inches(12.13), Inches(0.85))
        tf_t = t_box.text_frame
        p_t = tf_t.paragraphs[0]
        p_t.text = title_text
        p_t.font.size = Pt(20)
        p_t.font.bold = True
        p_t.font.color.rgb = c_navy

        p_sub = tf_t.add_paragraph()
        p_sub.text = subtitle_text
        p_sub.font.size = Pt(11)
        p_sub.font.italic = True
        p_sub.font.color.rgb = c_slate

        # Footer line
        f_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(7.0), Inches(12.13), Inches(0.02))
        f_line.fill.solid()
        f_line.fill.fore_color.rgb = RGBColor(203, 213, 225)
        f_line.line.fill.background()

        # Footer text
        f_box = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(12.13), Inches(0.35))
        tf_f = f_box.text_frame
        p_f = tf_f.paragraphs[0]
        p_f.text = "AI Sales Forecasting Using Machine Learning  |  Candidate: Vishal Raju Shinde (Roll No. 50)  |  Guide: Prof. V. A. Landage"
        p_f.font.size = Pt(9.5)
        p_f.font.color.rgb = c_slate

    # -------------------------------------------------------------------------
    # SLIDE 1: Title Slide
    # -------------------------------------------------------------------------
    s1 = prs.slides.add_slide(blank_layout)
    # Background
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = RGBColor(248, 250, 252)
    bg1.line.fill.background()

    # Left accent bars
    bar1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.35), Inches(7.5))
    bar1.fill.solid()
    bar1.fill.fore_color.rgb = c_navy
    bar1.line.fill.background()

    bar2 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.35), Inches(0), Inches(0.12), Inches(7.5))
    bar2.fill.solid()
    bar2.fill.fore_color.rgb = c_gold
    bar2.line.fill.background()

    # Title content
    tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(11.8), Inches(6.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "DR. J. J. MAGDUM TRUST’S (NO. E/902)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_slate

    p = tf1.add_paragraph()
    p.text = "DR. J. J. MAGDUM COLLEGE OF ENGINEERING, JAYSINGPUR"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = tf1.add_paragraph()
    p.text = "Autonomous Institute  |  NAAC ‘A’ Grade  |  NBA Accredited  |  Affiliated to Shivaji University, Kolhapur"
    p.font.size = Pt(11)
    p.font.color.rgb = c_slate

    p = tf1.add_paragraph()
    p.text = "DEPARTMENT OF MASTER OF COMPUTER APPLICATION (MCA)  •  MAJOR PROJECT PRESENTATION"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = c_gold
    p.space_after = Pt(20)

    p = tf1.add_paragraph()
    p.text = "AI SALES FORECASTING USING MACHINE LEARNING"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = tf1.add_paragraph()
    p.text = "Enterprise Multi-Store Demand Forecasting, Dynamic Inventory Optimization (ROP / EOQ) & MLOps Backtesting"
    p.font.size = Pt(14)
    p.font.color.rgb = c_slate
    p.space_after = Pt(30)

    # Info cards at bottom
    info_box = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.7), Inches(11.8), Inches(2.2))
    info_box.fill.solid()
    info_box.fill.fore_color.rgb = c_white
    info_box.line.color.rgb = RGBColor(203, 213, 225)
    tf_i = info_box.text_frame
    tf_i.word_wrap = True

    pi = tf_i.paragraphs[0]
    pi.text = "PROJECT METADATA & ACADEMIC CREDENTIALS"
    pi.font.size = Pt(11)
    pi.font.bold = True
    pi.font.color.rgb = c_gold
    pi.space_after = Pt(6)

    pi2 = tf_i.add_paragraph()
    pi2.text = "Candidate: Vishal Raju Shinde  |  Roll Number: 50  |  Course: Master of Computer Application (MCA)\nProject Guide: Prof. V. A. Landage  |  Project Coordinator: Prof. S. A. Bhagwat\nDean of R&D: Prof. P. Belgali  |  Head of Department: Prof. P. V. Kothawale"
    pi2.font.size = Pt(11.5)
    pi2.font.color.rgb = c_dark

    # -------------------------------------------------------------------------
    # SLIDE 2: Executive Summary & Project Motivation
    # -------------------------------------------------------------------------
    s2 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s2, "Executive Summary & Commercial Motivation", "Solving Retail's $1.1T Dilemma: Stockout Losses vs Working Capital Lockup")

    tb2_l = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.7), Inches(5.9), Inches(5.0))
    tb2_l.fill.solid()
    tb2_l.fill.fore_color.rgb = RGBColor(254, 242, 242)
    tb2_l.line.color.rgb = RGBColor(252, 165, 165)
    tf2_l = tb2_l.text_frame
    tf2_l.word_wrap = True
    p = tf2_l.paragraphs[0]
    p.text = "The Retail Supply Chain Dilemma:"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = RGBColor(185, 28, 28)
    p.space_after = Pt(10)
    p = tf2_l.add_paragraph()
    p.text = "• $1.1 Trillion Lost Globally: Retailers suffer immense financial losses due to unexpected stockouts on high-velocity SKUs.\n• Working Capital Lockup: Inaccurate demand estimation results in excess warehouse safety stock and >20% holding costs.\n• Commercial Promotional Blindspots: Planners guess discount elasticity, frequently slashing margins unnecessarily.\n• Excel / Moving Average Limitations: Naive moving averages fail to model nonlinear seasonal surges, lead-time delays, and multi-store footfall variance."
    p.font.size = Pt(11)
    p.font.color.rgb = c_dark

    tb2_r = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.7), Inches(5.9), Inches(5.0))
    tb2_r.fill.solid()
    tb2_r.fill.fore_color.rgb = RGBColor(240, 253, 244)
    tb2_r.line.color.rgb = RGBColor(134, 239, 172)
    tf2_r = tb2_r.text_frame
    tf2_r.word_wrap = True
    p = tf2_r.paragraphs[0]
    p.text = "The Engineered AI Solution:"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = RGBColor(21, 128, 61)
    p.space_after = Pt(10)
    p = tf2_r.add_paragraph()
    p.text = "• 93.15% R² & 16.51% WAPE Accuracy: Benchmarks 6 ML regressors with strict chronological out-of-time backtesting.\n• 5 Operational Prediction Ways: Continuous trajectories (95% CI), single-date sensitivity, price elasticity, cross-store forecasts, and replenishment.\n• Dynamic SCM Replenishment Engine: Automated statistical Safety Stock, Reorder Point (ROP), and Wilson EOQ with exportable POs.\n• Multi-CSV Ingestion Portal: Ingests, normalizes, inspects, and renames SKUs across 9 diverse regional datasets with zero catalog bleed."
    p.font.size = Pt(11)
    p.font.color.rgb = c_dark

    # -------------------------------------------------------------------------
    # SLIDE 3: System Architecture
    # -------------------------------------------------------------------------
    s3 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s3, "System Architecture & Technical Pipeline", "End-to-End Modular Pipeline from Multi-CSV Ingestion to Multi-Horizon Inference")
    if (img_dir / "system_architecture_diagram.png").exists():
        s3.shapes.add_picture(str(img_dir / "system_architecture_diagram.png"), Inches(1.5), Inches(1.75), width=Inches(10.3))

    # -------------------------------------------------------------------------
    # SLIDE 4: Zero-Leakage Feature Engineering
    # -------------------------------------------------------------------------
    s4 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s4, "Zero-Leakage Time-Series Feature Engineering", "Mathematical Transformations for Calendar Periodicity and Price Elasticity")

    tb4 = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.7), Inches(12.13), Inches(5.0))
    tb4.fill.solid()
    tb4.fill.fore_color.rgb = c_light_bg
    tb4.line.color.rgb = RGBColor(203, 213, 225)
    tf4 = tb4.text_frame
    tf4.word_wrap = True

    p = tf4.paragraphs[0]
    p.text = "Feature Matrix Mathematical Formulations:"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(12)

    features = [
        ("1. Cyclical Trigonometric Waveforms:", "Month: sin(2πm/12), cos(2πm/12)  |  Day of Week: sin(2πd/7), cos(2πd/7)  |  Day of Year: sin(2πt/365.25), cos(2πt/365.25)\nEliminates mathematical discontinuity between Dec 31 and Jan 1, and Sunday to Monday."),
        ("2. Commercial Payday Cycle Indicators:", "Payday Window Flag: [Day ∈ {1,2,3,4} ∪ {28,29,30,31}]\nModels consumer purchasing bursts coinciding with monthly salary disbursements."),
        ("3. Relative Price Elasticity Ratio:", "Ratio: Actual Price / Base MSRP  |  Discount Depth: Discount % / 100\nEnables regression algorithms to learn non-linear unit demand lifts per percentage markdown."),
        ("4. Logarithmic Marketing Transformation:", "Diminishing Return Feature: log(1 + Marketing Spend)\nPrevents artificial explosive demand projections under aggressive advertising budgets."),
        ("5. Strict Out-of-Time Chronological Split:", "Train: Days 1 to (N - 90)  |  Test: Days (N - 89) to N (Latest 90 days held-out)\nEnsures zero future-data leakage; reflects true production retail deployment.")
    ]
    for title, desc in features:
        pt = tf4.add_paragraph()
        pt.text = title
        pt.font.bold = True
        pt.font.size = Pt(11)
        pt.font.color.rgb = c_navy
        pd = tf4.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(10)
        pd.font.color.rgb = c_dark
        pd.space_after = Pt(6)

    # -------------------------------------------------------------------------
    # SLIDE 5: Machine Learning Model Benchmarking & Leaderboard
    # -------------------------------------------------------------------------
    s5 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s5, "Model Benchmarking & MLOps Leaderboard", "Empirical Out-of-Time Backtesting Results across 1,092 Test Transactions")
    if (img_dir / "model_benchmark_chart.png").exists():
        s5.shapes.add_picture(str(img_dir / "model_benchmark_chart.png"), Inches(0.6), Inches(1.8), width=Inches(6.2))

    tb5 = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.1), Inches(1.8), Inches(5.6), Inches(4.8))
    tb5.fill.solid()
    tb5.fill.fore_color.rgb = c_light_bg
    tb5.line.color.rgb = RGBColor(203, 213, 225)
    tf5 = tb5.text_frame
    tf5.word_wrap = True
    p = tf5.paragraphs[0]
    p.text = "Leaderboard Summary (90-Day Test):"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(8)

    p = tf5.add_paragraph()
    p.text = "1. HistGradientBoosting (Production Champion):\n   • WAPE: 16.51%  |  R²: 0.9315  |  MAE: $3,313  |  Time: 0.62s\n   • 4x faster training latency than standard GBDT.\n\n2. Random Forest Regressor (Rank 2):\n   • WAPE: 17.15%  |  R²: 0.9326  |  MAE: $3,440  |  Time: 2.62s\n   • Highest variance explained (93.26% R²).\n\n3. Extra Trees Regressor (Rank 3):\n   • WAPE: 17.01%  |  R²: 0.9319  |  MAE: $3,412\n\n4. Gradient Boosting (Rank 4): WAPE 17.15%, R² 0.9212\n5. Decision Tree (Rank 5): WAPE 22.56%, R² 0.8502\n6. Ridge Regression (Rank 6): WAPE 35.99%, R² 0.6651\n   • Linear baseline fails on nonlinear elasticity."
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_dark

    # -------------------------------------------------------------------------
    # SLIDE 6: Way 1 - Multi-Horizon Demand Trajectory
    # -------------------------------------------------------------------------
    s6 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s6, "Way 1: Continuous Multi-Horizon Trajectory (7 to 90 Days)", "Recursive Time-Series Simulation with 95% Confidence Interval Uncertainty Bands")
    if (img_dir / "forecast_trajectory_chart.png").exists():
        s6.shapes.add_picture(str(img_dir / "forecast_trajectory_chart.png"), Inches(0.6), Inches(1.8), width=Inches(6.8))

    tb6 = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.7), Inches(1.8), Inches(5.0), Inches(4.8))
    tb6.fill.solid()
    tb6.fill.fore_color.rgb = c_light_bg
    tb6.line.color.rgb = RGBColor(203, 213, 225)
    tf6 = tb6.text_frame
    tf6.word_wrap = True
    p = tf6.paragraphs[0]
    p.text = "Trajectory Capabilities:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(8)
    p = tf6.add_paragraph()
    p.text = "• Recursive Dynamic Horizons: 7, 14, 30, 60, or 90 days ahead.\n• 95% Confidence Intervals: Shaded uncertainty bands calculated as [y_hat ± 1.96 * sigma_error].\n• Cumulative Demand Curve: Projects total units and cumulative revenue velocity for bulk contract negotiations.\n• Commercial Interactive Controls: Planned discount depth (0%–40%) and daily marketing budget ($50–$800).\n• Procurement Export: Instant CSV download of daily demand trajectory."
    p.font.size = Pt(10.5)
    p.font.color.rgb = c_dark

    # -------------------------------------------------------------------------
    # SLIDE 7: Way 3 - Price Elasticity & What-If Simulator
    # -------------------------------------------------------------------------
    s7 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s7, "Way 3: Commercial Price Elasticity & What-If Simulator", "Side-by-Side Strategy Evaluation with Automated AI Profit Maximization Recommendation")
    if (img_dir / "price_elasticity_chart.png").exists():
        s7.shapes.add_picture(str(img_dir / "price_elasticity_chart.png"), Inches(0.6), Inches(1.8), width=Inches(6.8))

    tb7 = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.7), Inches(1.8), Inches(5.0), Inches(4.8))
    tb7.fill.solid()
    tb7.fill.fore_color.rgb = c_light_bg
    tb7.line.color.rgb = RGBColor(203, 213, 225)
    tf7 = tb7.text_frame
    tf7.word_wrap = True
    p = tf7.paragraphs[0]
    p.text = "Multi-Scenario Strategy Matrix:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(8)
    p = tf7.add_paragraph()
    p.text = "1. Standard Baseline (0% Off): Organic demand at full MSRP.\n2. Moderate Promo (15% Off): Balanced discount paired with $250 marketing budget.\n3. Flash Sale (30% Off): Clearance surge with $450 marketing spend.\n4. Premium Markup (+10%): Margin expansion testing brand loyalty.\n\n💡 AI Commercial Recommendation:\nIdentifies the profit-maximizing strategy (e.g. Moderate Promo maximizes net profit at ₹18,200 with 334 units, while Flash Sale boosts top-line sales but erodes gross margin)."
    p.font.size = Pt(10)
    p.font.color.rgb = c_dark

    # -------------------------------------------------------------------------
    # SLIDE 8: Supply Chain & Dynamic Inventory Optimization
    # -------------------------------------------------------------------------
    s8 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s8, "Way 5: Dynamic Supply Chain Optimization (ROP & EOQ)", "Translating Demand Forecasts into Actionable Warehouse Replenishment")
    if (img_dir / "inventory_abc_chart.png").exists():
        s8.shapes.add_picture(str(img_dir / "inventory_abc_chart.png"), Inches(0.6), Inches(1.8), width=Inches(6.8))

    tb8 = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.7), Inches(1.8), Inches(5.0), Inches(4.8))
    tb8.fill.solid()
    tb8.fill.fore_color.rgb = c_light_bg
    tb8.line.color.rgb = RGBColor(203, 213, 225)
    tf8 = tb8.text_frame
    tf8.word_wrap = True
    p = tf8.paragraphs[0]
    p.text = "Mathematical Replenishment Engine:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)
    p = tf8.add_paragraph()
    p.text = "• Safety Stock (SS): SS = Z_alpha * sqrt(L * sigma_d² + d² * sigma_L²)\n  Accounts for both customer demand spikes and vendor shipping lead-time volatility.\n• Reorder Point (ROP): ROP = (d_daily * L) + SS\n  Automated replenishment threshold.\n• Economic Order Quantity (EOQ): EOQ = sqrt(2 * D * S / H)\n  Minimizes combined holding and procurement costs.\n• Pareto ABC Classification: Class A (80% rev), Class B (15%), Class C (5%).\n• Automated PO Generator: Exports procurement-ready Purchase Orders."
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_dark

    # -------------------------------------------------------------------------
    # SLIDE 9: Multi-CSV Data Ingestion & Live Product Customizer
    # -------------------------------------------------------------------------
    s9 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s9, "Multi-CSV Ingestion & Scoped Product Directory", "Dynamic Catalog Scoping, Schema Normalization, and Live Name/Value Customization")

    tb9_l = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.7), Inches(5.9), Inches(5.0))
    tb9_l.fill.solid()
    tb9_l.fill.fore_color.rgb = c_light_bg
    tb9_l.line.color.rgb = RGBColor(203, 213, 225)
    tf9_l = tb9_l.text_frame
    tf9_l.word_wrap = True
    p = tf9_l.paragraphs[0]
    p.text = "Multi-CSV Ingestion Portal (Tab 7):"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(8)
    p = tf9_l.add_paragraph()
    p.text = "• Robust Schema Normalizer: Automatic detection of UTF-8, Latin-1, CP1252 encodings and comma/semicolon/tab delimiters.\n• Canonical Alias Mapping: Maps heterogeneous headers (e.g. `Item_Name`, `SKU`, `Revenue`, `Units`) to unified schema.\n• Single-File Screen Viewer: Inspect any uploaded file individually on screen with instant KPI cards, data editors, and revenue curves.\n• Variance Generation Engine: Applies randomized ±15% price and ±20% quantity jitter for realistic testing."
    p.font.size = Pt(10.5)
    p.font.color.rgb = c_dark

    tb9_r = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.7), Inches(5.9), Inches(5.0))
    tb9_r.fill.solid()
    tb9_r.fill.fore_color.rgb = c_light_bg
    tb9_r.line.color.rgb = RGBColor(203, 213, 225)
    tf9_r = tb9_r.text_frame
    tf9_r.word_wrap = True
    p = tf9_r.paragraphs[0]
    p.text = "Scoped Product Directory & Live Customizer:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(8)
    p = tf9_r.add_paragraph()
    p.text = "• Zero-Bleed Catalog Scoping: Product dropdowns strictly scoped to active file (e.g. 4 appliance SKUs for Delhi, not 21 default products).\n• Related Products Directory: Interactive table showing active SKUs, avg price, units sold, gross revenue, margins, and stock status.\n• Live SKU Renaming: Rename products with instant UI and forecaster registration updates.\n• Value Multipliers: Adjust prices (0.5x–2.5x) and demand (0.5x–3.0x) with immediate profit recalculation."
    p.font.size = Pt(10.5)
    p.font.color.rgb = c_dark

    # -------------------------------------------------------------------------
    # SLIDE 10: System Verification (35/35 Tests Passing) & Conclusions
    # -------------------------------------------------------------------------
    s10 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s10, "System Quality Assurance & Academic Outcomes", "35/35 Automated Tests Passing with 100% Verification Rate")

    tb10_l = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.7), Inches(5.9), Inches(5.0))
    tb10_l.fill.solid()
    tb10_l.fill.fore_color.rgb = RGBColor(240, 253, 244)
    tb10_l.line.color.rgb = RGBColor(134, 239, 172)
    tf10_l = tb10_l.text_frame
    tf10_l.word_wrap = True
    p = tf10_l.paragraphs[0]
    p.text = "Pytest Verification (35/35 Passing):"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = RGBColor(21, 128, 61)
    p.space_after = Pt(8)
    p = tf10_l.add_paragraph()
    p.text = "• `test_pipeline.py` (5 Tests): Feature extraction, chronological 90-day split, model convergence, inference speed (<50ms).\n• `test_api.py` (7 Tests): REST endpoints (`/predict`, `/forecast`, `/inventory`), JSON schema, error codes (HTTP 400/422).\n• `test_college_dashboard.py` (4 Tests): College syllabus compliance, evaluation metrics (MAE, RMSE, R²).\n• `test_csv_upload.py` (19 Tests): Multi-encoding parsing, batch merging, dynamic catalog scoping, all 4 prediction ways, live renaming and value adjustments.\n\nExecution Time: 7.61 seconds | 100% Pass Rate"
    p.font.size = Pt(10.5)
    p.font.color.rgb = c_dark

    tb10_r = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.7), Inches(5.9), Inches(5.0))
    tb10_r.fill.solid()
    tb10_r.fill.fore_color.rgb = c_light_bg
    tb10_r.line.color.rgb = RGBColor(203, 213, 225)
    tf10_r = tb10_r.text_frame
    tf10_r.word_wrap = True
    p = tf10_r.paragraphs[0]
    p.text = "Academic & Technical Achievements:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(8)
    p = tf10_r.add_paragraph()
    p.text = "• End-to-End ML Lifecycle: Preprocessing, feature engineering, out-of-time benchmarking, and interactive deployment.\n• Commercial Supply Chain Bridge: Direct conversion of demand forecasts into statistical warehouse replenishment.\n• Industrial Relevance: REST API microservice enabling plug-and-play ERP integration (SAP, Oracle).\n• MCA Major Project Completion: Meets all syllabus requirements for Dr. J. J. Magdum College of Engineering."
    p.font.size = Pt(10.5)
    p.font.color.rgb = c_dark

    # -------------------------------------------------------------------------
    # SLIDE 11: Final Acknowledgement Slide
    # -------------------------------------------------------------------------
    s11 = prs.slides.add_slide(blank_layout)
    bg11 = s11.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg11.fill.solid()
    bg11.fill.fore_color.rgb = c_light_bg
    bg11.line.fill.background()

    tb11 = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(1.0), Inches(10.33), Inches(5.5))
    tb11.fill.solid()
    tb11.fill.fore_color.rgb = c_white
    tb11.line.color.rgb = RGBColor(203, 213, 225)
    tf11 = tb11.text_frame
    tf11.word_wrap = True

    p = tf11.paragraphs[0]
    p.text = "THANK YOU!"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(10)

    p = tf11.add_paragraph()
    p.text = "Questions, Feedback & Discussion"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = c_gold
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(25)

    p = tf11.add_paragraph()
    p.text = "I extend my sincere gratitude to my Project Guide Prof. V. A. Landage, Project Coordinator Prof. S. A. Bhagwat, Dean of R&D Prof. P. Belgali, and Head of Department Prof. P. V. Kothawale for their invaluable mentorship and support."
    p.font.size = Pt(12)
    p.font.color.rgb = c_slate
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(25)

    p = tf11.add_paragraph()
    p.text = "Candidate: Vishal Raju Shinde  |  Roll No: 50  |  Course: Master of Computer Application (MCA)\nDr. J. J. Magdum College of Engineering, Jaysingpur"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = c_dark
    p.alignment = PP_ALIGN.CENTER

    prs.save(output_path)
    print(f"Successfully generated Presentation PPTX: {output_path} (Size: {os.path.getsize(output_path):,} bytes)")

if __name__ == "__main__":
    create_presentation_pptx("college_deliverables/AI_Sales_Forecasting_Presentation.pptx")
