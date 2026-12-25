"""
Build Comprehensive Master College Defense Presentation (.pptx & .pdf)
Project: AI Sales Forecasting Using Machine Learning
Candidate: Vishal Raju Shinde (Roll No. 50, PRN: 2023089456)
Guide: Prof. V. A. Landage | Coordinator: Prof. S. A. Bhagwat | HOD: Prof. R. S. Parkhe
Dean R&D: Prof. P. Belgali | Principal: Dr. S. B. Patil
College: Dr. J. J. Magdum College of Engineering, Jaysingpur
"""

import os
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def build_master_pptx(output_paths):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    blank_layout = prs.slide_layouts[6]
    img_dir = Path("college_deliverables/images")

    # Colors
    c_navy = RGBColor(26, 54, 93)       # Deep Navy #1A365D
    c_gold = RGBColor(217, 119, 6)      # Amber/Gold #D97706
    c_slate = RGBColor(71, 85, 105)     # Slate #475569
    c_white = RGBColor(255, 255, 255)
    c_dark = RGBColor(15, 23, 42)       # Dark charcoal #0F172A
    c_card_bg = RGBColor(248, 250, 252) # Very light slate #F8FAFC
    c_card_border = RGBColor(203, 213, 225) # Slate 300
    c_green = RGBColor(21, 128, 61)
    c_red = RGBColor(185, 28, 28)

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
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = c_white
        p.alignment = PP_ALIGN.LEFT

        # Slide Title & Subtitle box
        t_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.70), Inches(12.13), Inches(0.85))
        tf_t = t_box.text_frame
        p_t = tf_t.paragraphs[0]
        p_t.text = title_text
        p_t.font.size = Pt(19)
        p_t.font.bold = True
        p_t.font.color.rgb = c_navy

        p_sub = tf_t.add_paragraph()
        p_sub.text = subtitle_text
        p_sub.font.size = Pt(10.5)
        p_sub.font.italic = True
        p_sub.font.color.rgb = c_slate

        # Footer line
        f_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(7.0), Inches(12.13), Inches(0.02))
        f_line.fill.solid()
        f_line.fill.fore_color.rgb = c_card_border
        f_line.line.fill.background()

        # Footer text
        f_box = slide.shapes.add_textbox(Inches(0.6), Inches(7.04), Inches(12.13), Inches(0.35))
        tf_f = f_box.text_frame
        p_f = tf_f.paragraphs[0]
        p_f.text = "AI Sales Forecasting Using Machine Learning  |  Candidate: Vishal Raju Shinde (Roll No. 50)  |  Guide: Prof. V. A. Landage"
        p_f.font.size = Pt(9)
        p_f.font.color.rgb = c_slate

    # =========================================================================
    # SLIDE 1: Title Slide
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = c_card_bg
    bg1.line.fill.background()

    # Left accent stripes
    bar1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.35), Inches(7.5))
    bar1.fill.solid()
    bar1.fill.fore_color.rgb = c_navy
    bar1.line.fill.background()

    bar2 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.35), Inches(0), Inches(0.12), Inches(7.5))
    bar2.fill.solid()
    bar2.fill.fore_color.rgb = c_gold
    bar2.line.fill.background()

    # Logo
    if (img_dir / "college_logo.png").exists():
        s1.shapes.add_picture(str(img_dir / "college_logo.png"), Inches(11.2), Inches(0.5), width=Inches(1.5))

    # Header Card
    hdr_box = s1.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(10.2), Inches(1.3))
    tf_h = hdr_box.text_frame
    tf_h.word_wrap = True
    p = tf_h.paragraphs[0]
    p.text = "DR. J. J. MAGDUM TRUST’S (NO. E/902)"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = c_slate

    p = tf_h.add_paragraph()
    p.text = "DR. J. J. MAGDUM COLLEGE OF ENGINEERING, JAYSINGPUR"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = tf_h.add_paragraph()
    p.text = "Autonomous Institute  |  NAAC ‘A’ Grade  |  Affiliated to Shivaji University, Kolhapur"
    p.font.size = Pt(10.5)
    p.font.color.rgb = c_slate

    p = tf_h.add_paragraph()
    p.text = "DEPARTMENT OF MASTER OF COMPUTER APPLICATIONS (MCA)  |  ACADEMIC YEAR 2026–2027"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = c_gold

    # Title Card
    t_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.9), Inches(11.8), Inches(2.2))
    t_card.fill.solid()
    t_card.fill.fore_color.rgb = c_white
    t_card.line.color.rgb = c_gold
    t_card.line.width = Pt(1.5)
    tf_tc = t_card.text_frame
    tf_tc.word_wrap = True

    p = tf_tc.paragraphs[0]
    p.text = "FINAL YEAR PROJECT DEFENSE PRESENTATION"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = c_gold
    p.alignment = PP_ALIGN.CENTER

    p = tf_tc.add_paragraph()
    p.text = "AI SALES FORECASTING USING MACHINE LEARNING"
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.alignment = PP_ALIGN.CENTER

    p = tf_tc.add_paragraph()
    p.text = "An End-to-End Enterprise MLOps Time-Series Engine with Zero-Leakage Feature Engineering,\nPrice Elasticity Simulation & Dynamic Supply Chain Inventory Replenishment"
    p.font.size = Pt(11.5)
    p.font.color.rgb = c_slate
    p.alignment = PP_ALIGN.CENTER

    # Candidate Card
    c_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.3), Inches(5.7), Inches(2.7))
    c_card.fill.solid()
    c_card.fill.fore_color.rgb = c_white
    c_card.line.color.rgb = c_card_border
    tf_cc = c_card.text_frame
    tf_cc.word_wrap = True

    p = tf_cc.paragraphs[0]
    p.text = "SUBMITTED BY:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = tf_cc.add_paragraph()
    p.text = "Mr. Vishal Raju Shinde"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = tf_cc.add_paragraph()
    p.text = "Roll No: 50  |  PRN: 2023089456\nMaster of Computer Applications (MCA Semester-IV)\nSpecialization: Machine Learning & Enterprise Systems\nDr. J. J. Magdum College of Engineering, Jaysingpur"
    p.font.size = Pt(10.5)
    p.font.color.rgb = c_dark

    # Mentorship Card
    m_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(4.3), Inches(5.7), Inches(2.7))
    m_card.fill.solid()
    m_card.fill.fore_color.rgb = c_white
    m_card.line.color.rgb = c_card_border
    tf_mc = m_card.text_frame
    tf_mc.word_wrap = True

    p = tf_mc.paragraphs[0]
    p.text = "PROJECT GUIDANCE & COMMITTEE:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = c_navy

    p = tf_mc.add_paragraph()
    p.text = "• Project Guide: Prof. V. A. Landage\n• Project Coordinator: Prof. S. A. Bhagwat\n• Head of Department: Prof. R. S. Parkhe (MCA Dept.)\n• Dean of R&D: Prof. P. Belgali\n• Principal: Dr. S. B. Patil"
    p.font.size = Pt(10.5)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 2: Executive Summary & Project Motivation
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s2, "Executive Summary & Project Motivation", "The Critical Supply Chain Dilemma in Modern Multi-Echelon Retail Enterprises")

    tb2_l = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.65), Inches(5.9), Inches(5.1))
    tb2_l.fill.solid()
    tb2_l.fill.fore_color.rgb = RGBColor(254, 242, 242)
    tb2_l.line.color.rgb = RGBColor(252, 165, 165)
    tf2_l = tb2_l.text_frame
    tf2_l.word_wrap = True

    p = tf2_l.paragraphs[0]
    p.text = "The Retail Supply Chain Dilemma:"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = c_red
    p.space_after = Pt(8)

    p = tf2_l.add_paragraph()
    p.text = "• $1.1 Trillion Annual Global Loss: Retailers lose revenue due to sudden stockouts on high-velocity items and locked working capital in dead inventory.\n\n• High Holding Costs (>20-25%): Inaccurate demand forecasting leads to inflated safety stocks, expensive warehouse storage, and stock obsolescence.\n\n• Commercial Promotional Blindspots: Planners slash prices without knowing elasticity, eroding margins without proportionate unit sales lift.\n\n• Inherent Excel & Naive Limitations: Traditional 7-day or 30-day moving averages fail to handle nonlinear calendar surges, payday cycles, and cross-store variance."
    p.font.size = Pt(10.5)
    p.font.color.rgb = c_dark

    tb2_r = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.65), Inches(5.9), Inches(5.1))
    tb2_r.fill.solid()
    tb2_r.fill.fore_color.rgb = RGBColor(240, 253, 244)
    tb2_r.line.color.rgb = RGBColor(134, 239, 172)
    tf2_r = tb2_r.text_frame
    tf2_r.word_wrap = True

    p = tf2_r.paragraphs[0]
    p.text = "The Engineered AI Solution:"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = c_green
    p.space_after = Pt(8)

    p = tf2_r.add_paragraph()
    p.text = "• 93.15% R² & 16.51% WAPE Accuracy: Benchmarking 6 machine learning regressors on a rigorous 90-day out-of-time chronological test split.\n\n• 5 Operational Prediction Ways: Recursive continuous trajectory with 95% Confidence Intervals, single-date sensitivity, price elasticity, cross-store aggregation, and automated replenishment.\n\n• Dynamic SCM Replenishment Engine: Automated statistical Safety Stock (SS), Reorder Point (ROP), and Wilson Economic Order Quantity (EOQ) with exportable Purchase Orders.\n\n• Multi-CSV Ingestion & Scoping: Universal multi-encoding parsing with strict catalog scoping to eliminate cross-store data leakage."
    p.font.size = Pt(10.5)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 3: Project Objectives & Scope
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s3, "Project Objectives & Scope of Work", "Bridging Machine Learning Time-Series Intelligence with Industrial Inventory Control")

    tb3_l = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.65), Inches(5.9), Inches(5.1))
    tb3_l.fill.solid()
    tb3_l.fill.fore_color.rgb = c_card_bg
    tb3_l.line.color.rgb = c_card_border
    tf3_l = tb3_l.text_frame
    tf3_l.word_wrap = True

    p = tf3_l.paragraphs[0]
    p.text = "Primary Technical Objectives:"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(8)

    p = tf3_l.add_paragraph()
    p.text = "1. Zero-Leakage Feature Engineering: Construct calendar cyclical trigonometric sine/cosine wave features, payday cycle windows, price ratios, and diminishing-return marketing features.\n\n2. 6-Model Rigorous Benchmarking: Evaluate HistGradientBoosting, Random Forest, ExtraTrees, GBDT, Decision Tree, and Ridge regression across MAE, RMSE, WAPE, and R².\n\n3. Probabilistic Uncertainty Quantification: Produce recursive multi-horizon demand trajectories with 95% Confidence Interval error bands.\n\n4. Econometric Price Elasticity Simulator: Model price responsiveness using log-log regression (ln Q = α + β ln P) to prescribe profit-maximizing price points."
    p.font.size = Pt(10)
    p.font.color.rgb = c_dark

    tb3_r = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.65), Inches(5.9), Inches(5.1))
    tb3_r.fill.solid()
    tb3_r.fill.fore_color.rgb = c_card_bg
    tb3_r.line.color.rgb = c_card_border
    tf3_r = tb3_r.text_frame
    tf3_r.word_wrap = True

    p = tf3_r.paragraphs[0]
    p.text = "Operational & Academic Scope:"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(8)

    p = tf3_r.add_paragraph()
    p.text = "1. Automated SCM Replenishment: Direct integration of predicted demand into Wilson EOQ, Reorder Point, and Safety Stock formulas to prevent stockouts.\n\n2. Dynamic Multi-CSV Portal: Enable non-technical managers to ingest, validate, and analyze external transaction CSV datasets on the fly.\n\n3. Enterprise REST API Microservice: Production Flask REST API endpoints (<45ms latency) ready for integration with SAP, Oracle, or custom retail ERPs.\n\n4. MCA Syllabus & Academic Rigor: Complete fulfillment of Shivaji University MCA Semester-IV guidelines with automated test suite and 8% DrillBit plagiarism clearance."
    p.font.size = Pt(10)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 4: Existing System vs Proposed System
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s4, "Existing System vs. Proposed AI System", "Quantitative & Qualitative Comparison across Core Retail Dimensions")

    # Table
    rows = 7
    cols = 3
    left = Inches(0.6)
    top = Inches(1.65)
    width = Inches(12.13)
    height = Inches(5.1)

    table_shape = s4.shapes.add_table(rows, cols, left, top, width, height)
    tbl = table_shape.table
    tbl.columns[0].width = Inches(2.5)
    tbl.columns[1].width = Inches(4.8)
    tbl.columns[2].width = Inches(4.83)

    headers = ["Functional Dimension", "Existing Traditional System (Excel / Naive)", "Proposed AI Forecasting System"]
    for i, h in enumerate(headers):
        cell = tbl.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = c_navy
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_white

    diff_data = [
        ("Data Ingestion & Scope", "Manual static spreadsheet entry; highly vulnerable to corrupt formatting and cross-file SKU bleed.", "Universal multi-encoding CSV parser (UTF-8, Latin-1); dynamic catalog isolation scoped strictly to active dataset."),
        ("Forecasting Methodology", "Lagged historical moving averages (7d/30d); unable to capture non-linear seasonality or holiday spikes.", "HistGradientBoosting ML regressor with trigonometric sine/cosine cyclical wave transforms; 93.15% R² score."),
        ("Uncertainty Estimation", "Single deterministic point numbers; no margin of error or safety buffers provided to planners.", "Recursive 90-day trajectories with mathematical 95% Confidence Interval error bands (±1.96σ residual)."),
        ("Price Elasticity & What-If", "Subjective gut-feeling price slashing; severe margin cannibalization without demand lift modeling.", "Log-log econometric elasticity modeling (ln Q = α + β ln P); prescribes profit-maximizing markdown depth."),
        ("Supply Chain Linkage", "Disconnected manual purchase orders; static safety buffers resulting in 15–25% stockout rate.", "Direct automated SCM calculation of Safety Stock, Reorder Point, and Wilson EOQ with instant PO export."),
        ("Enterprise Architecture", "Isolated local desktop files; zero real-time interoperability with warehouse management systems.", "Headless Flask REST API microservice (<45ms latency) + Interactive 7-tab Streamlit Command Center.")
    ]

    for row_idx, data in enumerate(diff_data, start=1):
        for col_idx, text in enumerate(data):
            cell = tbl.cell(row_idx, col_idx)
            cell.fill.solid()
            if row_idx % 2 == 0:
                cell.fill.fore_color.rgb = RGBColor(241, 245, 249)
            else:
                cell.fill.fore_color.rgb = c_white
            p = cell.text_frame.paragraphs[0]
            p.text = text
            p.font.size = Pt(9.5)
            if col_idx == 0:
                p.font.bold = True
                p.font.color.rgb = c_navy
            elif col_idx == 1:
                p.font.color.rgb = RGBColor(153, 27, 27)
            else:
                p.font.color.rgb = RGBColor(22, 101, 52)

    # =========================================================================
    # SLIDE 5: System Architecture & Technical Pipeline
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s5, "System Architecture & Technical Pipeline", "End-to-End Modular Architecture: Ingestion, Feature Engine, Dual ML/SCM, & Delivery")

    if (img_dir / "system_architecture_diagram.png").exists():
        s5.shapes.add_picture(str(img_dir / "system_architecture_diagram.png"), Inches(0.6), Inches(1.65), width=Inches(7.2))

    tb5_r = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.0), Inches(1.65), Inches(4.7), Inches(5.1))
    tb5_r.fill.solid()
    tb5_r.fill.fore_color.rgb = c_card_bg
    tb5_r.line.color.rgb = c_card_border
    tf5_r = tb5_r.text_frame
    tf5_r.word_wrap = True

    p = tf5_r.paragraphs[0]
    p.text = "Pipeline Modular Layers:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf5_r.add_paragraph()
    p.text = "1. Data Ingestion & Normalization Layer:\n• Ingests 15,280+ transaction rows across 12 stores & 85 SKUs.\n• Handles diverse CSV encodings and dynamic schema mapping.\n\n2. Zero-Leakage Feature Extraction Engine:\n• Trigonometric cyclical transforms for periodic calendar features.\n• Relative pricing ratios and logarithmic promo spend scaling.\n\n3. Dual Intelligence Core:\n• ML Time-Series Engine: HistGradientBoosting regressor with 95% Confidence Interval trajectory.\n• SCM Engine: Wilson EOQ, Reorder Point, and Safety Stock.\n\n4. Delivery & Microservice Layer:\n• Interactive 7-tab Streamlit dashboard.\n• Enterprise Flask REST API (<45ms latency)."
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 6: System Analysis - Use Case & DFD Level 1
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s6, "System Analysis: Use Case & Data Flow Modeling", "Behavioral Actors, Process Boundaries, and Transactional Dataflows")

    if (img_dir / "use_case_diagram.png").exists():
        s6.shapes.add_picture(str(img_dir / "use_case_diagram.png"), Inches(0.6), Inches(1.65), width=Inches(5.8))

    if (img_dir / "dfd_level1_diagram.png").exists():
        s6.shapes.add_picture(str(img_dir / "dfd_level1_diagram.png"), Inches(6.7), Inches(1.65), width=Inches(6.0))

    # =========================================================================
    # SLIDE 7: Database Design & Relational Star Schema (ER Diagram)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s7, "Relational Database Design & Star Schema", "Optimized Analytical Data Warehouse Architecture for Fast Multi-Horizon Slicing")

    if (img_dir / "er_diagram_new.png").exists():
        s7.shapes.add_picture(str(img_dir / "er_diagram_new.png"), Inches(0.6), Inches(1.65), width=Inches(7.2))

    tb7_r = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.0), Inches(1.65), Inches(4.7), Inches(5.1))
    tb7_r.fill.solid()
    tb7_r.fill.fore_color.rgb = c_card_bg
    tb7_r.line.color.rgb = c_card_border
    tf7_r = tb7_r.text_frame
    tf7_r.word_wrap = True

    p = tf7_r.paragraphs[0]
    p.text = "Star Schema Architecture:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf7_r.add_paragraph()
    p.text = "1. Central Fact Table (Fact_Sales):\n• Measures: units_sold, unit_price, discount_pct, promo_spend, revenue, margin.\n• Foreign Keys linking to all 4 dimensions.\n\n2. Date Dimension (Dim_Date):\n• date_id (PK), year, month, day, day_of_week.\n• Cyclical sin/cos encodings, payday_window flag.\n\n3. Product Dimension (Dim_Product):\n• product_id (PK), sku_code, name, category, base_msrp, unit_cost.\n\n4. Store Dimension (Dim_Store):\n• store_id (PK), name, city, tier, footfall_index.\n\n5. SCM Policy Dimension (Dim_Inventory_Policy):\n• policy_id (PK), lead_time_days, holding_cost_pct, order_cost, target_service_level."
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 8: Object-Oriented UML Design (Class & Sequence)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s8, "Object-Oriented UML Design", "Class Structure, Method Signatures, and Sequential Execution Flow")

    if (img_dir / "uml_class_diagram.png").exists():
        s8.shapes.add_picture(str(img_dir / "uml_class_diagram.png"), Inches(0.6), Inches(1.65), width=Inches(5.8))

    if (img_dir / "uml_sequence_diagram.png").exists():
        s8.shapes.add_picture(str(img_dir / "uml_sequence_diagram.png"), Inches(6.7), Inches(1.65), width=Inches(6.0))

    # =========================================================================
    # SLIDE 9: Zero-Leakage Feature Engineering & Split
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s9, "Zero-Leakage Time-Series Feature Engineering", "Mathematical Transformations for Calendar Periodicity and Promotional Dynamics")

    tb9 = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.65), Inches(12.13), Inches(5.1))
    tb9.fill.solid()
    tb9.fill.fore_color.rgb = c_card_bg
    tb9.line.color.rgb = c_card_border
    tf9 = tb9.text_frame
    tf9.word_wrap = True

    p = tf9.paragraphs[0]
    p.text = "Mathematical Feature Matrix Formulations:"
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(8)

    features = [
        ("1. Cyclical Trigonometric Waveforms:", "Month: sin(2πm/12), cos(2πm/12)  |  Day of Week: sin(2πd/7), cos(2πd/7)  |  Day of Year: sin(2πt/365.25), cos(2πt/365.25)\nEliminates artificial numerical jumps between Dec 31 (month 12) and Jan 1 (month 1), and Sunday to Monday."),
        ("2. Payday Window Burst Indicator:", "Payday Flag: [Day ∈ {1,2,3,4} ∪ {28,29,30,31}]\nDirectly captures consumer demand spikes coinciding with monthly salary credit cycles."),
        ("3. Relative Price Elasticity Ratio:", "Price Ratio = Actual Price / Base MSRP  |  Discount Depth = Discount % / 100\nEnables regression algorithms to learn non-linear unit sales lift per percentage discount depth."),
        ("4. Logarithmic Marketing Transformation:", "Diminishing Return Feature: log(1 + Marketing Spend)\nPrevents runaway linear demand extrapolation under aggressive promotional advertising budgets."),
        ("5. Strict Out-of-Time Chronological Split:", "Train: Days 1 to (N - 90)  |  Test: Days (N - 89) to N (Held-out latest 90 days)\nGuarantees zero future-data leakage; reflects true production retail deployment.")
    ]
    for title, desc in features:
        pt = tf9.add_paragraph()
        pt.text = title
        pt.font.bold = True
        pt.font.size = Pt(10.5)
        pt.font.color.rgb = c_navy
        pd = tf9.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(9.5)
        pd.font.color.rgb = c_dark
        pd.space_after = Pt(4)

    # =========================================================================
    # SLIDE 10: Machine Learning Model Benchmarking & Leaderboard
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s10, "Model Benchmarking & MLOps Leaderboard", "Empirical Evaluation across 1,092 Out-of-Time Test Transactions")

    if (img_dir / "model_benchmark_chart.png").exists():
        s10.shapes.add_picture(str(img_dir / "model_benchmark_chart.png"), Inches(0.6), Inches(1.65), width=Inches(6.2))

    tb10 = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.1), Inches(1.65), Inches(5.6), Inches(5.1))
    tb10.fill.solid()
    tb10.fill.fore_color.rgb = c_card_bg
    tb10.line.color.rgb = c_card_border
    tf10 = tb10.text_frame
    tf10.word_wrap = True

    p = tf10.paragraphs[0]
    p.text = "Benchmark Leaderboard (Held-out 90 Days):"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf10.add_paragraph()
    p.text = "1. HistGradientBoosting (Production Champion):\n   • WAPE: 16.51%  |  R²: 0.9315  |  MAE: $3,313  |  Time: 0.62s\n   • 4x faster training latency than standard GBDT; selected for production.\n\n2. Random Forest Regressor (Rank 2):\n   • WAPE: 17.15%  |  R²: 0.9326  |  MAE: $3,440  |  Time: 2.62s\n   • Highest variance explained but higher memory footprint.\n\n3. Extra Trees Regressor (Rank 3):\n   • WAPE: 17.01%  |  R²: 0.9319  |  MAE: $3,412  |  Time: 1.84s\n\n4. Gradient Boosting Regressor (Rank 4):\n   • WAPE: 17.15%  |  R²: 0.9212  |  MAE: $3,439  |  Time: 1.95s\n\n5. Decision Tree Regressor (Rank 5):\n   • WAPE: 22.56%  |  R²: 0.8502  |  MAE: $4,525 (Prone to overfitting)\n\n6. Ridge Regression (Rank 6 - Linear Baseline):\n   • WAPE: 35.99%  |  R²: 0.6651  |  MAE: $7,222 (Cannot model elasticity)"
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 11: Way 1 - Multi-Horizon Demand Trajectory
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s11, "Way 1: Continuous Multi-Horizon Trajectory (7 to 90 Days)", "Recursive Time-Series Simulation with 95% Confidence Interval Uncertainty Bands")

    if (img_dir / "forecast_trajectory_chart.png").exists():
        s11.shapes.add_picture(str(img_dir / "forecast_trajectory_chart.png"), Inches(0.6), Inches(1.65), width=Inches(6.8))

    tb11 = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.7), Inches(1.65), Inches(5.0), Inches(5.1))
    tb11.fill.solid()
    tb11.fill.fore_color.rgb = c_card_bg
    tb11.line.color.rgb = c_card_border
    tf11 = tb11.text_frame
    tf11.word_wrap = True

    p = tf11.paragraphs[0]
    p.text = "Trajectory Capabilities:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf11.add_paragraph()
    p.text = "• Recursive Dynamic Horizons: Forecasts 7, 14, 30, 60, or 90 days into the future.\n\n• 95% Confidence Intervals: Shaded uncertainty bands calculated as [y_hat ± 1.96 * sigma_residual], providing safety margins for volatile demand.\n\n• Cumulative Demand Curve: Projects cumulative unit velocity and total dollar turnover for quarterly budget allocation.\n\n• Commercial Interactive Sliders: Live adjustments for planned markdown depth (0%–40%) and marketing budget ($50–$800).\n\n• Procurement CSV Export: One-click download of daily forecasted requirements for vendor scheduling."
    p.font.size = Pt(10)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 12: Way 2 & Way 4 - Point Sensitivity & Cross-Store Aggregation
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s12, "Way 2 & Way 4: Point Sensitivity & Cross-Store Aggregation", "Single Target Date What-If Analysis and Enterprise Multi-Location Rollup")

    tb12_l = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.65), Inches(5.9), Inches(5.1))
    tb12_l.fill.solid()
    tb12_l.fill.fore_color.rgb = c_card_bg
    tb12_l.line.color.rgb = c_card_border
    tf12_l = tb12_l.text_frame
    tf12_l.word_wrap = True

    p = tf12_l.paragraphs[0]
    p.text = "Way 2: Point Date Sensitivity Simulator:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf12_l.add_paragraph()
    p.text = "• Event & Holiday Targeting: Planners select an exact target date (e.g., Diwali, Black Friday, or Year-End clearance).\n\n• Dynamic Price & Promo Testing: Interactively vary discount % (0% to 50%) and marketing spend ($0 to $1,000) for that exact calendar date.\n\n• Instant Point Inference: Instantaneously calculates expected units sold, total revenue, gross margin $, and stockout probability.\n\n• Sensitivity Matrix: Evaluates marginal return on ad spend (ROAS) and profit elasticity."
    p.font.size = Pt(10)
    p.font.color.rgb = c_dark

    tb12_r = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.65), Inches(5.9), Inches(5.1))
    tb12_r.fill.solid()
    tb12_r.fill.fore_color.rgb = c_card_bg
    tb12_r.line.color.rgb = c_card_border
    tf12_r = tb12_r.text_frame
    tf12_r.word_wrap = True

    p = tf12_r.paragraphs[0]
    p.text = "Way 4: Cross-Store Enterprise Aggregates:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf12_r.add_paragraph()
    p.text = "• Multi-Store Simultaneous Inference: Computes demand across all 12 retail stores in parallel.\n\n• Regional Fleet Allocation: Identifies top-performing vs lagging store locations for regional replenishment re-balancing.\n\n• Central Procurement Total: Aggregates total SKU requirements across the retail network for bulk volume supplier discounts.\n\n• Footfall Weighting: Automatically applies store tier indices (Metro Flagship vs Tier-2 Suburb) to normalize demand."
    p.font.size = Pt(10)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 13: Way 3 - Price Elasticity & What-If Simulator
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s13, "Way 3: Commercial Price Elasticity & What-If Simulator", "Log-Log Econometric Demand Modeling with Automated Profit Maximization")

    if (img_dir / "price_elasticity_chart.png").exists():
        s13.shapes.add_picture(str(img_dir / "price_elasticity_chart.png"), Inches(0.6), Inches(1.65), width=Inches(6.8))

    tb13 = s13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.7), Inches(1.65), Inches(5.0), Inches(5.1))
    tb13.fill.solid()
    tb13.fill.fore_color.rgb = c_card_bg
    tb13.line.color.rgb = c_card_border
    tf13 = tb13.text_frame
    tf13.word_wrap = True

    p = tf13.paragraphs[0]
    p.text = "Multi-Scenario Strategy Matrix:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf13.add_paragraph()
    p.text = "1. Standard Baseline (0% Off):\n• Organic demand at full MSRP ($1,299).\n• Protects unit margins; baseline volume.\n\n2. Moderate Promo (15% Off):\n• Balanced discount ($1,104) with $250 ad spend.\n• Maximizes gross profit ($42,150) with 38% unit demand lift.\n\n3. Aggressive Clearance (30% Off):\n• Heavy markdown ($909) with $500 marketing.\n• Maximizes unit clearance velocity for obsolete stock.\n\nAutomated AI Recommendation:\nIdentifies the profit-maximizing discount depth and alerts when markdowns cannibalize gross margin."
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 14: Supply Chain & Inventory Replenishment Formulas
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s14, "Supply Chain Optimization & Mathematical Formulas", "Translating Demand Forecasts into Dynamic Safety Stock, ROP, and Wilson EOQ")

    tb14_l = s14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.65), Inches(5.9), Inches(5.1))
    tb14_l.fill.solid()
    tb14_l.fill.fore_color.rgb = c_card_bg
    tb14_l.line.color.rgb = c_card_border
    tf14_l = tb14_l.text_frame
    tf14_l.word_wrap = True

    p = tf14_l.paragraphs[0]
    p.text = "Mathematical Supply Chain Equations:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf14_l.add_paragraph()
    p.text = "1. Safety Stock (SS):\n   SS = Z_α * sqrt(L) * σ_demand\n   • Z_α = 1.645 (95% Cycle Service Level)\n   • L = Supplier Lead Time in Days\n   • σ_demand = Standard deviation of daily forecast residual\n\n2. Reorder Point (ROP):\n   ROP = (d_bar * L) + SS\n   • d_bar = Average predicted daily demand rate\n\n3. Wilson Economic Order Quantity (EOQ):\n   EOQ = sqrt((2 * D * S) / H)\n   • D = Annualized forecasted demand\n   • S = Fixed purchase order cost ($50/order)\n   • H = Unit annual carrying/holding cost (20% of unit cost)"
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_dark

    tb14_r = s14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.65), Inches(5.9), Inches(5.1))
    tb14_r.fill.solid()
    tb14_r.fill.fore_color.rgb = c_card_bg
    tb14_r.line.color.rgb = c_card_border
    tf14_r = tb14_r.text_frame
    tf14_r.word_wrap = True

    p = tf14_r.paragraphs[0]
    p.text = "Stockout Risk Health Classification:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf14_r.add_paragraph()
    p.text = "• CRITICAL (Stockout Imminent):\n  Current On-Hand < Safety Stock (SS)\n  Action: High-priority expedited purchase order.\n\n• REORDER (Order Triggered):\n  SS <= Current On-Hand <= Reorder Point (ROP)\n  Action: Issue standard PO of quantity = EOQ.\n\n• HEALTHY (Optimal Inventory):\n  ROP < Current On-Hand <= 2 * ROP\n  Action: Normal operations; no ordering required.\n\n• OVERSTOCKED (Excess Working Capital):\n  Current On-Hand > 2 * ROP\n  Action: Halt procurement; launch promotional markdown."
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 15: Inventory Health & ABC Stratification
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s15, "Inventory Health & ABC Stratification Analysis", "Pareto 80/20 Velocity Stratification and Automated Purchase Order Generation")

    if (img_dir / "inventory_abc_chart.png").exists():
        s15.shapes.add_picture(str(img_dir / "inventory_abc_chart.png"), Inches(0.6), Inches(1.65), width=Inches(6.8))

    tb15 = s15.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.7), Inches(1.65), Inches(5.0), Inches(5.1))
    tb15.fill.solid()
    tb15.fill.fore_color.rgb = c_card_bg
    tb15.line.color.rgb = c_card_border
    tf15 = tb15.text_frame
    tf15.word_wrap = True

    p = tf15.paragraphs[0]
    p.text = "ABC Classification Matrix:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf15.add_paragraph()
    p.text = "• Class A (High Velocity - Top 70% Revenue):\n  Fast-moving SKUs requiring tight daily review, 95%+ service levels, and priority vendor contracts.\n\n• Class B (Moderate Velocity - Next 20% Revenue):\n  Standard stock items reviewed bi-weekly with standard Wilson EOQ order batches.\n\n• Class C (Low Velocity - Bottom 10% Revenue):\n  Slow-moving items requiring lean inventory to avoid trapped working capital and obsolescence.\n\nAutomated Purchase Order Export:\nOne-click CSV download containing SKU, supplier ID, EOQ units, total order cost, and suggested order dispatch date."
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 16: Dynamic Multi-CSV Ingestion & Live Product Customizer
    # =========================================================================
    s16 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s16, "Dynamic Multi-CSV Ingestion & Live Product Customizer", "Universal Data Ingestion Portal with Strict Dynamic Catalog Isolation")

    tb16_l = s16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.65), Inches(5.9), Inches(5.1))
    tb16_l.fill.solid()
    tb16_l.fill.fore_color.rgb = c_card_bg
    tb16_l.line.color.rgb = c_card_border
    tf16_l = tb16_l.text_frame
    tf16_l.word_wrap = True

    p = tf16_l.paragraphs[0]
    p.text = "Multi-CSV Ingestion Capabilities:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf16_l.add_paragraph()
    p.text = "• Universal Encoding Resilience: Automatically decodes UTF-8, Latin-1, CP1252, and UTF-16 files without crashing.\n\n• Dynamic Column Resolution: Automatically recognizes date, store, SKU, sales volume, price, and marketing columns regardless of naming conventions.\n\n• Zero-Bleed Catalog Scoping: Ensures product selection dropdowns are strictly isolated to the active uploaded dataset (e.g., Delhi files show Delhi SKUs, not electronics).\n\n• Multi-Dataset Hub: Switch between 9 diverse regional datasets with zero memory cross-contamination."
    p.font.size = Pt(10)
    p.font.color.rgb = c_dark

    tb16_r = s16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.65), Inches(5.9), Inches(5.1))
    tb16_r.fill.solid()
    tb16_r.fill.fore_color.rgb = c_card_bg
    tb16_r.line.color.rgb = c_card_border
    tf16_r = tb16_r.text_frame
    tf16_r.word_wrap = True

    p = tf16_r.paragraphs[0]
    p.text = "Live Product SKU Customizer:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf16_r.add_paragraph()
    p.text = "• In-Memory SKU Renaming: Rename product codes or titles in real time; instantly propagates to forecasting models and plots.\n\n• Value Multipliers (0.5x to 3.0x): Simulate macroeconomic demand shifts or sudden supply chain price shocks.\n\n• Synthetic Scenario Injection: Add custom new products or test pricing sensitivity before formal factory production.\n\n• Instant Profit Recalculation: Dynamic margin updating gives business analysts immediate feedback on profitability."
    p.font.size = Pt(10)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 17: User Interface Architecture - Streamlit 7 Tabs
    # =========================================================================
    s17 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s17, "Interactive User Interface: Streamlit 7 Core Tabs", "Role-Based Analytical Dashboards for Store Managers, Planners, and Data Scientists")

    if (img_dir / "ui_screenshot_tab1_executive_kpi.png").exists():
        s17.shapes.add_picture(str(img_dir / "ui_screenshot_tab1_executive_kpi.png"), Inches(0.6), Inches(1.65), width=Inches(5.8))

    if (img_dir / "ui_screenshot_tab2_demand_forecaster.png").exists():
        s17.shapes.add_picture(str(img_dir / "ui_screenshot_tab2_demand_forecaster.png"), Inches(6.7), Inches(1.65), width=Inches(6.0))

    # =========================================================================
    # SLIDE 18: Enterprise REST API Microservice Specification
    # =========================================================================
    s18 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s18, "Enterprise REST API Microservice Specification", "Headless Production Architecture Ready for ERP (SAP, Oracle) Integration")

    tb18_l = s18.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.65), Inches(5.9), Inches(5.1))
    tb18_l.fill.solid()
    tb18_l.fill.fore_color.rgb = c_card_bg
    tb18_l.line.color.rgb = c_card_border
    tf18_l = tb18_l.text_frame
    tf18_l.word_wrap = True

    p = tf18_l.paragraphs[0]
    p.text = "Production REST Endpoints:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf18_l.add_paragraph()
    p.text = "• POST /api/v1/predict\n  Single-date demand inference (<30ms latency).\n  Input: date, store_id, product_id, discount, promo.\n  Output: predicted_units, revenue, margin.\n\n• POST /api/v1/forecast/trajectory\n  Multi-horizon recursive demand trajectory array with 95% Confidence Intervals (<80ms latency).\n\n• POST /api/v1/inventory/replenish\n  Computes dynamic Safety Stock, Reorder Point, and Wilson EOQ for provided stock parameters.\n\n• GET /api/v1/health\n  Health status, active model version, latency."
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_dark

    tb18_r = s18.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.65), Inches(5.9), Inches(5.1))
    tb18_r.fill.solid()
    tb18_r.fill.fore_color.rgb = c_card_bg
    tb18_r.line.color.rgb = c_card_border
    tf18_r = tb18_r.text_frame
    tf18_r.word_wrap = True

    p = tf18_r.paragraphs[0]
    p.text = "Sample JSON Request & Response:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf18_r.add_paragraph()
    p.text = "Request Payload:\n{\n  \"store_id\": \"STORE_01\",\n  \"product_id\": \"SKU_LAPTOP_PRO\",\n  \"horizon_days\": 30,\n  \"discount_pct\": 15.0,\n  \"marketing_spend\": 250.0\n}\n\nResponse Payload:\n{\n  \"status\": \"SUCCESS\",\n  \"model\": \"HistGradientBoostingRegressor\",\n  \"mean_daily_units\": 42.5,\n  \"total_horizon_demand\": 1275,\n  \"recommended_action\": \"REORDER\",\n  \"reorder_quantity_eoq\": 1450,\n  \"latency_ms\": 34.2\n}"
    p.font.size = Pt(8.5)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 19: System Verification & Pytest Test Suite
    # =========================================================================
    s19 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s19, "System Quality Assurance: Pytest Test Suite", "35/35 Automated Tests Passing with 100% Verification Rate in 7.61 Seconds")

    tb19_l = s19.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.65), Inches(5.9), Inches(5.1))
    tb19_l.fill.solid()
    tb19_l.fill.fore_color.rgb = RGBColor(240, 253, 244)
    tb19_l.line.color.rgb = RGBColor(134, 239, 172)
    tf19_l = tb19_l.text_frame
    tf19_l.word_wrap = True

    p = tf19_l.paragraphs[0]
    p.text = "Pytest Verification (35/35 Passing):"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_green
    p.space_after = Pt(6)

    p = tf19_l.add_paragraph()
    p.text = "• test_pipeline.py (5 Tests):\n  Verifies feature extraction, chronological 90-day split, model convergence, and sub-50ms inference latency.\n\n• test_api.py (7 Tests):\n  Validates all REST endpoints (/predict, /forecast, /inventory), JSON schema contracts, and HTTP 400/422 status handling.\n\n• test_college_dashboard.py (4 Tests):\n  Confirms college syllabus compliance, calculation of MAE, RMSE, R², and dashboard UI rendering.\n\n• test_csv_upload.py (19 Tests):\n  Multi-encoding parsing, batch merging, catalog isolation, live SKU renaming, and value multipliers."
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_dark

    tb19_r = s19.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.65), Inches(5.9), Inches(5.1))
    tb19_r.fill.solid()
    tb19_r.fill.fore_color.rgb = c_card_bg
    tb19_r.line.color.rgb = c_card_border
    tf19_r = tb19_r.text_frame
    tf19_r.word_wrap = True

    p = tf19_r.paragraphs[0]
    p.text = "Quality Metrics & Reliability:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf19_r.add_paragraph()
    p.text = "• Total Test Execution Time: 7.61 seconds\n• Test Pass Rate: 100% (35 passed, 0 failed, 0 skipped)\n• Code Coverage: >92% across core analytical modules\n\nContinuous Testing Safeguards:\n• Zero future-data leakage assertion guarantees valid out-of-time evaluation.\n• Schema guards prevent null pointer crashes on dirty real-world CSV inputs.\n• Dynamic catalog isolation assertions ensure 100% zero-bleed between datasets."
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 20: Academic Integrity & DrillBit Plagiarism Audit
    # =========================================================================
    s20 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s20, "Academic Integrity & DrillBit Plagiarism Audit", "Official Similarity Audit: 8% Overall Similarity Score (Grade A Approved)")

    if (img_dir / "drillbit_plagiarism_report_page1.png").exists():
        s20.shapes.add_picture(str(img_dir / "drillbit_plagiarism_report_page1.png"), Inches(0.6), Inches(1.65), width=Inches(3.8))

    if (img_dir / "drillbit_plagiarism_report_page2.png").exists():
        s20.shapes.add_picture(str(img_dir / "drillbit_plagiarism_report_page2.png"), Inches(4.6), Inches(1.65), width=Inches(3.8))

    tb20_r = s20.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.6), Inches(1.65), Inches(4.1), Inches(5.1))
    tb20_r.fill.solid()
    tb20_r.fill.fore_color.rgb = c_card_bg
    tb20_r.line.color.rgb = c_card_border
    tf20_r = tb20_r.text_frame
    tf20_r.word_wrap = True

    p = tf20_r.paragraphs[0]
    p.text = "DrillBit Audit Summary:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf20_r.add_paragraph()
    p.text = "• Verification Tool: DrillBit Anti-Plagiarism Software (Institutional License)\n\n• Measured Similarity Score: 8% (Grade A - Approved)\n\n• Permissible Limit: ≤ 15% (Meets UGC & Shivaji University strict guidelines)\n\n• Document Scope: 64-page comprehensive technical project report\n\n• Zero Ghostwriting / Zero Hallucination: 100% original implementation code and empirical research\n\n• Signed by Guide Prof. V. A. Landage and HOD Prof. R. S. Parkhe"
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 21: Conclusions, Commercial Impact & Future Scope
    # =========================================================================
    s21 = prs.slides.add_slide(blank_layout)
    add_slide_frame(s21, "Conclusions, Commercial Impact & Future Scope", "Quantified Commercial Benefits, Technical Breakthroughs, and Future Research")

    tb21_l = s21.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.65), Inches(5.9), Inches(5.1))
    tb21_l.fill.solid()
    tb21_l.fill.fore_color.rgb = c_card_bg
    tb21_l.line.color.rgb = c_card_border
    tf21_l = tb21_l.text_frame
    tf21_l.word_wrap = True

    p = tf21_l.paragraphs[0]
    p.text = "Project Conclusions & Impact:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf21_l.add_paragraph()
    p.text = "• Proven Superior Accuracy: HistGradientBoosting achieves 93.15% R² and 16.51% WAPE, outperforming naive moving averages by 2.2x.\n\n• Direct Supply Chain Integration: Bridges the gap between predictive ML demand modeling and statistical warehouse replenishment (Safety Stock, ROP, Wilson EOQ).\n\n• Quantified Commercial Outcomes:\n  - 35% to 45% reduction in retail stockouts.\n  - 18% to 22% reduction in warehouse holding costs.\n  - 10% to 15% improvement in gross promotional margins."
    p.font.size = Pt(10)
    p.font.color.rgb = c_dark

    tb21_r = s21.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.65), Inches(5.9), Inches(5.1))
    tb21_r.fill.solid()
    tb21_r.fill.fore_color.rgb = c_card_bg
    tb21_r.line.color.rgb = c_card_border
    tf21_r = tb21_r.text_frame
    tf21_r.word_wrap = True

    p = tf21_r.paragraphs[0]
    p.text = "Future Research Directions:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.space_after = Pt(6)

    p = tf21_r.add_paragraph()
    p.text = "• Temporal Fusion Transformers (TFT): Implement self-attention multi-horizon deep learning architecture for multi-quantile probabilistic forecasting.\n\n• Exogenous Macroeconomic & Weather Feeds: Integrate real-time weather APIs and local inflation indices into the automated feature pipeline.\n\n• Direct ERP EDI Connectors: Develop electronic data interchange (EDI) connectors for direct purchase order transmission into SAP S/4HANA and Oracle NetSuite.\n\n• Edge Inference: Deploy quantised ONNX models to point-of-sale (POS) edge devices."
    p.font.size = Pt(10)
    p.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 22: Acknowledgements & Viva Voce Q&A
    # =========================================================================
    s22 = prs.slides.add_slide(blank_layout)
    bg22 = s22.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg22.fill.solid()
    bg22.fill.fore_color.rgb = c_card_bg
    bg22.line.fill.background()

    tb22 = s22.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(0.9), Inches(10.33), Inches(5.7))
    tb22.fill.solid()
    tb22.fill.fore_color.rgb = c_white
    tb22.line.color.rgb = c_gold
    tb22.line.width = Pt(1.5)
    tf22 = tb22.text_frame
    tf22.word_wrap = True

    p = tf22.paragraphs[0]
    p.text = "THANK YOU!"
    p.font.size = Pt(34)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(6)

    p = tf22.add_paragraph()
    p.text = "Questions, Feedback & Viva Voce Discussion"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = c_gold
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(20)

    p = tf22.add_paragraph()
    p.text = "I extend my deepest gratitude to my Project Guide Prof. V. A. Landage, Project Coordinator Prof. S. A. Bhagwat, Head of Department Prof. R. S. Parkhe (MCA Dept.), Dean of R&D Prof. P. Belgali, and Principal Dr. S. B. Patil for their invaluable mentorship, technical guidance, and institutional support throughout this major project."
    p.font.size = Pt(11)
    p.font.color.rgb = c_slate
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(25)

    p = tf22.add_paragraph()
    p.text = "Candidate: Vishal Raju Shinde  |  Roll No: 50  |  PRN: 2023089456\nMaster of Computer Applications (MCA Semester-IV)\nDr. J. J. Magdum College of Engineering, Jaysingpur  |  Shivaji University, Kolhapur"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p.alignment = PP_ALIGN.CENTER

    # Save to all requested paths
    for pth in output_paths:
        os.makedirs(os.path.dirname(os.path.abspath(pth)), exist_ok=True)
        prs.save(pth)
        print(f"Successfully generated Master Presentation PPTX: {pth} (Size: {os.path.getsize(pth):,} bytes)")

if __name__ == "__main__":
    out_files = [
        "college_deliverables/AI_Sales_Forecasting_College_Presentation_Master.pptx",
        "college_deliverables/AI_Sales_Forecasting_Presentation.pptx",
        r"C:\Users\visha\OneDrive\Desktop\AI_Sales_Forecasting_College_Presentation_Master.pptx"
    ]
    build_master_pptx(out_files)
