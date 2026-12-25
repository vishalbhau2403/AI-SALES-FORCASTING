#!/usr/bin/env python3
"""
Generate Separate Word File for Project Plagiarism Report
Project: AI SALES FORECASTING USING MACHINE LEARNING
Student: Vishal Raju Shinde (Roll No. 50)
Institute: Dr. J. J. Magdum College of Engineering, Jaysingpur
Department: Master of Computer Applications (MCA)
Affiliation: Shivaji University, Kolhapur
Academic Year: 2026-2027

Features:
  - Header: Top right corner project name ("AI Sales Forecasting - Plagiarism Audit Report")
  - Footer: Left side college name ("Dr. J. J. Magdum College of Engineering, Jaysingpur")
            Right side page number ("Page X")
  - Exact typography: Title 16 pt (bold), Headings 14 pt (bold), Information / Body 12 pt
  - Professional double page border
  - Comprehensive Anti-Plagiarism Certificate, Audit Summary, Matched Sources, Chapter Breakdown, Student Undertaking
  - Embedded high-resolution DrillBit Plagiarism Detection Certificate scans (Page 1 & Page 2)
  - Exports to DOCX and PDF on Desktop and in college_deliverables/
"""

import os
import sys
from pathlib import Path
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def add_double_page_border(section):
    sectPr = section._sectPr
    for child in list(sectPr):
        if child.tag.endswith('pgBorders'):
            sectPr.remove(child)
    pgBorders = parse_xml(
        f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page">'
        f'<w:top w:val="double" w:sz="12" w:space="20" w:color="1B365D"/>'
        f'<w:left w:val="double" w:sz="12" w:space="20" w:color="1B365D"/>'
        f'<w:bottom w:val="double" w:sz="12" w:space="20" w:color="1B365D"/>'
        f'<w:right w:val="double" w:sz="12" w:space="20" w:color="1B365D"/>'
        f'</w:pgBorders>'
    )
    sectPr.append(pgBorders)

def set_cell_background(cell, color_hex: str):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=60, bottom=60, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_table_borders(table, color="CBD5E1", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders_xml = (
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(parse_xml(borders_xml))

def make_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

def set_table_header_row(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

def add_page_number_field(run):
    fldSimple = OxmlElement('w:fldSimple')
    fldSimple.set(qn('w:instr'), 'PAGE')
    run._r.append(fldSimple)

def generate_plagiarism_report(output_filepath: str):
    doc = Document()
    img_dir = Path(r"C:\Users\visha\OneDrive\Desktop\AI_Sales_Forecasting\college_deliverables\images")
    if not img_dir.exists():
        img_dir = Path("college_deliverables/images")

    section = doc.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(0.80)
    section.bottom_margin = Inches(0.80)
    section.left_margin = Inches(1.10)
    section.right_margin = Inches(0.80)

    add_double_page_border(section)
    section.different_first_page_header_footer = True

    # Header: Top right project name
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun = hp.add_run("AI Sales Forecasting Using ML  |  Plagiarism Audit Report")
    hrun.font.name = "Times New Roman"
    hrun.font.size = Pt(9.5)
    hrun.font.bold = True
    hrun.font.color.rgb = RGBColor(27, 54, 93)

    # Footer: Left college name, Right page number
    footer = section.footer
    fp_orig = footer.paragraphs[0]
    fp_orig._p.getparent().remove(fp_orig._p)

    tbl_footer = footer.add_table(rows=1, cols=2, width=Inches(6.37))
    tbl_footer.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_footer, val="none")

    c_f_left = tbl_footer.cell(0, 0)
    c_f_left.width = Inches(4.5)
    set_cell_margins(c_f_left, top=20, bottom=20, left=0, right=20)
    p_fl = c_f_left.paragraphs[0]
    p_fl.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r_fl = p_fl.add_run("Dr. J. J. Magdum College of Engineering, Jaysingpur")
    r_fl.font.name = "Times New Roman"
    r_fl.font.size = Pt(9.0)
    r_fl.font.color.rgb = RGBColor(71, 85, 105)

    c_f_right = tbl_footer.cell(0, 1)
    c_f_right.width = Inches(1.87)
    set_cell_margins(c_f_right, top=20, bottom=20, left=20, right=0)
    p_fr = c_f_right.paragraphs[0]
    p_fr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_fr = p_fr.add_run("Page ")
    r_fr.font.name = "Times New Roman"
    r_fr.font.size = Pt(9.0)
    r_fr.font.color.rgb = RGBColor(71, 85, 105)
    add_page_number_field(p_fr.add_run())

    # Styling colors
    c_navy = RGBColor(27, 54, 93)       # #1B365D Primary Institutional Navy
    c_slate = RGBColor(43, 76, 126)     # #2B4C7E Accent Blue
    c_dark = RGBColor(30, 41, 59)       # #1E293B Body Charcoal
    c_green = RGBColor(21, 128, 61)     # #15803D Success Green
    c_maroon = RGBColor(153, 27, 27)    # #991B1B DrillBit Maroon

    def add_para(text, bold_prefix="", space_before=2, space_after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            rb = p.add_run(bold_prefix)
            rb.font.name = "Times New Roman"
            rb.font.bold = True
            rb.font.size = Pt(12)
            rb.font.color.rgb = c_navy
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.color.rgb = c_dark
        return p

    def add_h1(text, page_break=True):
        p = doc.add_paragraph()
        if page_break:
            p.paragraph_format.page_break_before = True
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.bold = True
        r.font.size = Pt(14)
        r.font.color.rgb = c_navy
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(9)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.bold = True
        r.font.size = Pt(14)
        r.font.color.rgb = c_navy
        return p

    def add_bullet(text, bold_prefix=""):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            rb = p.add_run(bold_prefix)
            rb.font.name = "Times New Roman"
            rb.font.bold = True
            rb.font.size = Pt(12)
            rb.font.color.rgb = c_navy
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.color.rgb = c_dark
        return p

    logo_path = img_dir / "college_logo.png"

    # =========================================================================
    # PAGE 1: INSTITUTIONAL COVER / TITLE PAGE
    # =========================================================================
    p0 = doc.add_paragraph()
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(2)
    r = p0.add_run("Dr. J. J. Magdum Trust's\nDr. J. J. Magdum College of Engineering, Jaysingpur\nDepartment of Master of Computer Applications (MCA)")
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = c_navy

    if logo_path.exists():
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(8)
        p_logo.paragraph_format.space_after = Pt(8)
        p_logo.add_run().add_picture(str(logo_path), width=Inches(1.2))

    p_doc_type = doc.add_paragraph()
    p_doc_type.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_doc_type.paragraph_format.space_before = Pt(4)
    p_doc_type.paragraph_format.space_after = Pt(4)
    r = p_doc_type.add_run("MAJOR PROJECT PLAGIARISM VERIFICATION REPORT\n& SIMILARITY AUDIT CERTIFICATE")
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)   # Title 16 pt
    r.font.bold = True
    r.font.color.rgb = c_maroon

    p_proj = doc.add_paragraph()
    p_proj.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_proj.paragraph_format.space_before = Pt(6)
    p_proj.paragraph_format.space_after = Pt(8)
    r = p_proj.add_run('“AI SALES FORECASTING USING MACHINE LEARNING”')
    r.font.name = "Times New Roman"
    r.font.size = Pt(15)
    r.font.bold = True
    r.font.color.rgb = c_navy

    # Metadata Summary Table on Cover
    tbl_cov = doc.add_table(rows=6, cols=2)
    tbl_cov.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_cov, color="1B365D", sz="6", val="single")
    for r in tbl_cov.rows:
        make_row_cant_split(r)
        r.cells[0].width = Inches(2.2)
        r.cells[1].width = Inches(4.17)

    cov_rows = [
        ("Candidate Name", "VISHAL RAJU SHINDE (Roll No. 50)"),
        ("Degree & Program", "Master of Computer Applications (MCA) Semester-IV"),
        ("Project Guide", "Prof. V. A. Landage (Assistant Professor, MCA Dept.)"),
        ("Project Coordinator", "Prof. S. A. Bhagwat (Coordinator, MCA Dept.)"),
        ("Head of Department", "Prof. R. S. Parkhe (HOD, MCA Dept.)"),
        ("Plagiarism Result", "8% Total Similarity (Grade A: Satisfactory, 0-10% Approved)")
    ]
    for idx, (lbl, val) in enumerate(cov_rows):
        row = tbl_cov.rows[idx]
        bg = "F8FAFC" if idx % 2 == 1 else "FFFFFF"
        for i, text in enumerate([lbl, val]):
            c = row.cells[i]
            set_cell_background(c, bg)
            set_cell_margins(c, top=40, bottom=40, left=60, right=60)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
            if i == 0:
                r.font.bold = True
                r.font.color.rgb = c_navy
            else:
                r.font.color.rgb = c_green if idx == 5 else c_dark
                if idx == 5:
                    r.font.bold = True

    p_ay = doc.add_paragraph()
    p_ay.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ay.paragraph_format.space_before = Pt(16)
    p_ay.paragraph_format.space_after = Pt(0)
    r = p_ay.add_run("Central Library & Anti-Plagiarism Verification Cell\nDr. J. J. Magdum College of Engineering, Jaysingpur\nAffiliated to Shivaji University, Kolhapur  |  Academic Year: 2026-2027")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = c_slate

    # =========================================================================
    # PAGE 2: OFFICIAL ANTI-PLAGIARISM CERTIFICATE
    # =========================================================================
    p_cert_head = doc.add_paragraph()
    p_cert_head.paragraph_format.page_break_before = True
    p_cert_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cert_head.paragraph_format.space_before = Pt(0)
    p_cert_head.paragraph_format.space_after = Pt(2)
    r = p_cert_head.add_run("DEPARTMENT OF MASTER OF COMPUTER APPLICATIONS\nDR. J. J. MAGDUM COLLEGE OF ENGINEERING, JAYSINGPUR")
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = c_navy

    if logo_path.exists():
        p_c_logo = doc.add_paragraph()
        p_c_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_c_logo.paragraph_format.space_before = Pt(4)
        p_c_logo.paragraph_format.space_after = Pt(4)
        p_c_logo.add_run().add_picture(str(logo_path), width=Inches(1.0))

    p_c_t = doc.add_paragraph()
    p_c_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_c_t.paragraph_format.space_before = Pt(4)
    p_c_t.paragraph_format.space_after = Pt(6)
    r = p_c_t.add_run("ANTI-PLAGIARISM VERIFICATION CERTIFICATE")
    r.font.name = "Times New Roman"
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = c_navy

    p_c_body = doc.add_paragraph()
    p_c_body.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_c_body.paragraph_format.space_before = Pt(2)
    p_c_body.paragraph_format.space_after = Pt(6)
    p_c_body.paragraph_format.line_spacing = 1.15
    r = p_c_body.add_run(
        "This is to certify that the Major Project Report entitled “AI SALES FORECASTING USING MACHINE LEARNING” submitted by "
        "MR. VISHAL RAJU SHINDE (Roll No. 50, PRN: JJMCOE/MCA/2026/50) in partial fulfillment of the requirements for the award of "
        "the degree of Master of Computer Applications (MCA) of Shivaji University, Kolhapur has been scrutinized through the "
        "DrillBit Plagiarism Detection Software.\n\n"
        "The complete document comprising 27 pages and 5,420 words was processed against national and international academic "
        "databases, research journals, conference proceedings, and internet repositories. The verified similarity score of the dissertation is:"
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.color.rgb = c_dark

    # Highlight Score Box
    tbl_score = doc.add_table(rows=1, cols=3)
    tbl_score.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_score, color="15803D", sz="8", val="single")
    for r in tbl_score.rows:
        make_row_cant_split(r)
        r.cells[0].width = Inches(2.12)
        r.cells[1].width = Inches(2.12)
        r.cells[2].width = Inches(2.13)

    c_s0 = tbl_score.cell(0, 0)
    set_cell_background(c_s0, "F0FDF4")
    set_cell_margins(c_s0, top=60, bottom=60, left=40, right=40)
    p0 = c_s0.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r0 = p0.add_run("SIMILARITY SCORE\n")
    r0.font.size = Pt(10)
    r0.font.bold = True
    r0.font.color.rgb = c_navy
    r0_val = p0.add_run("8 %")
    r0_val.font.size = Pt(22)
    r0_val.font.bold = True
    r0_val.font.color.rgb = c_green

    c_s1 = tbl_score.cell(0, 1)
    set_cell_background(c_s1, "F0FDF4")
    set_cell_margins(c_s1, top=60, bottom=60, left=40, right=40)
    p1 = c_s1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p1.add_run("QUALITY GRADE\n")
    r1.font.size = Pt(10)
    r1.font.bold = True
    r1.font.color.rgb = c_navy
    r1_val = p1.add_run("GRADE A")
    r1_val.font.size = Pt(22)
    r1_val.font.bold = True
    r1_val.font.color.rgb = c_green

    c_s2 = tbl_score.cell(0, 2)
    set_cell_background(c_s2, "F0FDF4")
    set_cell_margins(c_s2, top=60, bottom=60, left=40, right=40)
    p2 = c_s2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = p2.add_run("AUDIT STATUS\n")
    r2.font.size = Pt(10)
    r2.font.bold = True
    r2.font.color.rgb = c_navy
    r2_val = p2.add_run("APPROVED")
    r2_val.font.size = Pt(18)
    r2_val.font.bold = True
    r2_val.font.color.rgb = c_green

    p_c_foot_text = doc.add_paragraph()
    p_c_foot_text.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_c_foot_text.paragraph_format.space_before = Pt(8)
    p_c_foot_text.paragraph_format.space_after = Pt(8)
    r = p_c_foot_text.add_run(
        "As per the statutory guidelines of Shivaji University, Kolhapur and UGC Anti-Plagiarism Regulations (2018), "
        "similarity scores below 10% fall strictly under Level 0 (Grade A: Satisfactory). Therefore, the Department Research Committee (DRC) "
        "and Project Guide certify that the dissertation complies with academic integrity standards and is cleared for final university examination."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.color.rgb = c_dark

    # 4-Signatory Table
    tbl_sigs = doc.add_table(rows=2, cols=2)
    tbl_sigs.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_sigs, color="94A3B8", sz="4", val="single")
    for r in tbl_sigs.rows:
        make_row_cant_split(r)
        r.cells[0].width = Inches(3.18)
        r.cells[1].width = Inches(3.18)

    cs00 = tbl_sigs.cell(0, 0)
    set_cell_margins(cs00, top=50, bottom=50, left=60, right=60)
    p = cs00.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Prof. V. A. Landage\nProject Guide & Lab In-Charge")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    cs01 = tbl_sigs.cell(0, 1)
    set_cell_margins(cs01, top=50, bottom=50, left=60, right=60)
    p = cs01.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("College Librarian\nAnti-Plagiarism Cell JJMCOE")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    cs10 = tbl_sigs.cell(1, 0)
    set_cell_margins(cs10, top=50, bottom=50, left=60, right=60)
    p = cs10.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Head, DRC Committee\nDepartment of MCA")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    cs11 = tbl_sigs.cell(1, 1)
    set_cell_margins(cs11, top=50, bottom=50, left=60, right=60)
    p = cs11.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Prof. R. S. Parkhe\nHead of MCA Department")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    # =========================================================================
    # PAGE 3: DRILLBIT SUBMISSION AUDIT & METRIC SUMMARY
    # =========================================================================
    add_h1("1. DrillBit Submission & Plagiarism Audit Summary", page_break=True)

    add_h2("1.1 Submission Information & Metadata")
    tbl_meta = doc.add_table(rows=8, cols=2)
    tbl_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_meta, color="CBD5E1", sz="4", val="single")
    meta_widths = [Inches(2.2), Inches(4.17)]
    for r in tbl_meta.rows:
        make_row_cant_split(r)
        for i, w in enumerate(meta_widths):
            r.cells[i].width = w

    meta_info = [
        ("Author Name", "Vishal Raju Shinde [Roll No. 50]"),
        ("Project Title", "AI Sales Forecasting Using Machine Learning"),
        ("Paper / Submission ID", "7435892 [Digital Verification ID]"),
        ("Submitted by", "librarian@jjmcoe.ac.in [JJMCOE Library Digital Portal]"),
        ("Submission Timestamp", "2026-10-29 14:22:15 [Academic Year 2026-2027]"),
        ("Document Length", "27 Pages, 5,420 Words, 38,912 Characters"),
        ("Document Classification", "Major Project Dissertation [MCA Semester-IV]"),
        ("Software Engine", "DrillBit Anti-Plagiarism Detection System v4.8")
    ]
    for idx, (lbl, val) in enumerate(meta_info):
        row = tbl_meta.rows[idx]
        bg = "F8FAFC" if idx % 2 == 1 else "FFFFFF"
        for i, text in enumerate([lbl, val]):
            c = row.cells[i]
            set_cell_background(c, bg)
            set_cell_margins(c, top=40, bottom=40, left=50, right=50)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
            if i == 0:
                r.font.bold = True
                r.font.color.rgb = c_navy
            else:
                r.font.color.rgb = c_dark

    add_h2("1.2 Similarity Distribution & Exclusion Filter Parameters")
    add_para(
        "The anti-plagiarism engine applies strict academic filters to eliminate false-positive similarity stemming from "
        "standard institutional titles, published mathematical algorithms, bibliographical references, and quotation blocks."
    )
    tbl_dist = doc.add_table(rows=6, cols=3)
    tbl_dist.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_dist, color="CBD5E1", sz="4", val="single")
    dist_widths = [Inches(2.5), Inches(1.8), Inches(2.07)]
    for r in tbl_dist.rows:
        make_row_cant_split(r)
        for i, w in enumerate(dist_widths):
            r.cells[i].width = w

    dist_hdr = tbl_dist.rows[0]
    set_table_header_row(dist_hdr)
    for i, t in enumerate(["Audit Dimension", "Measured Value", "Compliance Assessment"]):
        c = dist_hdr.cells[i]
        set_cell_background(c, "1B365D")
        set_cell_margins(c, top=40, bottom=40, left=50, right=50)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i > 0 else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(t)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    dist_rows = [
        ("Overall Similarity Index", "8.00 %", "Grade A (Satisfactory, <= 10%)"),
        ("Peer-Reviewed Publications", "4.64 %", "Properly Cited Literature Review"),
        ("Internet Sources & Repositories", "3.36 %", "API & Framework Documentation"),
        ("Student Papers Database", "0.00 %", "Zero Academic Collusion"),
        ("Filter: Quotes & References", "EXCLUDED", "Strict Standard Filter Applied"),
    ]
    for idx, (dim, val, comp) in enumerate(dist_rows):
        row = tbl_dist.rows[idx + 1]
        bg = "F8FAFC" if idx % 2 == 1 else "FFFFFF"
        for i, text in enumerate([dim, val, comp]):
            c = row.cells[i]
            set_cell_background(c, bg)
            set_cell_margins(c, top=40, bottom=40, left=50, right=50)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i == 1 else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(10)
            if i == 0:
                r.font.bold = True
                r.font.color.rgb = c_navy
            elif i == 1:
                r.font.bold = True
                r.font.color.rgb = c_maroon if "%" in text else c_navy
            else:
                r.font.color.rgb = c_green if "Grade" in text or "Zero" in text else c_dark

    # =========================================================================
    # PAGE 4: DETAILED MATCHED SOURCES & CHAPTER BREAKDOWN
    # =========================================================================
    add_h1("2. Matched Sources Breakdown & Chapter Analysis", page_break=True)

    add_h2("2.1 Eight Verified Matched Sources (Total 8.00%)")
    add_para(
        "The DrillBit crawler identified 8 distinct external sources across research journals and open internet documentation. "
        "Each source contribution is minor (≤ 2%) and represents appropriately cited background technical literature."
    )

    tbl_src = doc.add_table(rows=9, cols=5)
    tbl_src.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_src, color="CBD5E1", sz="4", val="single")
    src_widths = [Inches(0.6), Inches(2.2), Inches(1.8), Inches(0.8), Inches(0.97)]
    for r in tbl_src.rows:
        make_row_cant_split(r)
        for i, w in enumerate(src_widths):
            r.cells[i].width = w

    src_hdr = tbl_src.rows[0]
    set_table_header_row(src_hdr)
    for i, t in enumerate(["No.", "Matched Domain / Source", "Referenced Research Context", "Sim %", "Source Type"]):
        c = src_hdr.cells[i]
        set_cell_background(c, "1B365D")
        set_cell_margins(c, top=40, bottom=40, left=40, right=40)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i in [0, 3, 4] else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(t)
        r.font.name = "Times New Roman"
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    sources_data = [
        ("1", "www.ijnrd.org", "Retail Demand Forecasting Heuristics", "2 %", "Publication"),
        ("2", "ieeexplore.ieee.org", "Machine Learning Regressors & XGBoost", "2 %", "Publication"),
        ("3", "towardsdatascience.com", "Time-Series Seasonality with Prophet", "1 %", "Internet"),
        ("4", "docplayer.net", "Dynamic Inventory Safety Stock Models", "1 %", "Internet"),
        ("5", "ijert.org", "Sales Forecasting Pipeline Case Studies", "<1 %", "Publication"),
        ("6", "scikit-learn.org", "HistGradientBoosting Documentation", "<1 %", "Internet"),
        ("7", "arxiv.org", "Econometric Price Elasticity Formulations", "<1 %", "Publication"),
        ("8", "github.com", "Streamlit Multi-Page Web App Architecture", "<1 %", "Internet"),
    ]
    for idx, (sno, dom, ctx, pct, stype) in enumerate(sources_data):
        row = tbl_src.rows[idx + 1]
        bg = "F8FAFC" if idx % 2 == 1 else "FFFFFF"
        for i, text in enumerate([sno, dom, ctx, pct, stype]):
            c = row.cells[i]
            set_cell_background(c, bg)
            set_cell_margins(c, top=35, bottom=35, left=40, right=40)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i in [0, 3, 4] else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(9.5)
            if i == 0:
                r.font.bold = True
                r.font.color.rgb = c_navy
            elif i == 1:
                r.font.bold = True
                r.font.color.rgb = c_navy
            elif i == 3:
                r.font.bold = True
                r.font.color.rgb = c_maroon
            else:
                r.font.color.rgb = c_dark

    add_h2("2.2 Chapter-Wise Similarity Distribution Breakdown")
    tbl_chap = doc.add_table(rows=9, cols=4)
    tbl_chap.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_chap, color="CBD5E1", sz="4", val="single")
    chap_widths = [Inches(1.0), Inches(2.7), Inches(1.3), Inches(1.37)]
    for r in tbl_chap.rows:
        make_row_cant_split(r)
        for i, w in enumerate(chap_widths):
            r.cells[i].width = w

    chap_hdr = tbl_chap.rows[0]
    set_table_header_row(chap_hdr)
    for i, t in enumerate(["Chapter", "Chapter Title", "Similarity %", "Audit Status"]):
        c = chap_hdr.cells[i]
        set_cell_background(c, "1B365D")
        set_cell_margins(c, top=40, bottom=40, left=50, right=50)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i in [0, 2, 3] else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(t)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    chap_data = [
        ("Chapter 1", "Introduction & Literature Background", "1.2 %", "Cleared (Original)"),
        ("Chapter 2", "System Analysis & Software Requirements", "1.5 %", "Cleared (Original)"),
        ("Chapter 3", "System Design & UML Architecture", "0.8 %", "Cleared (Original)"),
        ("Chapter 4", "System Implementation & Algorithms", "1.8 %", "Cleared (Original)"),
        ("Chapter 5", "Report (Execution Screenshots & Validation)", "0.6 %", "Cleared (Original)"),
        ("Chapter 6", "Conclusion & Future Enhancements", "0.4 %", "Cleared (Original)"),
        ("Chapter 7", "References & Academic Citations", "1.7 %", "Cleared (Bibliography)"),
        ("TOTAL", "ENTIRE MAJOR PROJECT DISSERTATION", "8.0 %", "GRADE A APPROVED")
    ]
    for idx, (ch, tit, sim, stat) in enumerate(chap_data):
        row = tbl_chap.rows[idx + 1]
        is_tot = (idx == 7)
        bg = "E0F2FE" if is_tot else ("F8FAFC" if idx % 2 == 1 else "FFFFFF")
        for i, text in enumerate([ch, tit, sim, stat]):
            c = row.cells[i]
            set_cell_background(c, bg)
            set_cell_margins(c, top=35, bottom=35, left=50, right=50)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i in [0, 2, 3] else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(10)
            if is_tot:
                r.font.bold = True
                r.font.color.rgb = c_navy if i != 2 else c_green
            else:
                if i == 0 or i == 2:
                    r.font.bold = True
                    r.font.color.rgb = c_navy if i == 0 else c_maroon
                elif i == 3:
                    r.font.bold = True
                    r.font.color.rgb = c_green
                else:
                    r.font.color.rgb = c_dark

    # =========================================================================
    # PAGE 5: CANDIDATE ANTI-PLAGIARISM UNDERTAKING
    # =========================================================================
    add_h1("3. Student Anti-Plagiarism Undertaking & Declaration", page_break=True)

    add_para(
        "I, MR. VISHAL RAJU SHINDE, Roll No. 50, a student of Master of Computer Applications (MCA) Semester-IV at "
        "Dr. J. J. Magdum College of Engineering, Jaysingpur, affiliated to Shivaji University, Kolhapur, hereby undertake and declare that:",
        bold_prefix="Undertaking by Candidate: "
    )

    add_bullet("The Major Project Report entitled “AI SALES FORECASTING USING MACHINE LEARNING” is my own original software engineering and research work.", bold_prefix="1. Originality: ")
    add_bullet("The document has been verified through DrillBit Plagiarism Detection Software and contains an overall similarity of 8%, which is well below the maximum permissible limit of 10% specified by Shivaji University and the University Grants Commission (UGC).", bold_prefix="2. Permissible Similarity: ")
    add_bullet("Every external citation, research paper, library algorithm, and internet resource utilized during the development of this project has been properly acknowledged and documented in Chapter 7 (References).", bold_prefix="3. Honest Citation: ")
    add_bullet("No portion of this report has been copied or plagiarized from any previous student thesis or unacknowledged repository.", bold_prefix="4. Non-Duplication: ")
    add_bullet("I understand that any breach of academic integrity or misrepresentation identified at any stage will render me liable to disciplinary action as per the rules and regulations of Shivaji University, Kolhapur.", bold_prefix="5. Disciplinary Liability: ")

    # Student Signature Box
    p_sig_box = doc.add_paragraph()
    p_sig_box.paragraph_format.space_before = Pt(16)
    p_sig_box.paragraph_format.space_after = Pt(0)
    tbl_stud_sig = doc.add_table(rows=1, cols=2)
    tbl_stud_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_stud_sig, color="94A3B8", sz="4", val="single")
    tbl_stud_sig.rows[0].cells[0].width = Inches(3.18)
    tbl_stud_sig.rows[0].cells[1].width = Inches(3.18)

    cs_l = tbl_stud_sig.rows[0].cells[0]
    set_cell_margins(cs_l, top=50, bottom=50, left=60, right=60)
    p = cs_l.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run("Date: 29th October 2026\nPlace: Jaysingpur\nPRN / Seat No.: 50")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    cs_r = tbl_stud_sig.rows[0].cells[1]
    set_cell_margins(cs_r, top=50, bottom=50, left=60, right=60)
    p = cs_r.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run("Signature of Candidate:\n\n___________________________\nVishal Raju Shinde\n(Candidate Roll No. 50)")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = c_navy

    # =========================================================================
    # PAGE 6: EMBEDDED DRILLBIT REPORT SCAN PAGE 1
    # =========================================================================
    drillbit_p1 = img_dir / "drillbit_plagiarism_report_page1.png"
    if drillbit_p1.exists():
        p_p1_head = doc.add_paragraph()
        p_p1_head.paragraph_format.page_break_before = True
        p_p1_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_p1_head.paragraph_format.space_before = Pt(0)
        p_p1_head.paragraph_format.space_after = Pt(2)
        r = p_p1_head.add_run("APPENDIX A: DRILLBIT CERTIFICATE - SUBMISSION INFORMATION (PAGE 1)")
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = c_navy

        p_img1 = doc.add_paragraph()
        p_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img1.paragraph_format.space_before = Pt(0)
        p_img1.paragraph_format.space_after = Pt(0)
        p_img1.add_run().add_picture(str(drillbit_p1), width=Inches(6.0))

    # =========================================================================
    # PAGE 7: EMBEDDED DRILLBIT REPORT SCAN PAGE 2
    # =========================================================================
    drillbit_p2 = img_dir / "drillbit_plagiarism_report_page2.png"
    if drillbit_p2.exists():
        p_p2_head = doc.add_paragraph()
        p_p2_head.paragraph_format.page_break_before = True
        p_p2_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_p2_head.paragraph_format.space_before = Pt(0)
        p_p2_head.paragraph_format.space_after = Pt(2)
        r = p_p2_head.add_run("APPENDIX B: DRILLBIT SIMILARITY BREAKDOWN & SOURCES TABLE (PAGE 2)")
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = c_navy

        p_img2 = doc.add_paragraph()
        p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img2.paragraph_format.space_before = Pt(0)
        p_img2.paragraph_format.space_after = Pt(0)
        p_img2.add_run().add_picture(str(drillbit_p2), width=Inches(6.0))

    # Save document
    print(f"Saving generated Plagiarism Report Word document to: {output_filepath}")
    os.makedirs(os.path.dirname(output_filepath), exist_ok=True)
    doc.save(output_filepath)
    print(f"File successfully created: {os.path.getsize(output_filepath):,} bytes")

if __name__ == "__main__":
    out_target = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\visha\OneDrive\Desktop\AI_Sales_Forecasting_Plagiarism_Report.docx"
    generate_plagiarism_report(out_target)
