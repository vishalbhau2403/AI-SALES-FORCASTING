#!/usr/bin/env python3
"""
Master Build Script: AI Sales Forecasting and Supply Chain Management
MCA Project Documentation Generator (.docx)

Author: Vishal Raju Shinde (Roll No. 50)
Degree: Master of Computer Applications (MCA)
Institute: Dr. J. J. Magdum College of Engineering, Jaysingpur
Academic Year: 2026-2027
"""

import os
import sys
import shutil
from pathlib import Path
import docx
from docx import Document

# Add parent directory to path to ensure imports resolve
sys.path.insert(0, str(Path(__file__).resolve().parent))

from builder.styles import setup_document_geometry_and_styles
from builder.front_matter import build_front_matter
from builder.chapters_1_to_5 import build_chapters_1_to_5
from builder.chapters_6_to_10 import build_chapters_6_to_10
from builder.chapters_11_to_15 import build_chapters_11_to_15
from builder.chapters_16_to_20 import build_chapters_16_to_20
from builder.chapters_21_to_25 import build_chapters_21_to_25

def main():
    print("=" * 70)
    print("🚀 GENERATING COMPLETE MCA PROJECT DOCUMENTATION WORD FILE (.docx)")
    print("=" * 70)
    
    base_dir = Path(__file__).resolve().parent
    img_dir = base_dir / "college_deliverables" / "images"
    
    if not img_dir.exists():
        print(f"⚠️ Warning: Image directory not found at {img_dir}. Checking alternative paths...")
        if (base_dir / "images").exists():
            img_dir = base_dir / "images"
            
    print(f"📁 Image Directory: {img_dir}")
    print(f"📊 Verifying Diagram & Screenshot Assets:")
    required_images = [
        "college_logo.png",
        "system_architecture_diagram.png",
        "use_case_diagram.png",
        "dfd_level0_diagram.png",
        "dfd_level1_diagram.png",
        "er_diagram_new.png",
        "uml_class_diagram.png",
        "uml_activity_diagram.png",
        "uml_sequence_diagram.png",
        "ui_screenshot_tab1_executive_kpi.png",
        "forecast_trajectory_chart.png",
        "ui_screenshot_tab2_demand_forecaster.png",
        "ui_screenshot_tab3_supply_chain.png",
        "inventory_abc_chart.png",
        "ui_screenshot_tab4_price_elasticity.png",
        "price_elasticity_chart.png",
        "ui_screenshot_tab5_mlops_leaderboard.png",
        "model_benchmark_chart.png",
        "ui_screenshot_tab6_master_data_hub.png",
        "ui_screenshot_tab7_multi_csv_directory.png"
    ]
    for img_name in required_images:
        p = img_dir / img_name
        status = "✅ Found" if p.exists() else "❌ Missing"
        print(f"   - {img_name:<42} : {status}")

    # 1. Initialize Document
    doc = Document()
    
    # 2. Setup Geometry & Typography (A4, 1.25" Left Binding, Times New Roman, 1.5 Spacing, Justified)
    print("\n[1/6] Configuring Document Typography & Page Geometry...")
    setup_document_geometry_and_styles(doc)
    
    # 3. Build Preliminary Pages (Cover, Certificate, DRC, Declaration, Ack, Abstract, TOC, Figures, Tables)
    print("[2/6] Building Preliminary Front Matter Pages...")
    build_front_matter(doc, img_dir)
    
    # 4. Build Chapters 1 to 5 (Intro, Problem, Objectives, Existing System, Proposed System)
    print("[3/6] Building Chapters 1 to 5...")
    build_chapters_1_to_5(doc)
    
    # 5. Build Chapters 6 to 10 (Literature Review, SRS & Requirements, Architecture, Design, Use Case)
    print("[4/6] Building Chapters 6 to 10...")
    build_chapters_6_to_10(doc, img_dir)
    
    # 6. Build Chapters 11 to 15 (DFD Level 0 & 1, ERD, Class Diagram, Activity Diagram, Sequence Diagram)
    print("[5/6] Building Chapters 11 to 15...")
    build_chapters_11_to_15(doc, img_dir)
    
    # 7. Build Chapters 16 to 20 (Database Design, Modules, Implementation & Code, Algorithms, Testing)
    print("[6/7] Building Chapters 16 to 20...")
    build_chapters_16_to_20(doc)
    
    # 8. Build Chapters 21 to 25 & Appendices (Screenshots & Outputs, Advantages/Limitations, Future Scope, Conclusion, References, Appendices A-C)
    print("[7/7] Building Chapters 21 to 25 and Appendices...")
    build_chapters_21_to_25(doc, img_dir)
    
    # Save Output
    output_filename = "AI_Sales_Forecasting_and_Supply_Chain_Management_MCA_Documentation.docx"
    output_path = base_dir / output_filename
    print(f"\n💾 Saving Document to: {output_path}")
    doc.save(str(output_path))
    
    # Also save a copy inside college_deliverables
    deliverables_copy = base_dir / "college_deliverables" / output_filename
    shutil.copy2(str(output_path), str(deliverables_copy))
    print(f"📋 Backup Copy Saved to: {deliverables_copy}")
    
    # File statistics
    size_mb = output_path.stat().st_size / (1024 * 1024)
    para_count = len(doc.paragraphs)
    table_count = len(doc.tables)
    print(f"\n🎉 SUCCESS: Project Documentation generated perfectly!")
    print(f"   • File Name: {output_filename}")
    print(f"   • File Size: {size_mb:.2f} MB")
    print(f"   • Paragraphs: {para_count}")
    print(f"   • Structured Tables: {table_count}")
    print(f"   • All 25 Chapters + Front Matter + Appendices included.")
    print("=" * 70)

if __name__ == "__main__":
    main()
