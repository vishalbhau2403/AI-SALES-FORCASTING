"""
Build Professional Landscape Presentation PDF for College Viva / Final Submission
College: Dr. J. J. Magdum College of Engineering, Jaysingpur (MCA Department)
Student: Vishal Raju Shinde (Roll No. 50)
Guide: Prof. V. A. Landage | Project Coordinator: Prof. S. A. Bhagwat
"""

import os
from pathlib import Path
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, total_pages):
        page_num = self._pageNumber
        width, height = landscape(letter)

        # Skip headers/footers on title slide (page 1)
        if page_num == 1:
            # Decorative left accent bar on title slide
            self.setFillColor(colors.HexColor("#1E3A8A"))
            self.rect(0, 0, 18, height, fill=1, stroke=0)
            self.setFillColor(colors.HexColor("#D97706"))
            self.rect(18, 0, 6, height, fill=1, stroke=0)
            return

        # Top Header Bar
        self.setFillColor(colors.HexColor("#1E3A8A"))
        self.rect(0, height - 28, width, 28, fill=1, stroke=0)
        self.setFillColor(colors.HexColor("#D97706"))
        self.rect(0, height - 31, width, 3, fill=1, stroke=0)

        # Header Text
        self.setFillColor(colors.white)
        self.setFont("Helvetica-Bold", 9)
        self.drawString(36, height - 19, "Dr. J. J. Magdum College of Engineering, Jaysingpur  |  Department of MCA")
        self.setFont("Helvetica", 8.5)
        self.drawRightString(width - 36, height - 19, "Major Project Presentation  |  Academic Year 2026–27")

        # Bottom Footer Bar
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.75)
        self.line(36, 26, width - 36, 26)

        # Footer Text
        self.setFillColor(colors.HexColor("#475569"))
        self.setFont("Helvetica", 8)
        self.drawString(36, 14, "AI Sales Forecasting Using Machine Learning  |  Vishal Raju Shinde (Roll No. 50)")
        self.drawRightString(width - 36, 14, f"Slide {page_num} of {total_pages}")


def generate_presentation_pdf(output_path: str):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        output_path,
        pagesize=landscape(letter),
        leftMargin=36,
        rightMargin=36,
        topMargin=42,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()

    # Custom typography styles
    title_style = ParagraphStyle(
        'MainTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=colors.HexColor("#1E3A8A"),
        alignment=0
    )
    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor("#475569")
    )
    slide_heading = ParagraphStyle(
        'SlideHeading',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor("#1E3A8A"),
        spaceAfter=4
    )
    slide_subheading = ParagraphStyle(
        'SlideSubheading',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=10,
        leading=13,
        textColor=colors.HexColor("#64748B"),
        spaceAfter=10
    )
    body_style = ParagraphStyle(
        'SlideBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor("#1E293B")
    )
    bullet_style = ParagraphStyle(
        'SlideBullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor("#1E293B"),
        leftIndent=12,
        firstLineIndent=-8,
        spaceAfter=4
    )
    card_title_style = ParagraphStyle(
        'CardTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor("#1E3A8A")
    )
    card_body_style = ParagraphStyle(
        'CardBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor("#334155")
    )

    story = []
    img_dir = Path("college_deliverables/images")

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    story.append(Spacer(1, 10))
    inst_header = Paragraph(
        "<b>DR. J. J. MAGDUM TRUST’S (NO. E/902)</b><br/>"
        "<b><font size='13' color='#1E3A8A'>DR. J. J. MAGDUM COLLEGE OF ENGINEERING, JAYSINGPUR</font></b><br/>"
        "<font size='9' color='#64748B'>Autonomous Institute  |  NAAC ‘A’ & NBA Accredited  |  Approved by AICTE  |  Affiliated to Shivaji University, Kolhapur</font><br/>"
        "<b><font size='10' color='#D97706'>DEPARTMENT OF MASTER OF COMPUTER APPLICATION (MCA)  |  ACADEMIC YEAR 2026–27</font></b>",
        ParagraphStyle('InstHeader', parent=styles['Normal'], alignment=1, leading=14)
    )
    story.append(inst_header)
    story.append(Spacer(1, 20))
    story.append(HRFlowable(width="95%", thickness=2, color=colors.HexColor("#1E3A8A"), spaceAfter=20))

    story.append(Paragraph("AI SALES FORECASTING USING MACHINE LEARNING", title_style))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "<b>Enterprise Multi-Store Demand Forecasting, Dynamic Inventory Optimization (ROP / EOQ) & MLOps Backtesting</b>",
        subtitle_style
    ))
    story.append(Spacer(1, 25))

    meta_table_data = [
        [
            Paragraph("<b>Presented By:</b><br/><b><font color='#1E3A8A' size='11'>Vishal Raju Shinde</font></b><br/>Roll No: <b>50</b><br/>Course: Master of Computer Application (MCA)", body_style),
            Paragraph("<b>Under the Guidance of:</b><br/><b><font color='#1E3A8A' size='11'>Prof. V. A. Landage</font></b><br/>Assistant Professor, Dept. of MCA", body_style),
            Paragraph("<b>Department Committee:</b><br/>Project Coordinator: <b>Prof. S. A. Bhagwat</b><br/>Dean of R&D: <b>Prof. P. Belgali</b><br/>HOD, Dept. of MCA: <b>Prof. P. V. Kothawale</b>", body_style)
        ]
    ]
    meta_table = Table(meta_table_data, colWidths=[240, 240, 240])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 10),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(meta_table)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 2: EXECUTIVE SUMMARY & MOTIVATION
    # =========================================================================
    story.append(Paragraph("Executive Summary & Project Motivation", slide_heading))
    story.append(Paragraph("Solving Modern Retail's $1.1 Trillion Dilemma: Stockouts vs. Overstocking", slide_subheading))

    c1 = Paragraph(
        "<b>The Core Commercial Challenges:</b><br/><br/>"
        "• <b>$1.1 Trillion Global Lost Revenue:</b> Retailers lose massive revenue annually due to unforeseen stockouts on fast-moving SKUs.<br/>"
        "• <b>Excess Holding Costs:</b> Blind replenishment locks up over 20% of corporate working capital in slow-moving warehouse inventory.<br/>"
        "• <b>Promotional Uncertainty:</b> Marketing and category managers guess discount elasticity, frequently slashing margins unnecessarily.<br/>"
        "• <b>Legacy Tool Inadequacy:</b> Static spreadsheets and naive 30-day moving averages fail to capture nonlinear seasonal surges, lead-time variance, and multi-store footfall dynamics.",
        body_style
    )
    c2 = Paragraph(
        "<b>The Engineered AI Solution:</b><br/><br/>"
        "• <b>High-Precision Machine Learning:</b> Benchmarks 6 ML regressors with strict chronological out-of-time backtesting, achieving <b>93.15% R²</b> and <b>16.51% WAPE</b>.<br/>"
        "• <b>5 Operational Prediction Ways:</b> Multi-horizon trajectories with 95% Confidence Intervals, single-date sensitivity, commercial elasticity, cross-store forecasts, and dynamic replenishment.<br/>"
        "• <b>Supply Chain Decision Engine:</b> Calculates dynamic Safety Stock, Reorder Points (ROP), and Wilson EOQ with automated Purchase Order generation.<br/>"
        "• <b>Multi-CSV Ingestion Portal:</b> Ingests, inspects, normalizes, and renames SKUs across 9 diverse regional datasets with zero catalog bleed.",
        body_style
    )

    t2 = Table([[c1, c2]], colWidths=[355, 355])
    t2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,0), colors.HexColor("#FEF2F2")),
        ('BACKGROUND', (1,0), (1,0), colors.HexColor("#F0FDF4")),
        ('BOX', (0,0), (0,0), 1, colors.HexColor("#FCA5A5")),
        ('BOX', (1,0), (1,0), 1, colors.HexColor("#86EFAC")),
        ('PADDING', (0,0), (-1,-1), 12),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t2)
    story.append(Spacer(1, 15))

    kpi_banner = [
        [
            Paragraph("<b>Production Accuracy</b><br/><font size='14' color='#1E3A8A'><b>93.15% R²</b></font><br/>16.51% WAPE Error", card_body_style),
            Paragraph("<b>Multi-Store Scope</b><br/><font size='14' color='#1E3A8A'><b>12 Retail Outlets</b></font><br/>4 Store Formats (Flagship to Mall)", card_body_style),
            Paragraph("<b>Diverse Catalog</b><br/><font size='14' color='#1E3A8A'><b>20 Core SKUs</b></font><br/>5 Commercial Categories", card_body_style),
            Paragraph("<b>Unit Test Integrity</b><br/><font size='14' color='#16A34A'><b>35 / 35 Passing</b></font><br/>100% Pytest Verification", card_body_style),
        ]
    ]
    t_kpi = Table(kpi_banner, colWidths=[175, 175, 175, 185])
    t_kpi.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#EFF6FF")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#BFDBFE")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#DBEAFE")),
        ('PADDING', (0,0), (-1,-1), 8),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ]))
    story.append(t_kpi)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 3: PROBLEM DEFINITION & INDUSTRY CHALLENGES
    # =========================================================================
    story.append(Paragraph("Problem Definition & Technical Challenges", slide_heading))
    story.append(Paragraph("Bridging the Gap Between Statistical Research and Production Retail Decision-Making", slide_subheading))

    prob_def = Paragraph(
        "<b>Formal Problem Statement:</b><br/>"
        "<i>\"To design, engineer, and deploy an automated, machine-learning-driven sales demand intelligence and supply chain optimization platform that ingests heterogeneous historical retail transactions, eliminates future-data leakage through strict chronological feature engineering, benchmarks regression algorithms, and provides interactive multi-horizon demand forecasting and dynamic warehouse replenishment parameters (Safety Stock, ROP, EOQ).\"</i>",
        body_style
    )
    story.append(prob_def)
    story.append(Spacer(1, 14))

    chal_data = [
        [
            Paragraph("<b>Challenge 1: Future Data Leakage</b>", card_title_style),
            Paragraph("<b>Challenge 2: Multi-Store Variance</b>", card_title_style),
            Paragraph("<b>Challenge 3: Lead-Time Volatility</b>", card_title_style)
        ],
        [
            Paragraph("Standard random train/test splits inadvertently leak future sales patterns into training sets, producing inflated 99% test accuracies that collapse in real-world retail production.", card_body_style),
            Paragraph("Demand is not uniform. Flagship outlets experience 1.45x footfall surges compared to Mall or Express stores. Models must account for geographic and format tiers simultaneously.", card_body_style),
            Paragraph("Traditional replenishment assumes fixed vendor lead times. In real supply chains, shipping delays cause unexpected stockouts even when baseline demand estimates were accurate.", card_body_style)
        ],
        [
            Paragraph("<b>Challenge 4: Calendar Discontinuity</b>", card_title_style),
            Paragraph("<b>Challenge 5: Non-Linear Elasticity</b>", card_title_style),
            Paragraph("<b>Challenge 6: Multi-CSV Heterogeneity</b>", card_title_style)
        ],
        [
            Paragraph("Standard numeric month (1 to 12) or day-of-week (0 to 6) introduces false mathematical jumps between Dec 31 and Jan 1, requiring smooth cyclical trigonometric encoding.", card_body_style),
            Paragraph("Price discounts do not scale linearly. A 30% flash sale might generate a 3x unit lift, but net profit drops if unit margins fail to offset steep promotional markdowns.", card_body_style),
            Paragraph("Retail chains receive different CSV schemas from regional branches (Delhi, Mumbai, Bengaluru). Ingestion engines must dynamically normalize column aliases without crashing.", card_body_style)
        ]
    ]
    t_chal = Table(chal_data, colWidths=[235, 235, 240])
    t_chal.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 7),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_chal)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 4: PROJECT OBJECTIVES & SCOPE
    # =========================================================================
    story.append(Paragraph("Project Objectives & Academic Scope", slide_heading))
    story.append(Paragraph("Key Deliverables Formulated for MCA Major Project Academic Rigor", slide_subheading))

    obj_items = [
        [
            Paragraph("<b>1. Automated Ingestion & Schema Normalization:</b><br/>Build robust parsers handling encodings (UTF-8, Latin-1, CP1252), delimiters (comma, semicolon), and column aliases (Revenue/Sales, Quantity/Units).", body_style),
            Paragraph("<b>2. Zero-Leakage Feature Matrix:</b><br/>Engineer cyclical trigonometric transformations (sin/cos for Month, DayOfWeek, DayOfYear), log marketing spend, and relative price elasticity ratios.", body_style)
        ],
        [
            Paragraph("<b>3. Rigorous MLOps Chronological Benchmarking:</b><br/>Implement strict 90-day out-of-time test splits and evaluate 6 algorithms across supply-chain-standard metrics: WAPE, MAE, RMSE, R², and Bias %.", body_style),
            Paragraph("<b>4. 5 Distinct Operational Prediction Ways:</b><br/>Provide business users with continuous time-series trajectories (95% CI), single-date point predictions, commercial elasticity simulations, and cross-store forecasts.", body_style)
        ],
        [
            Paragraph("<b>5. Dynamic Supply Chain & Inventory Optimization:</b><br/>Implement statistical Safety Stock considering demand and lead-time variance, dynamic Reorder Points (ROP), Wilson EOQ, and Pareto ABC classification.", body_style),
            Paragraph("<b>6. Enterprise Deployment (Streamlit & REST API):</b><br/>Deploy a 7-tab interactive analytical dashboard and a Flask REST API microservice enabling external ERP (SAP, Oracle) connectivity.", body_style)
        ]
    ]
    t_obj = Table(obj_items, colWidths=[355, 355])
    t_obj.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 10),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_obj)
    story.append(Spacer(1, 12))

    scope_banner = Paragraph(
        "<b>Project Scope & Boundaries:</b> Handles multi-store retail sales streams across diverse categories (Electronics, Appliances, Fashion, Gourmet, Furniture). Does not handle high-frequency algorithmic stock-market trading. Designed specifically for commercial retail planning, store merchandising, and warehouse procurement.",
        ParagraphStyle('ScopeBanner', parent=styles['Normal'], fontSize=8.5, textColor=colors.HexColor("#475569"), backColor=colors.HexColor("#F1F5F9"), borderColor=colors.HexColor("#CBD5E1"), borderWidth=1, borderPadding=8)
    )
    story.append(scope_banner)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 5: EXISTING SYSTEM VS. PROPOSED SYSTEM
    # =========================================================================
    story.append(Paragraph("Literature Review & System Comparison", slide_heading))
    story.append(Paragraph("Architectural Shift from Legacy Statistical Tools to Modern MLOps Forecasting", slide_subheading))

    comp_data = [
        [
            Paragraph("<b>Evaluation Dimension</b>", card_title_style),
            Paragraph("<b>Traditional / Existing Approach</b><br/>(Excel, Moving Averages, Basic ARIMA)", card_title_style),
            Paragraph("<b>Proposed AI Sales Forecasting Platform</b><br/>(Ensemble ML + Dynamic SCM Engine)", card_title_style)
        ],
        [
            Paragraph("<b>Feature Dimensionality</b>", body_style),
            Paragraph("Univariate only (past sales). Blind to marketing spend, price markdowns, and store format footfalls.", body_style),
            Paragraph("<b>High-Dimensional Multivariate:</b> 17+ engineered features including promotional discounts, footfall multipliers, and cyclical calendar waves.", body_style)
        ],
        [
            Paragraph("<b>Validation Strategy</b>", body_style),
            Paragraph("Random row splits or in-sample training, producing massive data leakage and false real-world accuracy.", body_style),
            Paragraph("<b>Strict Chronological Split:</b> Held-out 90-day future horizon ensures zero temporal leakage.", body_style)
        ],
        [
            Paragraph("<b>Supply Chain Linkage</b>", body_style),
            Paragraph("Disconnected. Output is just a raw sales number. Procurement managers must manually guess reorder quantities.", body_style),
            Paragraph("<b>Automated Dynamic Replenishment:</b> Directly converts forecasts into statistical Safety Stock, ROP, Wilson EOQ, and exportable Purchase Orders.", body_style)
        ],
        [
            Paragraph("<b>Multi-File Scalability</b>", body_style),
            Paragraph("Crashes on format variations. Single hardcoded CSV file required.", body_style),
            Paragraph("<b>Dynamic Multi-CSV Ingestion:</b> Normalizes diverse regional schemas, derives scoped catalogs, and eliminates SKU bleeding.", body_style)
        ],
        [
            Paragraph("<b>ERP / System Integration</b>", body_style),
            Paragraph("Manual copy-pasting of spreadsheet cells into ERP systems.", body_style),
            Paragraph("<b>Enterprise REST API Microservice:</b> Standardized JSON endpoints (`/predict`, `/forecast`, `/inventory/alerts`).", body_style)
        ]
    ]
    t_comp = Table(comp_data, colWidths=[130, 290, 290])
    t_comp.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BACKGROUND', (0,1), (-1,1), colors.HexColor("#F8FAFC")),
        ('BACKGROUND', (0,3), (-1,3), colors.HexColor("#F8FAFC")),
        ('BACKGROUND', (0,5), (-1,5), colors.HexColor("#F8FAFC")),
    ]))
    story.append(t_comp)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 6: TECHNICAL ARCHITECTURE & END-TO-END DATAFLOW
    # =========================================================================
    story.append(Paragraph("System Architecture & Data Pipeline", slide_heading))
    story.append(Paragraph("Modular, Decoupled Architecture from Multi-CSV Ingestion to Multi-Horizon Inference", slide_subheading))

    arch_img_path = img_dir / "system_architecture_diagram.png"
    if arch_img_path.exists():
        story.append(Image(str(arch_img_path), width=710, height=350))
    else:
        story.append(Paragraph("Architecture diagram not found.", body_style))

    story.append(PageBreak())

    # =========================================================================
    # SLIDE 7: DATASET DESIGN & 9 DIVERSE REGIONAL STREAMS
    # =========================================================================
    story.append(Paragraph("Enterprise Dataset Design & Regional Streams", slide_heading))
    story.append(Paragraph("Multi-Store Relational Schema with 9 Distinct Sample Files Preventing SKU Bleeding", slide_subheading))

    ds_c1 = Paragraph(
        "<b>Relational Data Model Architecture:</b><br/>"
        "• <b>`sales_transactions.csv` (Primary Stream):</b> Date, Store_ID, Product_ID, Base_Price, Discount_Percent, Actual_Price, Quantity, Sales, Cost, Profit, Marketing_Spend, Promotion_Active, Holiday_Season, Weekend_Flag.<br/>"
        "• <b>`products.csv` (Catalog Directory):</b> 20 Commercial SKUs across 5 sectors (Electronics, Appliances, Apparel, Furniture, Gourmet), MSRP, Unit COGS, and vendor lead times.<br/>"
        "• <b>`stores.csv` (Retail Outlets):</b> 12 outlets across North, South, East, West, Central with format tiers (Flagship: 1.45x footfall, Hypermarket: 1.25x, Mall: 1.05x, Express: 0.85x).<br/>"
        "• <b>`inventory.csv` (Warehouse Status):</b> Current stock units, daily demand mean/std, supplier lead times, and holding cost rates.<br/>"
        "• <b>`campaigns.csv` (Promotional History):</b> 18 annual retail promotions (Diwali, Republic Day, Black Friday, Monsoon Flash Sale).",
        body_style
    )
    ds_c2 = Paragraph(
        "<b>9 Pre-Engineered Distinct Sample Files:</b><br/>"
        "Each file features completely distinct products, prices, and regions:<br/>"
        "1. <b>`delhi_appliances_q2.csv`</b>: North (Air Purifiers, Thermostats, Fryers)<br/>"
        "2. <b>`mumbai_electronics_q1.csv`</b>: West (Laptops, Noise-Cancel Audio, Smartwatch)<br/>"
        "3. <b>`bangalore_fashion_q3.csv`</b>: South (Athleisure, Linen Shirts, Sneakers)<br/>"
        "4. <b>`west_mumbai_flagship_premium_tech.csv`</b>: High-end 4K displays & AI rigs<br/>"
        "5. <b>`north_delhi_hypermarket_smart_home.csv`</b>: Smart climate & kitchen IoT<br/>"
        "6. <b>`south_bengaluru_express_apparel_wear.csv`</b>: Urban fashion boutique<br/>"
        "7. <b>`central_indore_superstore_lifestyle_home.csv`</b>: Ergonomic furniture<br/>"
        "8. <b>`east_kolkata_retail_organic_gourmet.csv`</b>: Organic cold-pressed & coffee<br/>"
        "9. <b>`festive_diwali_mega_surge_sales.csv`</b>: Pan-India mega peak surge",
        body_style
    )

    t_ds = Table([[ds_c1, ds_c2]], colWidths=[355, 355])
    t_ds.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 10),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_ds)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 8: ZERO-LEAKAGE FEATURE ENGINEERING
    # =========================================================================
    story.append(Paragraph("Zero-Leakage Time-Series Feature Engineering", slide_heading))
    story.append(Paragraph("Mathematical Transformations Capturing Temporal Periodicity and Pricing Dynamics", slide_subheading))

    fe_data = [
        [
            Paragraph("<b>Feature Category</b>", card_title_style),
            Paragraph("<b>Mathematical Formula / Transformation</b>", card_title_style),
            Paragraph("<b>Business & Predictive Significance</b>", card_title_style)
        ],
        [
            Paragraph("<b>Cyclical Calendar Waves</b>", body_style),
            Paragraph("Month: \\( \\sin(2\\pi m / 12), \\cos(2\\pi m / 12) \\)<br/>Day of Week: \\( \\sin(2\\pi d / 7), \\cos(2\\pi d / 7) \\)<br/>Day of Year: \\( \\sin(2\\pi t / 365.25), \\cos(2\\pi t / 365.25) \\)", body_style),
            Paragraph("Preserves mathematical continuity between Dec 31 and Jan 1, and Sunday to Monday without artificial boundary cliffs.", body_style)
        ],
        [
            Paragraph("<b>Commercial Payday Cycles</b>", body_style),
            Paragraph("Payday Window Flag: \\( \\mathbb{I}(\\text{day} \\in [1,4] \\cup [28,31]) \\)", body_style),
            Paragraph("Captures consumer salary credit purchasing spikes occurring at month-end and month-start.", body_style)
        ],
        [
            Paragraph("<b>Price Elasticity Ratio</b>", body_style),
            Paragraph("Price Discount Ratio: \\( \\text{Actual Price} / \\text{Base MSRP} \\)<br/>Discount Depth: \\( \\text{Discount \\%} / 100.0 \\)", body_style),
            Paragraph("Enables algorithms to learn non-linear price sensitivity and unit lift per dollar markdown.", body_style)
        ],
        [
            Paragraph("<b>Log Marketing Spend</b>", body_style),
            Paragraph("Diminishing Marginal Return: \\( \\log(1 + \\text{Marketing Spend}) \\)", body_style),
            Paragraph("Models realistic diminishing returns of advertising spend, preventing explosive false projections.", body_style)
        ],
        [
            Paragraph("<b>Strict Out-of-Time Split</b>", body_style),
            Paragraph("Train: Days \\( 1 \\to (N - 90) \\) | Test: Days \\( (N - 89) \\to N \\)", body_style),
            Paragraph("Eliminates chronological leakage. Models are tested strictly on unseen future dates.", body_style)
        ]
    ]
    t_fe = Table(fe_data, colWidths=[140, 275, 295])
    t_fe.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BACKGROUND', (0,1), (-1,1), colors.HexColor("#F8FAFC")),
        ('BACKGROUND', (0,3), (-1,3), colors.HexColor("#F8FAFC")),
        ('BACKGROUND', (0,5), (-1,5), colors.HexColor("#F8FAFC")),
    ]))
    story.append(t_fe)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 9: MACHINE LEARNING ALGORITHMS EVALUATED
    # =========================================================================
    story.append(Paragraph("Machine Learning Algorithms & Mathematical Formulation", slide_heading))
    story.append(Paragraph("Ensemble Tree Regression vs. Linear Baselines for Sales Forecasting", slide_subheading))

    alg1 = Paragraph(
        "<b>1. Random Forest Regressor:</b><br/>"
        "• <b>Mechanism:</b> Ensemble of \\( B = 100 \\) bagging decision trees trained on randomized bootstrap samples with feature subsets.<br/>"
        "• <b>Averaging Formula:</b> \\( \\hat{f}_{RF}(x) = \\frac{1}{B} \\sum_{b=1}^B T_b(x) \\)<br/>"
        "• <b>Strength:</b> Drastically suppresses variance without increasing bias. Robust against outlier transactions.<br/>"
        "• <b>Performance:</b> Achieved <b>93.26% R²</b>, the highest raw variance explanation on test data.",
        body_style
    )
    alg2 = Paragraph(
        "<b>2. Histogram Gradient Boosting (Production Champion):</b><br/>"
        "• <b>Mechanism:</b> Iterative residual boosting using histogram binning (256 integer bins) for rapid split finding.<br/>"
        "• <b>Loss Minimization:</b> \\( f_m(x) = f_{m-1}(x) + \\gamma_m h_m(x) \\)<br/>"
        "• <b>Strength:</b> 4x faster training (0.62s vs 2.62s), native handling of category encodings, lower forecast error.<br/>"
        "• <b>Performance:</b> Achieved <b>16.51% WAPE</b> and <b>93.15% R²</b> — deployed as primary inference model.",
        body_style
    )
    alg3 = Paragraph(
        "<b>3. Extra Trees & Gradient Boosting Regressors:</b><br/>"
        "• <b>Extra Trees:</b> Extremely randomized splits, yielding competitive 93.19% R² with high resilience to localized noise.<br/>"
        "• <b>Standard GBDT:</b> Sequential tree boosting achieving 92.12% R²; slower training latency (9.83s).",
        body_style
    )
    alg4 = Paragraph(
        "<b>4. Decision Tree & Ridge Regression (Baselines):</b><br/>"
        "• <b>Decision Tree:</b> Prone to overfitting single-branch spikes (85.02% R², 22.56% WAPE).<br/>"
        "• <b>Ridge (L2 Penalty):</b> Fails to capture nonlinear elasticity and calendar interactions (66.51% R², 35.99% WAPE).",
        body_style
    )

    t_alg = Table([[alg1, alg2], [alg3, alg4]], colWidths=[355, 355])
    t_alg.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 8),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_alg)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 10: MODEL BENCHMARKING & MLOPS LEADERBOARD
    # =========================================================================
    story.append(Paragraph("Model Benchmarking & MLOps Leaderboard", slide_heading))
    story.append(Paragraph("Empirical Out-of-Time Backtesting Results across 1,092 Test Transactions", slide_subheading))

    chart_img_path = img_dir / "model_benchmark_chart.png"
    c_img = Image(str(chart_img_path), width=370, height=200) if chart_img_path.exists() else Paragraph("Chart missing", body_style)

    lb_data = [
        [
            Paragraph("<b>Algorithm</b>", card_title_style),
            Paragraph("<b>WAPE</b>", card_title_style),
            Paragraph("<b>MAE</b>", card_title_style),
            Paragraph("<b>RMSE</b>", card_title_style),
            Paragraph("<b>R²</b>", card_title_style),
            Paragraph("<b>Time</b>", card_title_style),
            Paragraph("<b>Status</b>", card_title_style)
        ],
        [
            Paragraph("<b>HistGradientBoosting</b>", body_style),
            Paragraph("<b>16.51%</b>", body_style),
            Paragraph("$3,313", body_style),
            Paragraph("$6,301", body_style),
            Paragraph("<b>0.9315</b>", body_style),
            Paragraph("0.62s", body_style),
            Paragraph("<font color='#16A34A'><b>Rank 1 (Prod)</b></font>", body_style)
        ],
        [
            Paragraph("Random Forest", body_style),
            Paragraph("17.15%", body_style),
            Paragraph("$3,440", body_style),
            Paragraph("$6,248", body_style),
            Paragraph("0.9326", body_style),
            Paragraph("2.62s", body_style),
            Paragraph("Rank 2", body_style)
        ],
        [
            Paragraph("Extra Trees", body_style),
            Paragraph("17.01%", body_style),
            Paragraph("$3,412", body_style),
            Paragraph("$6,282", body_style),
            Paragraph("0.9319", body_style),
            Paragraph("1.76s", body_style),
            Paragraph("Rank 3", body_style)
        ],
        [
            Paragraph("Gradient Boosting", body_style),
            Paragraph("17.15%", body_style),
            Paragraph("$3,439", body_style),
            Paragraph("$6,757", body_style),
            Paragraph("0.9212", body_style),
            Paragraph("9.83s", body_style),
            Paragraph("Rank 4", body_style)
        ],
        [
            Paragraph("Decision Tree", body_style),
            Paragraph("22.56%", body_style),
            Paragraph("$4,525", body_style),
            Paragraph("$9,317", body_style),
            Paragraph("0.8502", body_style),
            Paragraph("0.17s", body_style),
            Paragraph("Rank 5", body_style)
        ],
        [
            Paragraph("Ridge Regression", body_style),
            Paragraph("35.99%", body_style),
            Paragraph("$7,220", body_style),
            Paragraph("$13,929", body_style),
            Paragraph("0.6651", body_style),
            Paragraph("0.03s", body_style),
            Paragraph("Rank 6", body_style)
        ]
    ]
    t_lb = Table(lb_data, colWidths=[120, 42, 38, 42, 38, 32, 55])
    t_lb.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 4),
        ('ALIGN', (1,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BACKGROUND', (0,1), (-1,1), colors.HexColor("#DCFCE7")),
    ]))

    t_split10 = Table([[c_img, t_lb]], colWidths=[370, 340])
    t_split10.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_split10)
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "<b>Mathematical Formula: Weighted Absolute Percentage Error (WAPE):</b> "
        "\\( \\text{WAPE} = \\frac{\\sum |y_i - \\hat{y}_i|}{\\sum y_i} \\times 100\\% \\). "
        "Unlike standard MAPE, WAPE does not divide by zero on zero-sales days and volume-weights errors by commercial significance.",
        ParagraphStyle('WapeFoot', parent=styles['Normal'], fontSize=8, textColor=colors.HexColor("#475569"))
    ))
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 11: WAY 1: CONTINUOUS MULTI-HORIZON TRAJECTORY
    # =========================================================================
    story.append(Paragraph("Way 1: Continuous Multi-Horizon Trajectory (7 to 90 Days)", slide_heading))
    story.append(Paragraph("Recursive Time-Series Simulation with 95% Confidence Interval Uncertainty Bands", slide_subheading))

    chart_traj_path = img_dir / "forecast_trajectory_chart.png"
    c_traj = Image(str(chart_traj_path), width=390, height=210) if chart_traj_path.exists() else Paragraph("Chart missing", body_style)

    traj_desc = Paragraph(
        "<b>Predictive Engine Features:</b><br/><br/>"
        "• <b>Recursive Dynamic Horizons:</b> Generates continuous daily forecasts for 7, 14, 30, 60, or 90 days ahead.<br/>"
        "• <b>95% Shaded Confidence Bands:</b> Calculates standard prediction errors (\\( \\hat{y} \\pm 1.96 \\cdot \\sigma_e \\)) to visualize market volatility.<br/>"
        "• <b>Cumulative Demand Curves:</b> Projects cumulative sales velocity and total units demanded to support bulk procurement contracts.<br/>"
        "• <b>Commercial Parameter Controls:</b> Interactive sliders for planned discount depth (0%–40%) and daily marketing budget (\\$50–\\$800).<br/>"
        "• <b>Automated CSV Export:</b> One-click generation of procurement-ready daily forecast schedules.",
        body_style
    )

    t_w1 = Table([[c_traj, traj_desc]], colWidths=[400, 310])
    t_w1.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_w1)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 12: WAY 2 & WAY 4: POINT SENSITIVITY & CROSS-STORE FORECASTS
    # =========================================================================
    story.append(Paragraph("Way 2 & Way 4: Point Sensitivity & Cross-Store Projections", slide_heading))
    story.append(Paragraph("Granular Calendar Date Sensitivity and Simultaneous Multi-Store Territory Evaluation", slide_subheading))

    w2_card = Paragraph(
        "<b>Way 2: Single-Date Point & Sensitivity Prediction</b><br/><br/>"
        "• <b>Target Calendar Targeting:</b> Business planners pick any future date (e.g. Diwali peak, Black Friday, Year-End Flash Sale).<br/>"
        "• <b>Immediate Sensitivity Metrics:</b><br/>"
        "  - Predicted Sales Revenue ($ / ₹)<br/>"
        "  - Projected Unit Demand Volume<br/>"
        "  - Effective Unit Selling Price vs Base MSRP<br/>"
        "  - Estimated Cost of Goods Sold (COGS)<br/>"
        "  - Projected Gross Profit & Unit Margin %<br/>"
        "• <b>Calendar Context Flags:</b> Automatically evaluates whether the selected date lands on a weekend footfall lift or Q4 festive surge window.",
        body_style
    )
    w4_card = Paragraph(
        "<b>Way 4: Cross-Store & Regional Comparative Forecast</b><br/><br/>"
        "• <b>Simultaneous Territory Projection:</b> Forecasts demand across all retail store outlets in the active dataset simultaneously.<br/>"
        "• <b>Footfall Tier Scaling:</b><br/>"
        "  - Flagship Stores: 1.45x footfall lift<br/>"
        "  - Hypermarkets: 1.25x footfall lift<br/>"
        "  - Shopping Malls: 1.05x baseline footfall<br/>"
        "  - Urban Express: 0.85x boutique footfall<br/>"
        "• <b>Territory Ranking & Share:</b> Outputs a Plotly horizontal ranking bar chart identifying top-performing sales regions and percentage revenue contributions.",
        body_style
    )

    t_w24 = Table([[w2_card, w4_card]], colWidths=[355, 355])
    t_w24.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,0), colors.HexColor("#EFF6FF")),
        ('BACKGROUND', (1,0), (1,0), colors.HexColor("#F5F3FF")),
        ('BOX', (0,0), (0,0), 1, colors.HexColor("#BFDBFE")),
        ('BOX', (1,0), (1,0), 1, colors.HexColor("#DDD6FE")),
        ('PADDING', (0,0), (-1,-1), 12),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_w24)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 13: WAY 3: COMMERCIAL PRICE ELASTICITY & WHAT-IF SIMULATOR
    # =========================================================================
    story.append(Paragraph("Way 3: Commercial Price Elasticity & What-If Simulator", slide_heading))
    story.append(Paragraph("AI-Guided Commercial Profit Maximization Across 4 Pricing Strategies", slide_subheading))

    chart_el_path = img_dir / "price_elasticity_chart.png"
    c_el = Image(str(chart_el_path), width=390, height=210) if chart_el_path.exists() else Paragraph("Chart missing", body_style)

    el_desc = Paragraph(
        "<b>Multi-Scenario Comparative Simulation:</b><br/><br/>"
        "1. <b>Standard Baseline (0% Off):</b> Standard MSRP with baseline organic demand.<br/>"
        "2. <b>Moderate Promotion (15% Off):</b> Commercial promo paired with \\$250 marketing spend.<br/>"
        "3. <b>Aggressive Flash Sale (30% Off):</b> Heavy clearance markdown with \\$450 marketing spend.<br/>"
        "4. <b>Premium Markup (+10%):</b> Margin expansion strategy testing consumer brand loyalty.<br/><br/>"
        "💡 <b>Automated AI Commercial Recommendation:</b><br/>"
        "The system evaluates gross profit across all 4 scenarios and outputs an executive advisory (e.g. <i>\"Moderate Promotion maximizes net profit at ₹18,200 with 334 units demanded, whereas Flash Sale generates higher gross revenue but lowers net profit due to unit margin compression.\"</i>)",
        body_style
    )

    t_w3 = Table([[c_el, el_desc]], colWidths=[400, 310])
    t_w3.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_w3)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 14: SUPPLY CHAIN & INVENTORY OPTIMIZATION FORMULAS
    # =========================================================================
    story.append(Paragraph("Way 5: Dynamic Supply Chain Optimization (ROP & EOQ)", slide_heading))
    story.append(Paragraph("Translating Machine Learning Predictions into Statistical Warehouse Replenishment", slide_subheading))

    sc_f1 = Paragraph(
        "<b>1. Dynamic Statistical Safety Stock (SS):</b><br/>"
        "$$SS = Z_{\\alpha} \\times \\sqrt{L \\cdot \\sigma_d^2 + d^2 \\cdot \\sigma_L^2}$$<br/>"
        "• \\( Z_{\\alpha} \\): Service level factor (1.645 for 95%, 2.326 for 99%).<br/>"
        "• \\( L \\): Supplier lead time in days.<br/>"
        "• \\( \\sigma_d \\): Standard deviation of daily customer demand.<br/>"
        "• \\( \\sigma_L \\): Standard deviation of supplier delivery lead time.<br/>"
        "<i>Unlike naive formulas, accounts for both customer demand surges and vendor delivery delays.</i>",
        body_style
    )
    sc_f2 = Paragraph(
        "<b>2. Dynamic Reorder Point (ROP):</b><br/>"
        "$$ROP = (d_{\\text{daily}} \\times L) + SS$$<br/>"
        "• Triggers a replenishment order the moment inventory drops below \\( ROP \\).<br/><br/>"
        "<b>3. Economic Order Quantity (EOQ - Wilson Formula):</b><br/>"
        "$$EOQ = \\sqrt{\\frac{2 \\cdot D \\cdot S}{H}}$$<br/>"
        "• \\( D \\): Annual customer demand units.<br/>"
        "• \\( S \\): Order setup / fixed procurement transaction cost ($150).<br/>"
        "• \\( H \\): Annual unit inventory holding cost (\\( 0.20 \\times \\text{COGS} \\)).<br/>"
        "• Minimizes total inventory holding and ordering expenditures.",
        body_style
    )

    t_sc = Table([[sc_f1, sc_f2]], colWidths=[355, 355])
    t_sc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 10),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_sc)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 15: SUPPLY CHAIN INVENTORY HEALTH & ABC STRATIFICATION
    # =========================================================================
    story.append(Paragraph("Inventory Health Monitoring & ABC Stratification", slide_heading))
    story.append(Paragraph("Real-Time Stockout Prevention, ABC Pareto Stratification & Automated Purchase Orders", slide_subheading))

    chart_inv_path = img_dir / "inventory_abc_chart.png"
    c_inv = Image(str(chart_inv_path), width=390, height=195) if chart_inv_path.exists() else Paragraph("Chart missing", body_style)

    inv_ops = Paragraph(
        "<b>Automated Supply Chain Operations:</b><br/><br/>"
        "• <b>Four-Tier Status Classification:</b><br/>"
        "  - 🚨 <b>CRITICAL STOCKOUT RISK:</b> Stock \\( \\le SS \\) (Urgent order required).<br/>"
        "  - ⚠️ <b>REORDER RECOMMENDED:</b> Stock \\( \\le ROP \\) (Order EOQ units).<br/>"
        "  - ✅ <b>HEALTHY OPTIMAL:</b> Days of Supply between 15 and 45 days.<br/>"
        "  - 📦 <b>OVERSTOCKED:</b> Days of Supply > 45 days (Capital lockup alert).<br/><br/>"
        "• <b>Supply Chain Stress-Testing Simulator:</b><br/>"
        "  Interactive sliders simulating unexpected demand surges (+10% to +80%) and vendor delivery delays (+1 to +14 days) to predict which SKUs stock out before shipment arrival.<br/><br/>"
        "• <b>One-Click Automated Purchase Order (PO) Exporter:</b><br/>"
        "  Filters all SKUs needing replenishment and generates an exportable CSV PO for procurement departments.",
        body_style
    )

    t_inv_slide = Table([[c_inv, inv_ops]], colWidths=[400, 310])
    t_inv_slide.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_inv_slide)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 16: DYNAMIC MULTI-CSV INGESTION & LIVE PRODUCT EDITOR
    # =========================================================================
    story.append(Paragraph("Multi-CSV Ingestion & Scoped Product Directory", slide_heading))
    story.append(Paragraph("Robust Batch Parsing, Dynamic Catalog Derivation, and Live Name/Value Editing", slide_subheading))

    ing1 = Paragraph(
        "<b>Multi-CSV Ingestion Capabilities (Tab 7):</b><br/><br/>"
        "• <b>Robust Multi-Format Parsing:</b> Automatically detects and handles UTF-8, CP1252, Latin-1 encodings and comma/semicolon/tab delimiters.<br/>"
        "• <b>Flexible Column Alias Normalization:</b> Automatically maps non-standard column headers (e.g. `Item_Name`, `SKU`, `Revenue`, `Units`, `Turnover`) to canonical schemas.<br/>"
        "• <b>Dedicated Single-File Screen Viewer:</b> Inspect individual uploaded files one at a time with instant KPI metrics, data editors, and daily revenue charts.<br/>"
        "• <b>Unique Value Variance Engine:</b> Automatically applies randomized \\(\\pm 15\\%\\) price jitter and \\(\\pm 20\\%\\) quantity variance to generate distinct realistic test datasets.",
        body_style
    )
    ing2 = Paragraph(
        "<b>Scoped Product Directory & Live Name / Value Editor:</b><br/><br/>"
        "• <b>Strict Dynamic Catalog Scoping:</b> Eliminates master catalog bleed. Dropdowns strictly show products from the active file (e.g. 4 SKUs for Delhi, not 21).<br/>"
        "• <b>Related Dashboard Products Directory:</b> Interactive table displaying active SKUs, avg prices, historical units, gross sales, gross margins, and stock status.<br/>"
        "• <b>Live Product Renaming:</b> Change SKU names across transactions and catalogs with instant UI and prediction synchronization.<br/>"
        "• <b>Value Adjustments:</b> Apply price multipliers (0.5x–2.5x) and demand multipliers (0.5x–3.0x) with real-time profit recalculation.<br/>"
        "• <b>Custom SKU Synthesizer:</b> Inject brand-new products with custom daily demand and pricing into active datasets.",
        body_style
    )

    t_ing = Table([[ing1, ing2]], colWidths=[355, 355])
    t_ing.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 10),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_ing)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 17: DASHBOARD USER INTERFACE ARCHITECTURE (7 CORE TABS)
    # =========================================================================
    story.append(Paragraph("Streamlit Dashboard Architecture (7 Core Tabs)", slide_heading))
    story.append(Paragraph("Enterprise Analytical Experience Designed for C-Suite and Supply Chain Planners", slide_subheading))

    dash_tabs = [
        [
            Paragraph("<b>Tab Number & Title</b>", card_title_style),
            Paragraph("<b>Key Operational Functionality & Visual Components</b>", card_title_style)
        ],
        [
            Paragraph("<b>Tab 1: Executive KPI Command Center</b>", body_style),
            Paragraph("Gross revenue, total units, gross profit margin %, average order value, 7-day moving average velocity curves, top 5 SKUs, and top store outlets.", body_style)
        ],
        [
            Paragraph("<b>Tab 2: Multi-Way Demand Forecaster</b>", body_style),
            Paragraph("4 distinct prediction subtabs: Multi-horizon trajectory (95% CI), Single-date point prediction, Commercial price elasticity, and Cross-store comparative forecasts.", body_style)
        ],
        [
            Paragraph("<b>Tab 3: Supply Chain & Inventory Optimization</b>", body_style),
            Paragraph("Monitored active SKUs, critical stockout alerts, dynamic Safety Stock, ROP, Wilson EOQ, supply chain stress-testing simulator, and Automated PO Exporter.", body_style)
        ],
        [
            Paragraph("<b>Tab 4: What-If Business & Elasticity Simulator</b>", body_style),
            Paragraph("Interactive commercial sandbox comparing Baseline vs 15% Promo vs 30% Flash vs +10% Markup with unit margin and net profit projections.", body_style)
        ],
        [
            Paragraph("<b>Tab 5: MLOps Leaderboard & Model Governance</b>", body_style),
            Paragraph("Out-of-time backtesting rankings (WAPE, MAE, RMSE, R², Bias %), feature importance bar charts, and one-click model retraining trigger.", body_style)
        ],
        [
            Paragraph("<b>Tab 6: Master Data Hub & Relational Explorer</b>", body_style),
            Paragraph("Relational file inspector across all 5 enterprise tables with disk paths, row counts, download buttons, and active custom dataset scoping callout.", body_style)
        ],
        [
            Paragraph("<b>Tab 7: Multi-CSV Data Ingestion Portal</b>", body_style),
            Paragraph("Batch uploader, single-file viewer, variance engine, batch merger, Related Products Directory, SKU renamer, and value multiplier tools.", body_style)
        ]
    ]
    t_dash = Table(dash_tabs, colWidths=[230, 480])
    t_dash.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 4.5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BACKGROUND', (0,1), (-1,1), colors.HexColor("#F8FAFC")),
        ('BACKGROUND', (0,3), (-1,3), colors.HexColor("#F8FAFC")),
        ('BACKGROUND', (0,5), (-1,5), colors.HexColor("#F8FAFC")),
        ('BACKGROUND', (0,7), (-1,7), colors.HexColor("#F8FAFC")),
    ]))
    story.append(t_dash)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 18: ENTERPRISE REST API MICROSERVICE
    # =========================================================================
    story.append(Paragraph("Enterprise REST API Microservice Architecture", slide_heading))
    story.append(Paragraph("Production Integration Endpoints for ERP (SAP, Oracle) and CRM Platforms", slide_subheading))

    api_data = [
        [
            Paragraph("<b>HTTP Method & Endpoint</b>", card_title_style),
            Paragraph("<b>Payload Parameters / Query</b>", card_title_style),
            Paragraph("<b>Response Description & Status</b>", card_title_style)
        ],
        [
            Paragraph("<code>GET /health</code>", body_style),
            Paragraph("None", body_style),
            Paragraph("<code>{\"status\": \"healthy\", \"timestamp\": \"...\"}</code> (HTTP 200)", body_style)
        ],
        [
            Paragraph("<code>GET /api/v1/model-info</code>", body_style),
            Paragraph("None", body_style),
            Paragraph("Model type, algorithm name, training timestamp, and feature list.", body_style)
        ],
        [
            Paragraph("<code>GET /api/v1/leaderboard</code>", body_style),
            Paragraph("None", body_style),
            Paragraph("Benchmarking table of all 6 algorithms with WAPE, R², MAE, RMSE.", body_style)
        ],
        [
            Paragraph("<code>POST /api/v1/predict</code>", body_style),
            Paragraph("<code>{\"date\": \"...\", \"product\": \"...\", \"region\": \"...\", \"discount\": 10}</code>", body_style),
            Paragraph("Single-day demand units, predicted sales ($), COGS, gross margin %.", body_style)
        ],
        [
            Paragraph("<code>POST /api/v1/forecast</code>", body_style),
            Paragraph("<code>{\"start_date\": \"...\", \"horizon\": 30, \"product\": \"...\"}</code>", body_style),
            Paragraph("Array of daily predictions with 95% Confidence Intervals & cumulative units.", body_style)
        ],
        [
            Paragraph("<code>POST /api/v1/inventory/alerts</code>", body_style),
            Paragraph("<code>{\"service_level\": 0.95}</code>", body_style),
            Paragraph("Stock status, Safety Stock, ROP, EOQ, and Purchase Order recommendations.", body_style)
        ],
        [
            Paragraph("<code>POST /api/v1/simulate</code>", body_style),
            Paragraph("<code>{\"date\": \"...\", \"product\": \"...\", \"region\": \"...\"}</code>", body_style),
            Paragraph("Comparative financial metrics across 4 commercial pricing scenarios.", body_style)
        ]
    ]
    t_api = Table(api_data, colWidths=[170, 260, 280])
    t_api.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 4.5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BACKGROUND', (0,1), (-1,1), colors.HexColor("#F8FAFC")),
        ('BACKGROUND', (0,3), (-1,3), colors.HexColor("#F8FAFC")),
        ('BACKGROUND', (0,5), (-1,5), colors.HexColor("#F8FAFC")),
        ('BACKGROUND', (0,7), (-1,7), colors.HexColor("#F8FAFC")),
    ]))
    story.append(t_api)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 19: SYSTEM VERIFICATION & PYTEST TEST SUITE
    # =========================================================================
    story.append(Paragraph("System Verification & Quality Assurance", slide_heading))
    story.append(Paragraph("Comprehensive Automated Test Suite: 35 Unit and Integration Tests Passing", slide_subheading))

    test1 = Paragraph(
        "<b>Automated Test Suite Structure (`pytest`):</b><br/><br/>"
        "• <b>`tests/test_pipeline.py` (5 Tests):</b><br/>"
        "  - Feature matrix dimension and encoding integrity.<br/>"
        "  - Out-of-time chronological 90-day split validation.<br/>"
        "  - Model training convergence and artifact persistence.<br/>"
        "  - Inference latency validation (< 50ms per prediction).<br/><br/>"
        "• <b>`tests/test_api.py` (7 Tests):</b><br/>"
        "  - HTTP 200 health check endpoint verification.<br/>"
        "  - JSON schema validation for `/predict`, `/forecast`, `/inventory`.<br/>"
        "  - Bad request (HTTP 400/422) handling for missing fields.<br/><br/>"
        "• <b>`tests/test_college_dashboard.py` (4 Tests):</b><br/>"
        "  - Academic compliance with Dr. J. J. Magdum College syllabus.<br/>"
        "  - Evaluation metric display verification (MAE, RMSE, R²).",
        body_style
    )
    test2 = Paragraph(
        "<b>Multi-CSV & Dynamic Scoping Tests (`test_csv_upload.py` - 19 Tests):</b><br/><br/>"
        "• <b>Encoding & Delimiter Tests:</b> UTF-8, Latin-1, CP1252, semicolon separation.<br/>"
        "• <b>Batch Processing Integrity:</b> Ingestion of 3+ files with zero schema collisions.<br/>"
        "• <b>Zero-Bleed Dynamic Scoping:</b> Derives `df_products`, `df_stores`, and `df_inventory` strictly for active files.<br/>"
        "• <b>All 4 Prediction Ways Verification:</b> Validates continuous trajectory, point forecast, elasticity simulator, and cross-store forecasts on custom CSVs.<br/>"
        "• <b>Live Product Directory & Renaming:</b> Verifies renaming `Compact Air Purifier Pro` -> `Air Purifier Max 2026` across transaction tables and forecaster registration.<br/>"
        "• <b>Value Multiplier Recalculation:</b> Validates mathematical scaling of Price, Quantity, Sales, and Profit.",
        body_style
    )

    t_tests = Table([[test1, test2]], colWidths=[355, 355])
    t_tests.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 10),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_tests)
    story.append(Spacer(1, 10))

    banner_pass = Paragraph(
        "<b>Pytest Execution Result:</b> <code>35 passed in 7.61s (100% Pass Rate)</code>  |  Platform: Windows 11  |  Python: 3.14  |  Test Framework: pytest-9.1.1",
        ParagraphStyle('PassBan', parent=styles['Normal'], fontSize=9, textColor=colors.HexColor("#166534"), backColor=colors.HexColor("#DCFCE7"), borderColor=colors.HexColor("#86EFAC"), borderWidth=1, borderPadding=8)
    )
    story.append(banner_pass)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 20: CONCLUSION, ACADEMIC OUTCOMES & FUTURE SCOPE
    # =========================================================================
    story.append(Paragraph("Conclusion, Academic Outcomes & Future Scope", slide_heading))
    story.append(Paragraph("Fulfilling MCA Major Project Requirements with Industry-Ready Technical Excellence", slide_subheading))

    c_con1 = Paragraph(
        "<b>Academic & Technical Conclusions:</b><br/><br/>"
        "• <b>Complete ML Lifecycle Demonstrated:</b> Successful execution of data preprocessing, cyclical feature engineering, out-of-time model training, MLOps benchmarking, and deployment.<br/>"
        "• <b>Superior Predictive Accuracy:</b> HistGradientBoosting and Random Forest achieved <b>93.15%–93.26% R²</b>, outperforming traditional linear/statistical methods by > 26% R².<br/>"
        "• <b>Dual Commercial Value:</b> Successfully connected time-series demand predictions with actionable warehouse replenishment decisions (Safety Stock, ROP, Wilson EOQ).<br/>"
        "• <b>Robust Enterprise Architecture:</b> Engineered a zero-bleed dynamic scoping pipeline supporting heterogeneous multi-CSV ingestion with interactive renaming and value adjusting.",
        body_style
    )
    c_con2 = Paragraph(
        "<b>Future Enhancements & Scalability:</b><br/><br/>"
        "• <b>Deep Learning Integration:</b> Incorporate Temporal Fusion Transformers (TFT) and LSTM architectures for multi-year recurrent dependencies.<br/>"
        "• <b>Exogenous Macroeconomic Signals:</b> Integrate live weather APIs, local holiday feeds, inflation indices, and competitor price web scrapers.<br/>"
        "• <b>Multi-Echelon Warehouse Routing:</b> Extend single-warehouse safety stock models to multi-echelon regional distribution centers (RDC) and store transfer logistics.<br/>"
        "• <b>Cloud Containerization:</b> Package platform into Docker containers with Kubernetes autoscaling on AWS ECS / Google Cloud Run.",
        body_style
    )

    t_con = Table([[c_con1, c_con2]], colWidths=[355, 355])
    t_con.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 10),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_con)
    story.append(PageBreak())

    # =========================================================================
    # SLIDE 21: ACKNOWLEDGEMENTS & Q&A
    # =========================================================================
    story.append(Spacer(1, 40))
    story.append(Paragraph("THANK YOU!", ParagraphStyle('BigThank', parent=title_style, alignment=1, fontSize=32, leading=36)))
    story.append(Spacer(1, 12))
    story.append(Paragraph(
        "<b>Questions, Feedback & Discussion</b>",
        ParagraphStyle('ThankSub', parent=subtitle_style, alignment=1, fontSize=14, leading=18, textColor=colors.HexColor("#D97706"))
    ))
    story.append(Spacer(1, 30))

    ack_box = Paragraph(
        "<b>Sincere Acknowledgements & Gratitude:</b><br/><br/>"
        "I express my deepest gratitude to my Project Guide <b>Prof. V. A. Landage</b> for his invaluable mentorship and technical guidance throughout this research work.<br/><br/>"
        "I extend my heartfelt thanks to Project Coordinator <b>Prof. S. A. Bhagwat</b>, Dean of R&D <b>Prof. P. Belgali</b>, and Head of Department <b>Prof. P. V. Kothawale</b> for providing the institutional support, laboratory facilities, and encouragement to execute this major project.<br/><br/>"
        "Finally, I thank <b>Dr. J. J. Magdum College of Engineering, Jaysingpur</b> for the academic environment and learning opportunities.",
        ParagraphStyle('AckText', parent=body_style, alignment=1, leading=16, fontSize=10)
    )
    story.append(ack_box)
    story.append(Spacer(1, 30))

    student_sign = Paragraph(
        "<b>Candidate:</b> Vishal Raju Shinde  |  <b>Roll No:</b> 50  |  <b>Course:</b> Master of Computer Application (MCA)<br/>"
        "<b>Institute:</b> Dr. J. J. Magdum College of Engineering, Jaysingpur",
        ParagraphStyle('SignText', parent=body_style, alignment=1, fontSize=9, textColor=colors.HexColor("#475569"))
    )
    story.append(student_sign)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Successfully generated Presentation PDF: {output_path} (Size: {os.path.getsize(output_path):,} bytes)")

if __name__ == "__main__":
    generate_presentation_pdf("college_deliverables/AI_Sales_Forecasting_Presentation.pdf")
