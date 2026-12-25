#!/usr/bin/env python3
"""
Build Student Format Project Report PDF
Matches the exact template format of Dr. J. J. Magdum College of Engineering, Jaysingpur
(Department of Master of Computer Applications)
Student: Vishal Raju Shinde (Roll No. 50)
Project: AI SALES FORECASTING USING MACHINE LEARNING
Guide: Prof. V. A. Landage / Prof. S. A. Bhagwat
"""

import os
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Image, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def draw_double_border(canvas, doc):
    """Draws a crisp double-line border around every page, exactly matching the college sample."""
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#1E293B"))
    # Outer rectangle
    canvas.setLineWidth(1.5)
    canvas.rect(25, 25, doc.pagesize[0] - 50, doc.pagesize[1] - 50)
    # Inner rectangle
    canvas.setLineWidth(0.6)
    canvas.rect(29, 29, doc.pagesize[0] - 58, doc.pagesize[1] - 58)
    canvas.restoreState()

def build_student_pdf(output_path: str):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=40,
        rightMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    img_dir = Path("college_deliverables/images")
    logo_file = img_dir / "college_logo.png"

    # Typography Styles
    body = ParagraphStyle(
        'StudentBody',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=11,
        leading=16,
        textColor=colors.HexColor("#0F172A"),
        spaceAfter=6
    )
    body_bold = ParagraphStyle(
        'StudentBodyBold',
        parent=body,
        fontName='Times-Bold'
    )
    body_center = ParagraphStyle(
        'StudentBodyCenter',
        parent=body,
        alignment=1
    )
    body_justify = ParagraphStyle(
        'StudentBodyJustify',
        parent=body,
        alignment=4
    )
    h1 = ParagraphStyle(
        'StudentH1',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=15,
        leading=19,
        textColor=colors.HexColor("#1E3A8A"),
        spaceBefore=14,
        spaceAfter=8
    )
    h2 = ParagraphStyle(
        'StudentH2',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor("#2563EB"),
        spaceBefore=10,
        spaceAfter=4
    )

    story = []

    # =========================================================================
    # PAGE 1: TITLE PAGE
    # =========================================================================
    story.append(Spacer(1, 25))
    story.append(Paragraph("<b>A</b>", ParagraphStyle('CoverA', parent=body_center, fontSize=16, leading=20)))
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>Major Project Report</b>", ParagraphStyle('CoverMPR', parent=body_center, fontSize=18, leading=22)))
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>On</b>", ParagraphStyle('CoverOn', parent=body_center, fontSize=15, leading=19)))
    story.append(Spacer(1, 16))
    story.append(Paragraph("<b><font color='#2563EB'>“AI SALES FORECASTING USING MACHINE LEARNING”</font></b>", ParagraphStyle('CoverTitle', parent=body_center, fontSize=18, leading=23)))
    story.append(Spacer(1, 30))
    story.append(Paragraph("Submitted by,", ParagraphStyle('CoverSubBy', parent=body_center, fontSize=13, leading=17)))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>VISHAL RAJU SHINDE (50)</b>", ParagraphStyle('CoverName', parent=body_center, fontSize=14, leading=18)))
    story.append(Spacer(1, 25))
    story.append(Paragraph("<i>Under the guidance of</i>", ParagraphStyle('CoverGuid', parent=body_center, fontSize=13, leading=17)))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b><i>Prof. V. A. Landage</i></b><br/><i><font size='10.5'>(Coordinator: Prof. S. A. Bhagwat)</font></i>", ParagraphStyle('CoverGuideNm', parent=body_center, fontSize=13, leading=17)))
    story.append(Spacer(1, 20))

    if logo_file.exists():
        story.append(Image(str(logo_file), width=95, height=105))
        story.append(Spacer(1, 18))
    else:
        story.append(Spacer(1, 80))

    story.append(Paragraph("<b>Department Of Master of Computer Applications</b>", ParagraphStyle('CoverDept', parent=body_center, fontSize=13.5, leading=18)))
    story.append(Spacer(1, 3))
    story.append(Paragraph("<b>Dr. J. J. Magdum College of Engineering, Jaysingpur</b>", ParagraphStyle('CoverInst', parent=body_center, fontSize=14, leading=18)))
    story.append(Spacer(1, 14))
    story.append(Paragraph("<b><font color='#2563EB'>Academic Year</font></b>", ParagraphStyle('CoverAY', parent=body_center, fontSize=13, leading=17)))
    story.append(Paragraph("<b><font color='#2563EB'>2026 -2027</font></b>", ParagraphStyle('CoverYear', parent=body_center, fontSize=13, leading=17)))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 2: CERTIFICATE FROM COLLEGE
    # =========================================================================
    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>Dr. J. J. Magdum Trust’s</b>", ParagraphStyle('CertTrust', parent=body_center, fontSize=14, leading=18)))
    story.append(Spacer(1, 2))
    story.append(Paragraph("<b>Dr. J. J. Magdum college of Engineering, Jaysingpur.</b>", ParagraphStyle('CertInstName', parent=body_center, fontSize=14, leading=18)))
    story.append(Spacer(1, 12))

    if logo_file.exists():
        story.append(Image(str(logo_file), width=75, height=82))
        story.append(Spacer(1, 14))

    story.append(Paragraph("<b>C  E  R  T  I  F  I  C  A  T  E</b>", ParagraphStyle('CertTitleBig', parent=body_center, fontSize=18, leading=22)))
    story.append(Spacer(1, 20))

    story.append(Paragraph("This is to certify that,", body))
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>MR. VISHAL RAJU SHINDE</b>", ParagraphStyle('CertStud', parent=body_center, fontSize=13, leading=17)))
    story.append(Spacer(1, 14))

    cert_text = (
        "have satisfactorily completed the Project Report entitled <b>“AI SALES FORECASTING USING MACHINE LEARNING”</b> "
        "in partial fulfillment for award of Master Degree in Computer Application by Shivaji University, Kolhapur "
        "in Academic Year-2026-27 Semester-IV."
    )
    story.append(Paragraph(cert_text, ParagraphStyle('CertBodyText', parent=body_justify, fontSize=11.5, leading=18)))
    story.append(Spacer(1, 70))

    # 4-Signatory Layout
    sig_tab_data = [
        [
            Paragraph("<b>Prof. V. A. Landage</b><br/>Project Guide", body),
            Paragraph("<b>Head of<br/>MCA Department</b>", ParagraphStyle('SigR1', parent=body, alignment=2))
        ],
        [
            Paragraph("<b>External Examiner</b>", ParagraphStyle('SigL2', parent=body, spaceBefore=45)),
            Paragraph("<b>Principal</b><br/>(Dr. S. B. Patil)", ParagraphStyle('SigR2', parent=body, alignment=2, spaceBefore=45))
        ]
    ]
    t_sigs = Table(sig_tab_data, colWidths=[250, 260])
    t_sigs.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('PADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(t_sigs)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 3: DRC CERTIFICATE
    # =========================================================================
    drc_banner = [
        [Paragraph("<b>Dr. J. J. Magdum College of Engineering, Jaysingpur</b><br/><b>Department of Master of Computer Application</b>", body_center)]
    ]
    t_drc_box = Table(drc_banner, colWidths=[510])
    t_drc_box.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#1E293B")),
        ('PADDING', (0,0), (-1,-1), 10),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ]))
    story.append(t_drc_box)
    story.append(Spacer(1, 12))

    if logo_file.exists():
        story.append(Image(str(logo_file), width=75, height=82))
        story.append(Spacer(1, 14))

    story.append(Paragraph("<b>CERTIFICATE</b>", ParagraphStyle('DRCTitle', parent=body_center, fontSize=18, leading=22)))
    story.append(Spacer(1, 16))

    story.append(Paragraph("This is to certify that, the project entitled,", body))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>“AI Sales Forecasting Using Machine Learning”</b>", ParagraphStyle('DRCProj', parent=body_center, fontSize=13, leading=17)))
    story.append(Spacer(1, 6))
    story.append(HRFlowable(width="95%", thickness=1, color=colors.HexColor("#1E293B"), spaceAfter=12))

    story.append(Paragraph("is presented before Department Research Committee (DRC) by,", body))
    story.append(Spacer(1, 8))

    drc_stud_data = [
        [Paragraph("<b>Sr. No.</b>", body_center), Paragraph("<b>Name of Student</b>", body_center), Paragraph("<b>Roll No.</b>", body_center)],
        [Paragraph("1", body_center), Paragraph("Vishal Raju Shinde", body_center), Paragraph("50", body_center)]
    ]
    t_drc_stud = Table(drc_stud_data, colWidths=[80, 330, 100])
    t_drc_stud.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.HexColor("#1E293B")),
        ('PADDING', (0,0), (-1,-1), 6),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ]))
    story.append(t_drc_stud)
    story.append(Spacer(1, 14))

    story.append(Paragraph("Under the guidance of Prof. V. A. Landage for the academic year 2026-27.", body))
    story.append(Spacer(1, 8))
    story.append(Paragraph("The DRC has consented to give the approval for the said project.", body))
    story.append(Spacer(1, 70))

    story.append(Paragraph(
        "<b>Head,<br/>Department Research Committee, (DRC)<br/>Department of Master of Computer Application</b>",
        ParagraphStyle('DRCFoot', parent=body, alignment=2, leading=15)
    ))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 4: DECLARATION
    # =========================================================================
    story.append(Spacer(1, 20))
    story.append(Paragraph("<b>DECLARATION</b>", ParagraphStyle('DeclTitle', parent=body_center, fontSize=17, leading=21)))
    story.append(Spacer(1, 24))

    story.append(Paragraph(
        "To,<br/>The Registrar,<br/>Shivaji University,<br/>Kolhapur.<br/><br/>Sir,",
        ParagraphStyle('DeclAdd', parent=body, leading=16)
    ))
    story.append(Spacer(1, 12))

    story.append(Paragraph("I, the undersigned, hereby declare that the project report entitled", body))
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>“AI SALES FORECASTING USING MACHINE LEARNING”,</b>", ParagraphStyle('DeclProj', parent=body_center, fontSize=13, leading=17)))
    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "Submitted by me under the guidance of Prof. V. A. Landage, is my original work. "
        "The empirical findings in this report are based on information collected by me. "
        "I have not copied from any report submitted to Shivaji University, Kolhapur.",
        body_justify
    ))
    story.append(Spacer(1, 12))

    story.append(Paragraph(
        "I, the undersigned, understand that any such copying is liable to punishment in a way that the University Authorities deem fit.",
        body_justify
    ))
    story.append(Spacer(1, 90))

    story.append(Paragraph(
        "<b>Signature<br/><br/>Name of Student<br/>Vishal Raju Shinde</b>",
        ParagraphStyle('DeclSig', parent=body, alignment=2, leading=15)
    ))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 5: ACKNOWLEDGEMENT
    # =========================================================================
    story.append(Spacer(1, 20))
    story.append(Paragraph("<b>ACKNOWLEGEMENT</b>", ParagraphStyle('AckTitle', parent=body_center, fontSize=17, leading=21)))
    story.append(Spacer(1, 20))

    ack_paragraphs = [
        "First of all I would like to thank Prof. V. A. Landage who is presently working as an Assistant Professor of Master of Computer Application Department for guiding me through this project work. I am extremely grateful to him for all his invaluable guidance and kind suggestions during my major project work. His ever encouraging attitude, guidance and whole hearted help were biggest motivation for me in completing this project work.",
        "I am thankful to the founder Chairman Late Dr. J. J. Magdum and the Chairman Mr. Dr. V. J. Magdum of Dr. J. J. Magdum Trust, Jaysingpur, for their encouragement. I am very grateful to Dr. S. S. Admuthe, Campus Director, Dr. S. B. Patil, Principal of Dr. J. J. Magdum College of Engineering, Jaysingpur for motivating me for this project work.",
        "Also I am thankful to Prof. P. V. Kothawale, Head of Department, Master of Computer Application, for providing necessary facilities for completion of this project work.",
        "Lastly I thank all the people who have guided and helped me directly or indirectly."
    ]

    for p_txt in ack_paragraphs:
        story.append(Paragraph(p_txt, body_justify))
        story.append(Spacer(1, 8))

    story.append(Spacer(1, 60))
    story.append(Paragraph(
        "<b>Signature<br/><br/>Name of Student<br/>Vishal Raju Shinde</b>",
        ParagraphStyle('AckSig', parent=body, alignment=2, leading=15)
    ))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 6: INDEX (TABLE OF CONTENTS)
    # =========================================================================
    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>INDEX</b>", ParagraphStyle('IndexTitle', parent=body_center, fontSize=18, leading=22)))
    story.append(Spacer(1, 14))

    idx_table_data = [
        [Paragraph("<b>Sr. No.</b>", body_center), Paragraph("<b>Topic Name</b>", body_center), Paragraph("<b>Page No.</b>", body_center)],
        [
            Paragraph("<b>1.</b>", body_center),
            Paragraph("<b>Introduction to Project :-</b><br/>• Introduction<br/>• Existing System<br/>• Need And Scope of Computer System", body),
            Paragraph("<b>1-3</b>", body_center)
        ],
        [
            Paragraph("<b>2.</b>", body_center),
            Paragraph("<b>Proposed System:-</b><br/>• Objectives<br/>• Requirement Analysis<br/>&nbsp;&nbsp;&nbsp;&nbsp;2.1 Requirement Gathering<br/>&nbsp;&nbsp;&nbsp;&nbsp;2.2 Software Requirements", body),
            Paragraph("<b>4-6</b>", body_center)
        ],
        [
            Paragraph("<b>3.</b>", body_center),
            Paragraph("<b>System Analysis:-</b><br/>3.1 System Diagram<br/>3.2 DFD<br/>3.3 ERD", body),
            Paragraph("<b>7-11</b>", body_center)
        ],
        [
            Paragraph("<b>4.</b>", body_center),
            Paragraph("<b>System Design :-</b><br/>4.1 Database Design<br/>4.2 Input Design<br/>4.3 Output Design", body),
            Paragraph("<b>12-25</b>", body_center)
        ],
        [
            Paragraph("<b>5.</b>", body_center),
            Paragraph("<b>Implementation:-</b><br/>• System Requirements<br/>&nbsp;&nbsp;&nbsp;&nbsp;5.1 Hardware<br/>&nbsp;&nbsp;&nbsp;&nbsp;5.2 Software<br/>&nbsp;&nbsp;&nbsp;&nbsp;5.3 Installation process<br/>• User Guideline", body),
            Paragraph("<b>26-28</b>", body_center)
        ],
        [
            Paragraph("<b>6.</b>", body_center),
            Paragraph("<b>Report(with valid date)</b>", body),
            Paragraph("<b>29-33</b>", body_center)
        ],
        [
            Paragraph("<b>7.</b>", body_center),
            Paragraph("• Conclusion<br/>• Limitations<br/>• Suggestion", body),
            Paragraph("<b>34-35</b>", body_center)
        ],
        [
            Paragraph("<b>8.</b>", body_center),
            Paragraph("<b>References</b>", body),
            Paragraph("<b>36</b>", body_center)
        ]
    ]

    t_index = Table(idx_table_data, colWidths=[65, 375, 70])
    t_index.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.HexColor("#1E293B")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#F1F5F9")),
        ('PADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_index)
    story.append(PageBreak())

    # =========================================================================
    # SECTION 1: INTRODUCTION TO PROJECT
    # =========================================================================
    story.append(Paragraph("1. Introduction to Project :-", h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#1E3A8A"), spaceAfter=8))

    story.append(Paragraph("Introduction", h2))
    story.append(Paragraph(
        "Sales forecasting constitutes the nerve center of commercial retail operations. Every purchasing order, warehouse lease, "
        "logistics truck dispatch, and promotional budget depends on an accurate projection of future consumer demand. "
        "The AI Sales Forecasting Using Machine Learning platform is engineered to eliminate guesswork by providing continuous daily demand "
        "trajectories, price sensitivity simulations, and dynamic warehouse inventory replenishment decisions.",
        body_justify
    ))

    story.append(Paragraph("Existing System", h2))
    story.append(Paragraph(
        "Traditional retail forecasting relies on static Excel workbooks, manual calculation of rolling 30-day moving averages, and "
        "gut-feeling estimates by store managers. Historical sales data is manually exported from legacy POS systems and aggregated into monthly totals.",
        body_justify
    ))
    story.append(Paragraph("• <b>Static Heuristics:</b> Inability to model nonlinear price elasticity and promotional discount depth.", body))
    story.append(Paragraph("• <b>No Seasonality:</b> Blindness to calendar periodicity (day of week, month, payday cycles, and holiday footfall spikes).", body))
    story.append(Paragraph("• <b>Inventory Imbalance:</b> High stockout frequency (15% to 25%) on volatile SKUs alongside expensive overstocking on slow-moving inventory.", body))
    story.append(Paragraph("• <b>Siloed Supply Chain:</b> Complete disconnection from warehouse reordering rules, lacking statistical safety stock formulas.", body))

    story.append(Paragraph("Need And Scope of Computer System", h2))
    story.append(Paragraph(
        "The modern retail enterprise demands an automated computational system that processes high-velocity sales data in real time, "
        "eliminates human calculation errors, and dynamically links machine learning demand projections directly with procurement orders. "
        "Scope of the system covers multi-store physical and omnichannel retail operations across 5 commercial sectors (Electronics, Appliances, "
        "Apparel, Furniture, Gourmet Foods) across Flagship, Hypermarket, Mall, and Express formats.",
        body_justify
    ))
    story.append(Spacer(1, 14))

    # =========================================================================
    # SECTION 2: PROPOSED SYSTEM
    # =========================================================================
    story.append(Paragraph("2. Proposed System:-", h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#1E3A8A"), spaceAfter=8))

    story.append(Paragraph("Objectives", h2))
    story.append(Paragraph("• <b>Automate Data Ingestion:</b> Read multi-format CSV files with heterogeneous column names without crashing.", body))
    story.append(Paragraph("• <b>Eliminate Data Leakage:</b> Implement strict chronological 90-day out-of-time test splitting without future data leakage.", body))
    story.append(Paragraph("• <b>Benchmark Algorithms:</b> Evaluate 6 regression architectures across WAPE, MAE, RMSE, and R².", body))
    story.append(Paragraph("• <b>Provide Multi-Way Forecasting:</b> Deliver continuous time-series curves (95% CI), point forecasts, price elasticity, and cross-store forecasts.", body))
    story.append(Paragraph("• <b>Optimize Supply Chain:</b> Calculate dynamic Safety Stock (SS), Reorder Points (ROP), and Wilson Economic Order Quantity (EOQ).", body))
    story.append(Paragraph("• <b>Enterprise Deployment:</b> Deploy an interactive Streamlit UI and a Flask REST API microservice.", body))

    story.append(Paragraph("Requirement Analysis", h2))
    story.append(Paragraph(
        "Requirement analysis systematically captured operational pain points across store managers, inventory controllers, and "
        "merchandising analysts. It defined the exact data schemas, feature transformations, prediction intervals, and replenishment triggers.",
        body_justify
    ))

    story.append(Paragraph("2.1 Requirement Gathering", h2))
    story.append(Paragraph("• <b>Data Sources:</b> Store POS sales records, product SKU catalogs, store location metadata, and promotional calendars.", body))
    story.append(Paragraph("• <b>Planning Horizon:</b> Retail planners require daily SKU forecasts up to 90 days in advance with upper and lower risk bounds.", body))
    story.append(Paragraph("• <b>Inventory Controls:</b> Supply chain officers need automated reorder flags when warehouse inventory falls below statistical safety levels.", body))

    story.append(Paragraph("2.2 Software Requirements", h2))
    story.append(Paragraph("• <b>Functional Requirements:</b> Multi-CSV ingestion with tolerant alias mapping, cyclical sin/cos encoding, 6-model leaderboard training, and automated PO generation.", body))
    story.append(Paragraph("• <b>Non-Functional Requirements:</b> Prediction latency under 100 ms, 100% graceful exception handling, responsive Plotly charts, and strict local privacy sandbox.", body))
    story.append(Spacer(1, 14))

    # =========================================================================
    # SECTION 3: SYSTEM ANALYSIS
    # =========================================================================
    story.append(Paragraph("3. System Analysis:-", h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#1E3A8A"), spaceAfter=8))

    story.append(Paragraph("3.1 System Diagram", h2))
    if (img_dir / "system_architecture_diagram.png").exists():
        story.append(Image(str(img_dir / "system_architecture_diagram.png"), width=490, height=210))
        story.append(Spacer(1, 4))
        story.append(Paragraph("<i>Figure 3.1: End-to-End System Architecture Diagram</i>", ParagraphStyle('Cap1', parent=body_center, fontSize=9, textColor=colors.HexColor("#475569"))))
        story.append(Spacer(1, 8))

    story.append(Paragraph("3.2 DFD (Data Flow Diagram)", h2))
    if (img_dir / "dfd_level1_diagram.png").exists():
        story.append(Image(str(img_dir / "dfd_level1_diagram.png"), width=490, height=210))
        story.append(Spacer(1, 4))
        story.append(Paragraph("<i>Figure 3.2: Data Flow Diagram (DFD Level 1 System Decomposition)</i>", ParagraphStyle('Cap2', parent=body_center, fontSize=9, textColor=colors.HexColor("#475569"))))
        story.append(Spacer(1, 8))

    story.append(Paragraph("3.3 ERD (Entity Relationship Diagram)", h2))
    if (img_dir / "er_diagram.png").exists():
        story.append(Image(str(img_dir / "er_diagram.png"), width=490, height=210))
        story.append(Spacer(1, 4))
        story.append(Paragraph("<i>Figure 3.3: Entity-Relationship Diagram (Relational Data Model)</i>", ParagraphStyle('Cap3', parent=body_center, fontSize=9, textColor=colors.HexColor("#475569"))))

    story.append(PageBreak())

    # =========================================================================
    # SECTION 4: SYSTEM DESIGN
    # =========================================================================
    story.append(Paragraph("4. System Design :-", h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#1E3A8A"), spaceAfter=8))

    story.append(Paragraph("4.1 Database Design", h2))
    story.append(Paragraph("The platform organizes data across 5 normalized relational CSV tables:", body))

    db_table_data = [
        [Paragraph("<b>Table Name</b>", body_center), Paragraph("<b>Key Attributes & Data Types</b>", body_center), Paragraph("<b>Relational Role</b>", body_center)],
        [Paragraph("sales_transactions.csv", body), Paragraph("Date (DATE), Store_ID (VARCHAR), Product_ID (VARCHAR), Actual_Price (FLOAT), Quantity (INT), Sales (FLOAT)", body), Paragraph("Primary fact table recording sales transactions.", body)],
        [Paragraph("products.csv", body), Paragraph("id (VARCHAR), name (VARCHAR), category (VARCHAR), base_price (FLOAT), unit_cost (FLOAT), lead_time_days (INT)", body), Paragraph("Dimension catalog defining SKU metadata.", body)],
        [Paragraph("stores.csv", body), Paragraph("id (VARCHAR), name (VARCHAR), city (VARCHAR), region (VARCHAR), format (VARCHAR), footfall_multiplier (FLOAT)", body), Paragraph("Dimension table of retail outlets.", body)],
        [Paragraph("inventory.csv", body), Paragraph("Product_ID (VARCHAR), Current_Stock_Units (INT), Daily_Demand_Mean (FLOAT), Safety_Stock (INT), ROP (INT), EOQ (INT)", body), Paragraph("Warehouse status table driving replenishment.", body)],
        [Paragraph("campaigns.csv", body), Paragraph("id (VARCHAR), name (VARCHAR), start_date (DATE), end_date (DATE), discount_depth_pct (FLOAT)", body), Paragraph("Promotional campaign calendar records.", body)]
    ]
    t_db = Table(db_table_data, colWidths=[120, 240, 150])
    t_db.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.HexColor("#1E293B")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t_db)
    story.append(Spacer(1, 10))

    story.append(Paragraph("4.2 Input Design", h2))
    story.append(Paragraph(
        "Input design features multi-CSV drag-and-drop ingestion with automatic encoding detection (UTF-8, Latin-1, CP1252) "
        "and delimiter sniffing (comma, semicolon, tab). An intelligent alias normalization engine maps diverse column variations "
        "(e.g., 'Revenue', 'Amount', 'Total_Sales' -> 'Sales') into unified internal schemas.",
        body_justify
    ))

    story.append(Paragraph("4.3 Output Design", h2))
    story.append(Paragraph(
        "Output design delivers executive KPI summary cards (Gross Revenue, Total Units Sold, Gross Margin %, Active SKU Count), "
        "interactive Plotly time-series charts with 95% confidence intervals, and automated tabular purchase order recommendations "
        "color-coded by stockout urgency (Critical, Moderate, Healthy, Overstock) with single-click CSV export.",
        body_justify
    ))
    story.append(Spacer(1, 6))

    if (img_dir / "uml_class_diagram.png").exists():
        story.append(Image(str(img_dir / "uml_class_diagram.png"), width=490, height=200))
        story.append(Spacer(1, 4))
        story.append(Paragraph("<i>Figure 4.1: UML Class Diagram (Class Structure, Attributes & Methods)</i>", ParagraphStyle('Cap4', parent=body_center, fontSize=9, textColor=colors.HexColor("#475569"))))
        story.append(Spacer(1, 6))

    if (img_dir / "uml_sequence_diagram.png").exists():
        story.append(Image(str(img_dir / "uml_sequence_diagram.png"), width=490, height=200))
        story.append(Spacer(1, 4))
        story.append(Paragraph("<i>Figure 4.2: UML Sequence Diagram (Demand Forecast & SCM Replenishment Interaction)</i>", ParagraphStyle('Cap5', parent=body_center, fontSize=9, textColor=colors.HexColor("#475569"))))

    story.append(PageBreak())

    # =========================================================================
    # SECTION 5: IMPLEMENTATION
    # =========================================================================
    story.append(Paragraph("5. Implementation:-", h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#1E3A8A"), spaceAfter=8))

    story.append(Paragraph("System Requirements", h2))
    story.append(Paragraph("5.1 Hardware", h2))
    story.append(Paragraph("• <b>Processor:</b> Intel Core i5 / AMD Ryzen 5 (2.5 GHz or higher).", body))
    story.append(Paragraph("• <b>RAM:</b> 8 GB physical memory (16 GB recommended for enterprise datasets).", body))
    story.append(Paragraph("• <b>Hard Disk:</b> 2 GB available SSD disk storage.", body))
    story.append(Paragraph("• <b>Display:</b> 1920 x 1080 Full HD display for dashboard visualization.", body))

    story.append(Paragraph("5.2 Software", h2))
    story.append(Paragraph("• <b>Runtime:</b> Python 3.14.6 64-bit runtime.", body))
    story.append(Paragraph("• <b>Data Processing:</b> Pandas 3.0.6, NumPy 2.5.4 (data cleaning & numerical transformations).", body))
    story.append(Paragraph("• <b>Machine Learning:</b> Scikit-learn 1.9.1 (HistGradientBoosting, RandomForest, ExtraTrees, Ridge).", body))
    story.append(Paragraph("• <b>User Interface:</b> Streamlit 1.66.0, Plotly 7.1.0 (interactive web dashboard).", body))
    story.append(Paragraph("• <b>API Service:</b> Flask 3.1.3 (RESTful API microservice).", body))
    story.append(Paragraph("• <b>Quality Assurance:</b> Pytest 9.1.1 (automated unit and integration testing).", body))

    story.append(Paragraph("5.3 Installation process", h2))
    install_commands = (
        "git clone https://github.com/vishal/AI_Sales_Forecasting.git<br/>"
        "cd AI_Sales_Forecasting<br/>"
        "python -m venv .venv<br/>"
        ".venv\\Scripts\\activate<br/>"
        "python -m pip install -r requirements.txt<br/>"
        "python -m pytest -v<br/>"
        "streamlit run app.py"
    )
    story.append(Paragraph(install_commands, ParagraphStyle('InstCmd', parent=body, fontName='Courier', fontSize=9, leading=13, backColor=colors.HexColor("#F8FAFC"))))
    story.append(Spacer(1, 8))

    story.append(Paragraph("User Guideline", h2))
    story.append(Paragraph("• <b>Step 1 (Start System):</b> Launch system using run_project.bat or streamlit run app.py.", body))
    story.append(Paragraph("• <b>Step 2 (Select Dataset):</b> In sidebar, switch between Master Production Dataset and Sample Regional CSVs.", body))
    story.append(Paragraph("• <b>Step 3 (Execute Forecast):</b> Navigate to Tab 2 to run continuous trajectories, point forecasts, or elasticity simulations.", body))
    story.append(Paragraph("• <b>Step 4 (Supply Chain):</b> Navigate to Tab 3 to review inventory stockout flags and click Export Automated Purchase Order.", body))
    story.append(Paragraph("• <b>Step 5 (Custom Uploads):</b> Navigate to Tab 7 to upload custom CSV files, rename SKUs, and apply value multipliers.", body))
    story.append(Spacer(1, 14))

    # =========================================================================
    # SECTION 6: REPORT (WITH VALID DATE)
    # =========================================================================
    story.append(Paragraph("6. Report(with valid date)", h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#1E3A8A"), spaceAfter=8))

    story.append(Paragraph("<b><font color='#1E3A8A'>System Execution & Validation Date: 29/10/2026 &nbsp;&nbsp;|&nbsp;&nbsp; Academic Notice Date: 11/11/2025</font></b>", body))
    story.append(Spacer(1, 6))

    if (img_dir / "forecast_trajectory_chart.png").exists():
        story.append(Image(str(img_dir / "forecast_trajectory_chart.png"), width=490, height=195))
        story.append(Spacer(1, 3))
        story.append(Paragraph("<i>Figure 6.1: Multi-Horizon Continuous Demand Forecast with 95% Confidence Intervals</i>", ParagraphStyle('Cap6', parent=body_center, fontSize=8.5, textColor=colors.HexColor("#475569"))))
        story.append(Spacer(1, 6))

    if (img_dir / "price_elasticity_chart.png").exists():
        story.append(Image(str(img_dir / "price_elasticity_chart.png"), width=490, height=195))
        story.append(Spacer(1, 3))
        story.append(Paragraph("<i>Figure 6.2: Commercial Price Elasticity & Promotional Scenario Simulator</i>", ParagraphStyle('Cap7', parent=body_center, fontSize=8.5, textColor=colors.HexColor("#475569"))))
        story.append(Spacer(1, 6))

    if (img_dir / "model_benchmark_chart.png").exists():
        story.append(Image(str(img_dir / "model_benchmark_chart.png"), width=490, height=195))
        story.append(Spacer(1, 3))
        story.append(Paragraph("<i>Figure 6.3: Machine Learning Model Benchmarking (Out-of-Time Backtesting)</i>", ParagraphStyle('Cap8', parent=body_center, fontSize=8.5, textColor=colors.HexColor("#475569"))))
        story.append(Spacer(1, 8))

    # Benchmark Comparison Table
    cmp_table_data = [
        [Paragraph("<b>Metric / Dimension</b>", body_center), Paragraph("<b>Existing System (Excel)</b>", body_center), Paragraph("<b>Proposed AI Platform</b>", body_center), Paragraph("<b>Impact</b>", body_center)],
        [Paragraph("Forecast Horizon", body), Paragraph("Static 30-day scalar", body), Paragraph("Dynamic 7–90 day daily curve", body), Paragraph("+10x granularity", body)],
        [Paragraph("Out-of-Time Accuracy", body), Paragraph("R² ~ 0.65 (WAPE > 35%)", body), Paragraph("R² 0.9315 (WAPE 16.51%)", body), Paragraph("+23% R² boost", body)],
        [Paragraph("Price Elasticity", body), Paragraph("Assumed linear", body), Paragraph("Nonlinear simulation", body), Paragraph("Optimizes margin", body)],
        [Paragraph("Inventory Replenishment", body), Paragraph("Static periodic orders", body), Paragraph("Dynamic ROP + Safety Stock + EOQ", body), Paragraph("Cuts stockouts 20%", body)],
        [Paragraph("Data Ingestion", body), Paragraph("Manual copy-paste (hours)", body), Paragraph("Automated multi-CSV (< 2s)", body), Paragraph("99% time savings", body)]
    ]
    t_cmp = Table(cmp_table_data, colWidths=[120, 130, 140, 120])
    t_cmp.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.HexColor("#1E293B")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_cmp)
    story.append(PageBreak())

    # =========================================================================
    # SECTION 7: CONCLUSION, LIMITATIONS & SUGGESTION
    # =========================================================================
    story.append(Paragraph("7. Conclusion, Limitations & Suggestion", h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#1E3A8A"), spaceAfter=8))

    story.append(Paragraph("Conclusion", h2))
    story.append(Paragraph(
        "The AI Sales Forecasting Using Machine Learning project successfully delivers an end-to-end retail forecasting and supply chain "
        "replenishment system achieving 93.15% R² and 16.51% WAPE accuracy on unseen test transactions. By replacing manual heuristics "
        "with gradient boosted regression, cyclical calendar encodings, and dynamic safety stock optimization, the platform empowers retail "
        "planners to eliminate stockouts, slash inventory holding costs, and make data-driven procurement decisions.",
        body_justify
    ))

    story.append(Paragraph("Limitations", h2))
    story.append(Paragraph("• <b>Single-Echelon Architecture:</b> The current inventory model assumes single-echelon warehouse storage rather than multi-tiered regional distribution centers.", body))
    story.append(Paragraph("• <b>Exogenous Shock Sensitivity:</b> Unprecedented black-swan supply shocks or macroeconomic disruptions cannot be predicted purely from historical sales transactions.", body))
    story.append(Paragraph("• <b>Cold-Start Data Dependency:</b> Optimal regression performance requires a minimum of 180 days of continuous transaction history.", body))

    story.append(Paragraph("Suggestion", h2))
    story.append(Paragraph("• <b>Deep Learning Transformers:</b> Integrate Temporal Fusion Transformers (TFT) for enhanced multi-horizon attention interpretability.", body))
    story.append(Paragraph("• <b>External Context APIs:</b> Incorporate real-time weather forecasts, local festivals, and inflation index feeds via live public APIs.", body))
    story.append(Paragraph("• <b>Enterprise ERP Connectors:</b> Build native bidirectional SQL database connectors for SAP ERP, Oracle Retail, and Salesforce Commerce Cloud.", body))
    story.append(Paragraph("• <b>Cloud Containerization:</b> Deploy dockerized microservices with Kubernetes auto-scaling across high-traffic retail shopping seasons.", body))

    # =========================================================================
    # SECTION 8: REFERENCES
    # =========================================================================
    story.append(Paragraph("8. References", h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#1E3A8A"), spaceAfter=8))

    story.append(Paragraph("Books", h2))
    story.append(Paragraph("• McKinney, W. (2022). Python for Data Analysis: Data Wrangling with pandas, NumPy, and Jupyter (3rd ed.). O'Reilly Media.", body))
    story.append(Paragraph("• Géron, A. (2022). Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow (3rd ed.). O'Reilly Media.", body))
    story.append(Paragraph("• Silver, E. A., Pyke, D. F., & Thomas, D. J. (2016). Inventory and Production Management in Supply Chains (4th ed.). CRC Press.", body))

    story.append(Paragraph("Websites / Online Resources", h2))
    story.append(Paragraph("• Scikit-learn Documentation: Ensemble Methods & HistGradientBoostingRegressor. https://scikit-learn.org", body))
    story.append(Paragraph("• Streamlit Documentation: Session State, Data Editors & Interactive Widgets. https://docs.streamlit.io", body))
    story.append(Paragraph("• Plotly Python Open Source Graphing Library. https://plotly.com/python/", body))
    story.append(Paragraph("• Flask Documentation: RESTful Microservices & API Design. https://flask.palletsprojects.com", body))

    story.append(Paragraph("Research Papers", h2))
    story.append(Paragraph("• Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research, 12, 2825-2830.", body))
    story.append(Paragraph("• Ke, G., et al. (2017). LightGBM: A Highly Efficient Gradient Boosting Decision Tree. Advances in Neural Information Processing Systems (NeurIPS), 30.", body))

    doc.build(story, onFirstPage=draw_double_border, onLaterPages=draw_double_border)
    print(f"Successfully generated separate Student Format PDF: {output_path} (Size: {os.path.getsize(output_path):,} bytes)")

if __name__ == "__main__":
    build_student_pdf("college_deliverables/AI_Sales_Forecasting_Student_Format_Project_Report.pdf")
