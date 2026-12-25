#!/usr/bin/env python3
"""
Generate All College Major Project UML and Flow Diagrams
for AI Sales Forecasting Using Machine Learning.
Produces high-resolution, perfectly-spaced diagrams matching IEEE/UML standard notation:
  1. use_case_diagram.png
  2. dfd_level0_diagram.png
  3. dfd_level1_diagram.png
  4. er_diagram_new.png
  5. system_architecture_diagram.png
  6. uml_class_diagram.png
  7. uml_sequence_diagram.png
  8. uml_activity_diagram.png
"""

import os
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT_DIR = Path(r"C:\Users\visha\OneDrive\Desktop\AI_Sales_Forecasting\college_deliverables\images")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Common styling constants
FONT_FAMILY = 'sans-serif'
COLOR_BG = '#F8FAFC'
COLOR_TEXT_MAIN = '#0F172A'
COLOR_TEXT_MUTED = '#475569'

# =============================================================================
# 1. USE CASE DIAGRAM (Standard UML with Actor Stick Figures & System Boundary)
# =============================================================================
def generate_use_case_diagram():
    fig, ax = plt.subplots(figsize=(16, 11), dpi=300)
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 11)
    ax.axis('off')
    fig.patch.set_facecolor(COLOR_BG)

    # Title
    ax.text(8.0, 10.6, 'UML Use Case Diagram', ha='center', va='center',
            fontsize=20, fontweight='bold', color=COLOR_TEXT_MAIN, fontfamily=FONT_FAMILY)
    ax.text(8.0, 10.25, 'System Boundary: AI Sales Demand Forecasting & Inventory Optimization Platform',
            ha='center', va='center', fontsize=12, color=COLOR_TEXT_MUTED, fontfamily=FONT_FAMILY)

    # System Boundary Box
    sb_x, sb_y, sb_w, sb_h = 4.2, 0.6, 8.4, 9.3
    sb_shadow = patches.FancyBboxPatch((sb_x + 0.06, sb_y - 0.06), sb_w, sb_h,
                                        boxstyle='round,pad=0.1,rounding_size=0.15',
                                        facecolor='#CBD5E1', edgecolor='none', zorder=1)
    ax.add_patch(sb_shadow)
    sb_box = patches.FancyBboxPatch((sb_x, sb_y), sb_w, sb_h,
                                    boxstyle='round,pad=0.1,rounding_size=0.15',
                                    facecolor='#FFFFFF', edgecolor='#1E3A8A', linewidth=2, zorder=2)
    ax.add_patch(sb_box)
    ax.text(sb_x + sb_w/2, sb_y + sb_h - 0.35, 'System Boundary: AI Sales Forecasting Engine',
            ha='center', va='center', fontsize=12, fontweight='bold', color='#1E3A8A', zorder=3)

    # Helper: Draw Actor Stick Figure
    def draw_actor(x, y, name, role_color='#1E40AF'):
        # Head
        circle = patches.Circle((x, y + 0.6), radius=0.22, facecolor='#DBEAFE', edgecolor=role_color, lw=2, zorder=5)
        ax.add_patch(circle)
        # Body
        ax.plot([x, x], [y + 0.38, y - 0.15], color=role_color, lw=2, zorder=5)
        # Arms
        ax.plot([x - 0.35, x + 0.35], [y + 0.22, y + 0.22], color=role_color, lw=2, zorder=5)
        # Left Leg
        ax.plot([x, x - 0.28], [y - 0.15, y - 0.65], color=role_color, lw=2, zorder=5)
        # Right Leg
        ax.plot([x, x + 0.28], [y - 0.15, y - 0.65], color=role_color, lw=2, zorder=5)
        # Label
        for idx, line in enumerate(name.split('\n')):
            ax.text(x, y - 0.85 - (idx * 0.24), line, ha='center', va='center',
                    fontsize=10, fontweight='bold', color='#1E293B', zorder=5)

    # Left Actors
    draw_actor(1.8, 8.2, "Retail Store\nManager", role_color='#1E40AF')
    draw_actor(1.8, 5.0, "Supply Chain &\nInventory Officer", role_color='#B45309')
    draw_actor(1.8, 1.8, "Business &\nPricing Analyst", role_color='#065F46')

    # Right Actor
    draw_actor(14.2, 5.0, "System Admin &\nML Engineer", role_color='#6D28D9')

    # Use Cases (Ellipses) inside boundary
    use_cases = [
        # (id, cx, cy, title, color, fill)
        (0, 8.4, 9.0, "UC1: Ingest & Standardize Multi-CSV Sales Data", '#1E40AF', '#EFF6FF'),
        (1, 8.4, 8.0, "UC2: Select Regional Store & Product Scope", '#1E40AF', '#EFF6FF'),
        (2, 7.4, 6.9, "UC3: Generate Multi-Horizon Demand Forecast", '#0369A1', '#E0F2FE'),
        (3, 10.8, 6.9, "UC4: Compute 95% Confidence Bounds", '#0284C7', '#F0F9FF'),
        (4, 8.4, 5.7, "UC5: Benchmark 6-Model ML Leaderboard", '#6D28D9', '#F5F3FF'),
        (5, 8.4, 4.5, "UC6: Simulate Price Elasticity & Promos", '#065F46', '#ECFDF5'),
        (6, 7.4, 3.3, "UC7: Calculate Dynamic Safety Stock & ROP", '#B45309', '#FFFBEB'),
        (7, 10.8, 3.3, "UC8: Auto-Export Purchase Order (PO CSV)", '#D97706', '#FEF3C7'),
        (8, 8.4, 2.1, "UC9: Audit Master Data Hub & REST API", '#334155', '#F1F5F9'),
        (9, 8.4, 1.1, "UC10: Switch Active Regional CSV Scope", '#4338CA', '#EEF2FF'),
    ]

    uc_coords = {}
    for uid, cx, cy, label, ec, fc in use_cases:
        ew, eh = (2.6, 0.65) if uid in [2, 3, 6, 7] else (5.2, 0.68)
        ellipse = patches.FancyBboxPatch((cx - ew/2, cy - eh/2), ew, eh,
                                         boxstyle='round,pad=0.08,rounding_size=0.35',
                                         facecolor=fc, edgecolor=ec, linewidth=1.5, zorder=4)
        ax.add_patch(ellipse)
        ax.text(cx, cy, label, ha='center', va='center', fontsize=9.2, fontweight='bold', color=ec, zorder=5)
        uc_coords[uid] = (cx, cy, ew, eh)

    # <<include>> line between UC3 and UC4
    ax.annotate('', xy=(9.5, 6.9), xytext=(8.7, 6.9),
                arrowprops=dict(arrowstyle='->', linestyle='dashed', color='#0284C7', lw=1.5), zorder=5)
    ax.text(9.1, 7.15, '<<include>>', ha='center', va='center', fontsize=8, color='#0284C7', fontweight='bold')

    # <<extend>> line between UC7 and UC8
    ax.annotate('', xy=(8.7, 3.3), xytext=(9.5, 3.3),
                arrowprops=dict(arrowstyle='->', linestyle='dashed', color='#D97706', lw=1.5), zorder=5)
    ax.text(9.1, 3.55, '<<extend>>', ha='center', va='center', fontsize=8, color='#D97706', fontweight='bold')

    # Actor Associations (solid lines)
    # Store Manager (x=1.8, y=8.2) -> UC0, UC1, UC2, UC9
    for uid in [0, 1, 2, 9]:
        cx, cy, ew, eh = uc_coords[uid]
        ax.plot([2.2, cx - ew/2], [8.2, cy], color='#1E40AF', lw=1.3, zorder=3)

    # Supply Chain Officer (x=1.8, y=5.0) -> UC2, UC6, UC7
    for uid in [2, 6, 7]:
        cx, cy, ew, eh = uc_coords[uid]
        ax.plot([2.2, cx - ew/2], [5.0, cy], color='#B45309', lw=1.3, zorder=3)

    # Business Analyst (x=1.8, y=1.8) -> UC2, UC5, UC8
    for uid in [2, 5, 8]:
        cx, cy, ew, eh = uc_coords[uid]
        ax.plot([2.2, cx - ew/2], [1.8, cy], color='#065F46', lw=1.3, zorder=3)

    # Admin / ML Engineer (x=14.2, y=5.0) -> UC0, UC4, UC8, UC9
    for uid in [0, 4, 8, 9]:
        cx, cy, ew, eh = uc_coords[uid]
        ax.plot([13.8, cx + ew/2], [5.0, cy], color='#6D28D9', lw=1.3, zorder=3)

    out_path = OUT_DIR / "use_case_diagram.png"
    plt.savefig(out_path, dpi=300, bbox_inches='tight')
    plt.close()
    print("Generated Use Case Diagram:", out_path)

# =============================================================================
# 2. DATA FLOW DIAGRAMS (Level 0 Context Diagram & Level 1 Modular Pipeline)
# =============================================================================
def generate_dfd_diagrams():
    # --- DFD LEVEL 0 (Context Diagram) ---
    fig0, ax0 = plt.subplots(figsize=(16, 9), dpi=300)
    ax0.set_xlim(0, 16)
    ax0.set_ylim(0, 9)
    ax0.axis('off')
    fig0.patch.set_facecolor(COLOR_BG)

    ax0.text(8.0, 8.5, 'Data Flow Diagram (DFD Level 0: Context Level Diagram)', ha='center', va='center',
             fontsize=19, fontweight='bold', color=COLOR_TEXT_MAIN, fontfamily=FONT_FAMILY)
    ax0.text(8.0, 8.1, 'High-Level Boundary of AI Sales Forecasting & Inventory Replenishment System',
             ha='center', va='center', fontsize=11.5, color=COLOR_TEXT_MUTED, fontfamily=FONT_FAMILY)

    # Central System Process (0.0)
    cp_x, cp_y, cp_r = 8.0, 4.3, 1.7
    circle_p = patches.Circle((cp_x, cp_y), cp_r, facecolor='#EFF6FF', edgecolor='#1D4ED8', linewidth=2.5, zorder=3)
    ax0.add_patch(circle_p)
    ax0.plot([cp_x - 1.6, cp_x + 1.6], [cp_y + 0.6, cp_y + 0.6], color='#1D4ED8', lw=1.5, zorder=4)
    ax0.text(cp_x, cp_y + 0.95, '0.0', ha='center', va='center', fontsize=13, fontweight='bold', color='#1D4ED8', zorder=4)
    ax0.text(cp_x, cp_y + 0.15, 'AI Sales Forecasting\n&\nDynamic Supply Chain\nIntelligence Platform',
             ha='center', va='center', fontsize=10.5, fontweight='bold', color='#0F172A', zorder=4)

    # External Entities (Rectangles)
    def draw_entity_box(x, y, w, h, title, subtitle, fill_c='#F1F5F9', border_c='#334155'):
        shadow = patches.FancyBboxPatch((x+0.05, y-0.05), w, h, boxstyle='round,pad=0.05,rounding_size=0.1',
                                        facecolor='#CBD5E1', edgecolor='none', zorder=1)
        ax0.add_patch(shadow)
        box = patches.FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.05,rounding_size=0.1',
                                     facecolor=fill_c, edgecolor=border_c, linewidth=2, zorder=2)
        ax0.add_patch(box)
        ax0.text(x + w/2, y + h/2 + 0.18, title, ha='center', va='center', fontsize=11, fontweight='bold', color=border_c, zorder=3)
        ax0.text(x + w/2, y + h/2 - 0.22, subtitle, ha='center', va='center', fontsize=8.5, color='#475569', zorder=3)

    # Left: Store POS Data Sources
    draw_entity_box(0.8, 5.2, 3.2, 1.6, "Store POS & ERP", "Point-of-Sale Data Sources", '#EFF6FF', '#1E40AF')
    # Left Bottom: Retail Store Manager
    draw_entity_box(0.8, 1.8, 3.2, 1.6, "Store Manager", "Operational Merchandiser", '#FEF3C7', '#B45309')
    # Right Top: Supply Chain & Procurement
    draw_entity_box(12.0, 5.2, 3.2, 1.6, "Supply Chain Officer", "Warehouse Logistics Dept", '#ECFDF5', '#065F46')
    # Right Bottom: Wholesale Suppliers / Vendors
    draw_entity_box(12.0, 1.8, 3.2, 1.6, "Wholesale Vendors", "Supplier Order Fulfillment", '#F5F3FF', '#6D28D9')

    # Data Flows (Arrows with clear labels)
    def draw_flow(start, end, label, label_pos=(0, 0), color='#1E293B', rad=0.0):
        connection = f'arc3,rad={rad}' if rad != 0.0 else 'arc3'
        ax0.annotate('', xy=end, xytext=start,
                     arrowprops=dict(arrowstyle='->', lw=1.6, color=color, connectionstyle=connection), zorder=4)
        ax0.text(label_pos[0], label_pos[1], label, ha='center', va='center',
                 fontsize=8.5, fontweight='bold', color=color,
                 bbox=dict(boxstyle='round,pad=0.2', facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=0.6), zorder=5)

    # POS -> System: Historical Transactions
    draw_flow((4.0, 6.2), (6.5, 5.2), "Daily Transaction Streams & Catalog", (5.2, 6.1), '#1E40AF', rad=0.1)
    # Manager -> System: Horizon queries & discounts
    draw_flow((4.0, 2.7), (6.5, 3.5), "Forecast Queries & Pricing Sliders", (5.1, 2.9), '#B45309', rad=-0.1)
    # System -> Manager: Dashboards & Alerts
    draw_flow((6.6, 4.0), (4.0, 2.2), "Executive KPIs & Stockout Warnings", (5.1, 3.5), '#B45309', rad=0.15)
    # System -> Supply Chain: Inventory Sizing & POs
    draw_flow((9.5, 5.0), (12.0, 6.2), "Safety Stock, ROP & Wilson EOQ", (10.9, 5.9), '#065F46', rad=-0.1)
    # Supply Chain -> System: Lead times & current stock
    draw_flow((12.0, 5.4), (9.7, 4.4), "Warehouse Stock Counts & Lead Times", (10.8, 4.6), '#065F46', rad=0.1)
    # System -> Vendors: Automated Purchase Orders
    draw_flow((9.5, 3.5), (12.0, 2.4), "Formal Vendor Purchase Orders (PO CSV)", (10.8, 2.7), '#6D28D9', rad=-0.1)

    out_dfd0 = OUT_DIR / "dfd_level0_diagram.png"
    plt.savefig(out_dfd0, dpi=300, bbox_inches='tight')
    plt.close()
    print("Generated DFD Level 0:", out_dfd0)

    # --- DFD LEVEL 1 (Modular Functional Decomposition) ---
    fig1, ax1 = plt.subplots(figsize=(17, 10.5), dpi=300)
    ax1.set_xlim(0, 17)
    ax1.set_ylim(0, 10.5)
    ax1.axis('off')
    fig1.patch.set_facecolor(COLOR_BG)

    ax1.text(8.5, 9.9, 'Data Flow Diagram (DFD Level 1: System Decomposition)', ha='center', va='center',
             fontsize=19, fontweight='bold', color=COLOR_TEXT_MAIN, fontfamily=FONT_FAMILY)
    ax1.text(8.5, 9.5, 'Detailed Modular Pipeline: From Multi-CSV Ingestion to Automated Procurement',
             ha='center', va='center', fontsize=11.5, color=COLOR_TEXT_MUTED, fontfamily=FONT_FAMILY)

    # Draw Process Bubble (Numbered with header bar)
    def draw_proc(cx, cy, pid, title, border_c='#1E40AF', fill_c='#EFF6FF', w=2.8, h=1.35):
        shadow = patches.FancyBboxPatch((cx - w/2 + 0.05, cy - h/2 - 0.05), w, h,
                                        boxstyle='round,pad=0.06,rounding_size=0.15',
                                        facecolor='#CBD5E1', edgecolor='none', zorder=2)
        ax1.add_patch(shadow)
        card = patches.FancyBboxPatch((cx - w/2, cy - h/2), w, h,
                                      boxstyle='round,pad=0.06,rounding_size=0.15',
                                      facecolor=fill_c, edgecolor=border_c, linewidth=1.6, zorder=3)
        ax1.add_patch(card)
        # Header banner inside bubble
        hdr_bar = patches.Rectangle((cx - w/2, cy + h/2 - 0.35), w, 0.35, facecolor=border_c, edgecolor='none', zorder=4)
        ax1.add_patch(hdr_bar)
        ax1.text(cx, cy + h/2 - 0.18, f"Process {pid}", ha='center', va='center',
                 fontsize=9.5, fontweight='bold', color='#FFFFFF', zorder=5)
        ax1.text(cx, cy - 0.12, title, ha='center', va='center',
                 fontsize=9.0, fontweight='bold', color='#0F172A', zorder=5)

    # Draw Data Store (Open-ended double line rectangle)
    def draw_store(cx, cy, sid, name, w=2.8, h=0.75):
        x, y = cx - w/2, cy - h/2
        # Backing
        ax1.add_patch(patches.Rectangle((x, y), w, h, facecolor='#FEF3C7', edgecolor='none', zorder=2))
        # Top and bottom lines
        ax1.plot([x, x + w], [y + h, y + h], color='#B45309', lw=2, zorder=3)
        ax1.plot([x, x + w], [y, y], color='#B45309', lw=2, zorder=3)
        # Left bar
        ax1.plot([x, x], [y, y + h], color='#B45309', lw=2, zorder=3)
        ax1.plot([x + 0.65, x + 0.65], [y, y + h], color='#B45309', lw=1.2, zorder=3)
        ax1.text(x + 0.32, cy, sid, ha='center', va='center', fontsize=9.5, fontweight='bold', color='#B45309', zorder=4)
        ax1.text(x + 0.8 + (w - 0.8)/2, cy, name, ha='center', va='center', fontsize=8.5, fontweight='bold', color='#78350F', zorder=4)

    # External Entity Box
    def draw_ent(cx, cy, name, w=2.6, h=1.1, c='#334155', fill='#F1F5F9'):
        x, y = cx - w/2, cy - h/2
        ax1.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle='square,pad=0.05',
                                             facecolor=fill, edgecolor=c, linewidth=2, zorder=3))
        ax1.text(cx, cy, name, ha='center', va='center', fontsize=9.5, fontweight='bold', color=c, zorder=4)

    # Place Processes across a clean 2-row pipeline
    # Row 1 (Top): Ingestion -> Feature Eng -> ML Training & Leaderboard
    draw_ent(1.8, 7.8, "External POS &\nRegional CSVs", w=2.4, h=1.1, c='#1E40AF', fill='#EFF6FF')
    draw_proc(5.2, 7.8, "1.0", "Multi-CSV Ingestion\n& Schema Normalizer", border_c='#1D4ED8', fill_c='#EFF6FF')
    draw_store(5.2, 5.8, "D1", "Master Sales DB &\nProducts Catalog")

    draw_proc(9.0, 7.8, "2.0", "Cyclical Sin/Cos &\nLag Feature Matrix", border_c='#D97706', fill_c='#FFFBEB')
    draw_store(9.0, 5.8, "D2", "Engineered Feature\nMatrix (90d Split)")

    draw_proc(13.2, 7.8, "3.0", "Model Training &\nLeaderboard Engine", border_c='#059669', fill_c='#ECFDF5')
    draw_store(13.2, 5.8, "D3", "Trained Models &\nAccuracy Metrics")

    # Row 2 (Bottom): Inference -> Price Elasticity -> Dynamic Replenishment -> UI & PO
    draw_proc(5.2, 3.2, "4.0", "Multi-Horizon\nDemand Forecaster", border_c='#0284C7', fill_c='#F0F9FF')
    draw_proc(9.0, 3.2, "5.0", "Dynamic Replenishment\n(SS, ROP & Wilson EOQ)", border_c='#7C3AED', fill_c='#F5F3FF')
    draw_store(9.0, 1.3, "D4", "Purchase Orders &\nInventory Status Store")

    draw_proc(13.2, 3.2, "6.0", "Price Elasticity &\nPromotional Simulator", border_c='#B45309', fill_c='#FFFBEB')
    draw_ent(1.8, 3.2, "Retail Manager\n& Supply Chain", w=2.4, h=1.1, c='#0F172A', fill='#F8FAFC')
    draw_ent(13.2, 1.3, "Wholesale Vendors\n(PO Dispatch)", w=2.8, h=0.9, c='#6D28D9', fill='#F5F3FF')

    # Connecting Flow Arrows with Clean Non-Overlapping Labels
    def f_arr(start, end, text="", txt_xy=None, col='#334155', rad=0.0):
        con = f'arc3,rad={rad}' if rad != 0.0 else 'arc3'
        ax1.annotate('', xy=end, xytext=start,
                     arrowprops=dict(arrowstyle='->', lw=1.5, color=col, connectionstyle=con), zorder=5)
        if text and txt_xy:
            ax1.text(txt_xy[0], txt_xy[1], text, ha='center', va='center', fontsize=8,
                     fontweight='bold', color=col,
                     bbox=dict(boxstyle='round,pad=0.18', facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=0.6), zorder=6)

    # POS -> 1.0
    f_arr((3.0, 7.8), (3.8, 7.8), "Raw CSV", (3.4, 8.1), '#1E40AF')
    # 1.0 -> D1
    f_arr((5.2, 7.1), (5.2, 6.2), "Cleaned Data", (5.9, 6.65), '#1D4ED8')
    # D1 -> 2.0
    f_arr((6.6, 6.0), (7.8, 7.3), "Historical Txns", (7.4, 6.55), '#D97706')
    # 2.0 -> D2
    f_arr((9.0, 7.1), (9.0, 6.2), "Feature Sets", (9.7, 6.65), '#D97706')
    # D2 -> 3.0
    f_arr((10.4, 6.0), (12.0, 7.3), "Train/Test Splits", (11.5, 6.55), '#059669')
    # 3.0 -> D3
    f_arr((13.2, 7.1), (13.2, 6.2), "Trained Regressors", (14.2, 6.65), '#059669')

    # D3 -> 4.0 (Inference)
    f_arr((12.5, 5.4), (6.4, 3.8), "Champion Model Weights", (9.2, 4.8), '#0284C7', rad=-0.08)
    # D1 -> 4.0
    f_arr((5.2, 5.4), (5.2, 3.9), "SKU Metadata", (4.5, 4.6), '#0284C7')

    # 4.0 -> 5.0 (Forecast Demand)
    f_arr((6.6, 3.2), (7.6, 3.2), "Demand Projections", (7.1, 3.55), '#7C3AED')
    # 5.0 -> D4 (PO & Inventory)
    f_arr((9.0, 2.5), (9.0, 1.7), "Replenishment Orders", (9.9, 2.1), '#7C3AED')

    # 4.0 -> 13.2 (Elasticity simulator)
    f_arr((6.6, 2.8), (11.8, 3.2), "Baseline Volume", (9.5, 2.65), '#B45309', rad=0.08)

    # D4 -> Vendors
    f_arr((10.4, 1.3), (11.8, 1.3), "Auto PO CSV", (11.1, 1.55), '#6D28D9')

    # 4.0 -> User UI
    f_arr((3.8, 3.2), (3.0, 3.2), "Forecast & Alerts", (3.4, 3.5), '#0F172A')

    out_dfd1 = OUT_DIR / "dfd_level1_diagram.png"
    plt.savefig(out_dfd1, dpi=300, bbox_inches='tight')
    plt.close()
    print("Generated DFD Level 1:", out_dfd1)

# =============================================================================
# 3. SYSTEM ARCHITECTURE DIAGRAM (5-Tier Enterprise ML & Operational Pipeline)
# =============================================================================
def generate_architecture_diagram():
    fig, ax = plt.subplots(figsize=(18, 10), dpi=300)
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 10)
    ax.axis('off')
    fig.patch.set_facecolor(COLOR_BG)

    ax.text(9.0, 9.6, 'Enterprise Technical Architecture & Dataflow Pipeline', ha='center', va='center',
            fontsize=20, fontweight='bold', color=COLOR_TEXT_MAIN, fontfamily=FONT_FAMILY)
    ax.text(9.0, 9.2, 'End-to-End Architectural Decomposition: Data, Features, ML Inference & Presentation Tiers',
            ha='center', va='center', fontsize=12, color=COLOR_TEXT_MUTED, fontfamily=FONT_FAMILY)

    tiers = [
        # (x, y, w, h, title, color, bg, [subsections])
        (0.6, 4.6, 3.1, 4.1, "Tier 1: Data Ingestion\n& Schema Hygiene", '#1E40AF', '#EFF6FF',
         ["• Multi-CSV Ingestion", "• 9 Regional CSV Streams", "• Header Alias Mapping",
          "• Missing Date Interpolation", "• Outlier Clamping", "• Schema Normalizer"]),

        (4.0, 4.6, 3.1, 4.1, "Tier 2: Feature Matrix\n& Time-Series Engine", '#B45309', '#FFFBEB',
         ["• Sin/Cos Cyclical Days", "• Month Periodic Encoders", "• 7/14/30d Demand Lags",
          "• Payday Footfall Indicators", "• Strict 90d Chrono Split", "• Zero Lookahead Leakage"]),

        (7.4, 4.6, 3.1, 4.1, "Tier 3: Core ML Engine\n& MLOps Leaderboard", '#065F46', '#ECFDF5',
         ["• HistGradientBoosting", "• Random Forest Regressor", "• Extra Trees & Ridge",
          "• Facebook Prophet Additive", "• Chrono Backtesting Suite", "• WAPE, MAE, R² Ranking"]),

        (10.8, 4.6, 3.1, 4.1, "Tier 4: Dual Operational\nDecision Engines", '#7C3AED', '#F5F3FF',
         ["• Multi-Horizon Forecaster", "• 7-90 Day Trajectories", "• 95% Confidence Bounds",
          "• Constant Elasticity (Log-Log)", "• Dynamic Safety Stock (SS)", "• Wilson EOQ & ROP"]),

        (14.2, 4.6, 3.1, 4.1, "Tier 5: Production\nInterfaces & Export", '#BE185D', '#FDF2F8',
         ["• Streamlit Cockpit (7 Tabs)", "• Flask REST API Microservice", "• Plotly Reactive Charts",
          "• Live Regional File Switcher", "• 1-Click PO CSV Export", "• Audit Log & Data Hub"]),
    ]

    for x, y, w, h, title, col, bg, items in tiers:
        # Shadow
        shadow = patches.FancyBboxPatch((x+0.06, y-0.06), w, h, boxstyle='round,pad=0.08,rounding_size=0.15',
                                        facecolor='#CBD5E1', edgecolor='none', zorder=1)
        ax.add_patch(shadow)
        card = patches.FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.08,rounding_size=0.15',
                                      facecolor='#FFFFFF', edgecolor=col, linewidth=1.8, zorder=2)
        ax.add_patch(card)

        # Header bar
        hdr_h = 0.85
        hdr = patches.Rectangle((x - 0.08, y + h - hdr_h), w + 0.16, hdr_h, facecolor=col, edgecolor='none', zorder=3)
        ax.add_patch(hdr)
        ax.text(x + w/2, y + h - hdr_h/2, title, ha='center', va='center',
                fontsize=10.5, fontweight='bold', color='#FFFFFF', zorder=4)

        # Body items
        curr_y = y + h - hdr_h - 0.35
        for item in items:
            ax.text(x + 0.2, curr_y, item, fontsize=9.2, color='#1E293B', fontweight='medium', zorder=4)
            curr_y -= 0.42

    # Flow arrows between tiers
    for i in range(4):
        x_from = tiers[i][0] + tiers[i][2] + 0.05
        x_to = tiers[i+1][0] - 0.05
        y_pos = 6.6
        ax.annotate('', xy=(x_to, y_pos), xytext=(x_from, y_pos),
                    arrowprops=dict(arrowstyle='->', lw=2.2, color='#1E293B'), zorder=5)

    # Bottom Enterprise Infrastructure Box
    bb_x, bb_y, bb_w, bb_h = 0.6, 0.8, 16.7, 3.2
    bb_shadow = patches.FancyBboxPatch((bb_x+0.06, bb_y-0.06), bb_w, bb_h, boxstyle='round,pad=0.08,rounding_size=0.15',
                                       facecolor='#CBD5E1', edgecolor='none', zorder=1)
    ax.add_patch(bb_shadow)
    bb_card = patches.FancyBboxPatch((bb_x, bb_y), bb_w, bb_h, boxstyle='round,pad=0.08,rounding_size=0.15',
                                     facecolor='#F1F5F9', edgecolor='#475569', linewidth=1.6, zorder=2)
    ax.add_patch(bb_card)
    ax.text(bb_x + 0.4, bb_y + bb_h - 0.35, "Cross-Cutting Enterprise Reliability & Governance Subsystems",
            fontsize=12, fontweight='bold', color='#0F172A', zorder=3)

    subsystems = [
        (1.0, 1.1, 4.8, 1.8, "Local Privacy & Zero Cloud Egress",
         "All computations and transaction records execute strictly within local PC memory. No proprietary corporate sales data leaves the premise."),
        (6.5, 1.1, 4.8, 1.8, "Out-of-Time Backtesting Governance",
         "Strict 90-day chronological cutoff ensures zero future lookahead data leakage. Models evaluated on real out-of-time test windows."),
        (12.0, 1.1, 4.8, 1.8, "Automated Operational Procurement",
         "Projections automatically converted into dynamic safety stock buffers, reorder points, and Wilson EOQ vendor purchase orders."),
    ]
    for sx, sy, sw, sh, stitle, sdesc in subsystems:
        sub_box = patches.FancyBboxPatch((sx, sy), sw, sh, boxstyle='round,pad=0.06,rounding_size=0.1',
                                         facecolor='#FFFFFF', edgecolor='#94A3B8', linewidth=1.2, zorder=3)
        ax.add_patch(sub_box)
        ax.text(sx + 0.2, sy + sh - 0.32, stitle, fontsize=10, fontweight='bold', color='#1E40AF', zorder=4)
        # Word wrapped text
        words = sdesc.split(' ')
        lines, cur_line = [], []
        for w in words:
            if len(' '.join(cur_line + [w])) > 36:
                lines.append(' '.join(cur_line))
                cur_line = [w]
            else:
                cur_line.append(w)
        if cur_line:
            lines.append(' '.join(cur_line))
        for l_idx, line in enumerate(lines):
            ax.text(sx + 0.2, sy + sh - 0.65 - (l_idx * 0.28), line, fontsize=8.8, color='#334155', zorder=4)

    out_arch = OUT_DIR / "system_architecture_diagram.png"
    plt.savefig(out_arch, dpi=300, bbox_inches='tight')
    plt.close()
    print("Generated System Architecture Diagram:", out_arch)

# =============================================================================
# 4. UML CLASS DIAGRAM (Standard 3-Compartment UML Diagram)
# =============================================================================
def generate_uml_class_diagram():
    fig, ax = plt.subplots(figsize=(18, 11), dpi=300)
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 11)
    ax.axis('off')
    fig.patch.set_facecolor(COLOR_BG)

    ax.text(9.0, 10.6, 'UML Class Diagram (Core Classes, Attributes & Operations)', ha='center', va='center',
            fontsize=20, fontweight='bold', color=COLOR_TEXT_MAIN, fontfamily=FONT_FAMILY)
    ax.text(9.0, 10.25, 'Object-Oriented Design of Data Ingestion, Forecasters, Supply Chain & Presentation Controllers',
            ha='center', va='center', fontsize=12, color=COLOR_TEXT_MUTED, fontfamily=FONT_FAMILY)

    def draw_uml_class(x, y, w, h, class_name, attributes, methods, col='#1E40AF'):
        # Shadow
        shadow = patches.FancyBboxPatch((x+0.05, y-0.05), w, h, boxstyle='round,pad=0.06,rounding_size=0.1',
                                        facecolor='#CBD5E1', edgecolor='none', zorder=1)
        ax.add_patch(shadow)
        card = patches.FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.06,rounding_size=0.1',
                                      facecolor='#FFFFFF', edgecolor=col, linewidth=1.6, zorder=2)
        ax.add_patch(card)

        # Header compartment
        hdr_h = 0.55
        hdr = patches.Rectangle((x - 0.06, y + h - hdr_h), w + 0.12, hdr_h, facecolor=col, edgecolor='none', zorder=3)
        ax.add_patch(hdr)
        ax.text(x + w/2, y + h - hdr_h/2, class_name, ha='center', va='center',
                fontsize=11, fontweight='bold', color='#FFFFFF', zorder=4)

        # Attributes compartment
        attr_y = y + h - hdr_h - 0.22
        for attr in attributes:
            ax.text(x + 0.15, attr_y, attr, fontsize=8.8, color='#0F172A', fontfamily='monospace', zorder=4)
            attr_y -= 0.26

        # Line dividing attributes and methods
        divider_y = attr_y + 0.08
        ax.plot([x - 0.06, x + w + 0.06], [divider_y, divider_y], color=col, lw=1.2, zorder=4)

        # Methods compartment
        meth_y = divider_y - 0.22
        for meth in methods:
            ax.text(x + 0.15, meth_y, meth, fontsize=8.8, color='#1E3A8A', fontfamily='monospace', zorder=4)
            meth_y -= 0.26

    # 1. CSVDataPipeline
    draw_uml_class(0.8, 5.8, 4.8, 3.8, "CSVDataPipeline",
                   ["- raw_path: str", "- active_scope: str", "- raw_df: pd.DataFrame", "- clean_df: pd.DataFrame"],
                   ["+ load_enterprise_data(): DataFrame", "+ robust_read_csv(path): DataFrame",
                    "+ normalize_dataframe(df): DataFrame", "+ prepare_feature_matrix(): ndarray",
                    "+ apply_unique_variance(df): DataFrame"],
                   col='#1E40AF')

    # 2. ForecasterEngine
    draw_uml_class(6.6, 5.8, 4.8, 3.8, "ForecasterEngine",
                   ["- models: Dict[str, Regressor]", "- champion_model: Any", "- test_r2: float", "- test_wape: float"],
                   ["+ train_leaderboard(X, y): DataFrame", "+ forecast_horizon(days): DataFrame",
                    "+ predict_single(date, sku): float", "+ compute_confidence_intervals(p): Tuple",
                    "+ get_sku_metadata(sku): Dict"],
                   col='#065F46')

    # 3. SupplyChainEngine
    draw_uml_class(12.4, 5.8, 4.8, 3.8, "SupplyChainEngine",
                   ["- z_score_95: float = 1.645", "- holding_rate: float = 0.20", "- order_cost: float = 50.0"],
                   ["+ calculate_safety_stock(lt, std): int", "+ calculate_reorder_point(d, lt, ss): int",
                    "+ calculate_wilson_eoq(D, S, H): int", "+ evaluate_stock_health(stock, rop): str",
                    "+ generate_purchase_order(items): DataFrame"],
                   col='#B45309')

    # 4. StreamlitDashboardController
    draw_uml_class(1.8, 0.8, 6.4, 4.2, "StreamlitDashboardController",
                   ["- session_state: Dict[str, Any]", "- active_file: str", "- currency_symbol: str = '₹'"],
                   ["+ render_executive_kpi_dashboard(): void",
                    "+ render_multi_horizon_forecaster_tab(): void",
                    "+ render_supply_chain_optimization_tab(): void",
                    "+ render_price_elasticity_simulator_tab(): void",
                    "+ render_mlops_leaderboard_tab(): void",
                    "+ render_master_data_hub_tab(): void",
                    "+ render_multi_csv_directory_tab(): void"],
                   col='#4338CA')

    # 5. FlaskAPIService
    draw_uml_class(9.8, 0.8, 6.4, 4.2, "FlaskAPIService",
                   ["- app: Flask", "- port: int = 5000", "- model_cache: Dict[str, Any]"],
                   ["+ get_health(): JSON",
                    "+ post_predict_demand(json_payload): JSON",
                    "+ post_forecast_trajectory(json_payload): JSON",
                    "+ post_supply_chain_alerts(): JSON",
                    "+ post_simulate_price_elasticity(json_payload): JSON",
                    "+ run_service(host, port): void"],
                   col='#BE185D')

    # UML Relationships (Connectors)
    # CSVDataPipeline -> ForecasterEngine (Dependency)
    ax.annotate('', xy=(6.5, 7.7), xytext=(5.7, 7.7),
                arrowprops=dict(arrowstyle='->', lw=1.8, color='#1E40AF', linestyle='dashed'), zorder=5)
    ax.text(6.1, 8.0, '<<uses>>', ha='center', va='center', fontsize=8.5, color='#1E40AF', fontweight='bold')

    # ForecasterEngine -> SupplyChainEngine (Association)
    ax.annotate('', xy=(12.3, 7.7), xytext=(11.5, 7.7),
                arrowprops=dict(arrowstyle='->', lw=1.8, color='#065F46'), zorder=5)
    ax.text(11.9, 8.0, '1..* feeds', ha='center', va='center', fontsize=8.5, color='#065F46', fontweight='bold')

    # ForecasterEngine -> StreamlitDashboardController
    ax.annotate('', xy=(5.0, 5.1), xytext=(8.0, 5.7),
                arrowprops=dict(arrowstyle='->', lw=1.8, color='#4338CA'), zorder=5)

    # SupplyChainEngine -> StreamlitDashboardController
    ax.annotate('', xy=(7.0, 5.1), xytext=(13.0, 5.7),
                arrowprops=dict(arrowstyle='->', lw=1.8, color='#B45309'), zorder=5)

    # ForecasterEngine -> FlaskAPIService
    ax.annotate('', xy=(12.0, 5.1), xytext=(10.0, 5.7),
                arrowprops=dict(arrowstyle='->', lw=1.8, color='#BE185D'), zorder=5)

    out_class = OUT_DIR / "uml_class_diagram.png"
    plt.savefig(out_class, dpi=300, bbox_inches='tight')
    plt.close()
    print("Generated UML Class Diagram:", out_class)

# =============================================================================
# 5. UML SEQUENCE DIAGRAM (Clean Vertical Interaction with Activations)
# =============================================================================
def generate_uml_sequence_diagram():
    fig, ax = plt.subplots(figsize=(17, 10.5), dpi=300)
    ax.set_xlim(0, 17)
    ax.set_ylim(0, 10.5)
    ax.axis('off')
    fig.patch.set_facecolor(COLOR_BG)

    ax.text(8.5, 9.9, 'UML Sequence Diagram (Demand Forecast & Dynamic Replenishment Execution)',
            ha='center', va='center', fontsize=18, fontweight='bold', color=COLOR_TEXT_MAIN, fontfamily=FONT_FAMILY)
    ax.text(8.5, 9.5, 'Step-by-Step Message Dispatch between User, UI, Pipelines, and Decision Engines',
            ha='center', va='center', fontsize=11.5, color=COLOR_TEXT_MUTED, fontfamily=FONT_FAMILY)

    # Lifeline Participants
    participants = [
        (1.5, "User / Store Manager\n(Actor)", '#1E40AF', '#EFF6FF'),
        (4.5, "Streamlit UI\n(app.py)", '#4338CA', '#EEF2FF'),
        (7.8, "CSV Pipeline\n(data_pipeline.py)", '#B45309', '#FFFBEB'),
        (11.2, "Forecaster Engine\n(forecaster.py)", '#065F46', '#ECFDF5'),
        (14.8, "Supply Chain Engine\n(supply_chain.py)", '#BE185D', '#FDF2F8'),
    ]

    for px, pname, col, bg in participants:
        # Box
        p_box = patches.FancyBboxPatch((px - 1.1, 8.4), 2.2, 0.75,
                                       boxstyle='round,pad=0.06,rounding_size=0.1',
                                       facecolor=bg, edgecolor=col, linewidth=1.6, zorder=3)
        ax.add_patch(p_box)
        ax.text(px, 8.77, pname, ha='center', va='center', fontsize=9.2, fontweight='bold', color=col, zorder=4)
        # Lifeline (dashed vertical)
        ax.plot([px, px], [8.4, 0.8], linestyle='dashed', color='#94A3B8', lw=1.4, zorder=2)

    # Activations (thin vertical rectangular bars on lifelines)
    def draw_activation(px, y_start, y_end, col='#CBD5E1'):
        act = patches.Rectangle((px - 0.1, y_end), 0.2, y_start - y_end,
                                facecolor=col, edgecolor='#64748B', lw=1, zorder=3)
        ax.add_patch(act)

    draw_activation(4.5, 7.8, 1.2, '#DBEAFE')
    draw_activation(7.8, 7.5, 6.2, '#FEF3C7')
    draw_activation(11.2, 5.8, 3.8, '#D1FAE5')
    draw_activation(14.8, 3.5, 1.8, '#FCE7F3')

    # Sequence Messages
    # 1. User -> UI: Upload CSV / Select Scope
    ax.annotate('', xy=(4.4, 7.8), xytext=(1.5, 7.8), arrowprops=dict(arrowstyle='->', lw=1.6, color='#1E40AF'), zorder=5)
    ax.text(2.95, 8.0, '1. Upload CSV / Select Scope', ha='center', va='center', fontsize=8.8, fontweight='bold', color='#1E40AF')

    # 2. UI -> Pipeline: Parse & Normalize
    ax.annotate('', xy=(7.7, 7.4), xytext=(4.6, 7.4), arrowprops=dict(arrowstyle='->', lw=1.6, color='#B45309'), zorder=5)
    ax.text(6.15, 7.6, '2. Parse & Normalize Schema', ha='center', va='center', fontsize=8.8, fontweight='bold', color='#B45309')

    # 3. Pipeline -> UI: Return Scoped Data (return dashed)
    ax.annotate('', xy=(4.6, 6.5), xytext=(7.7, 6.5), arrowprops=dict(arrowstyle='->', linestyle='dashed', lw=1.6, color='#B45309'), zorder=5)
    ax.text(6.15, 6.75, '3. Return Cleaned Data & SKU Catalog', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#B45309')

    # 4. UI -> Forecaster: Request Forecast
    ax.annotate('', xy=(11.1, 5.7), xytext=(4.6, 5.7), arrowprops=dict(arrowstyle='->', lw=1.6, color='#065F46'), zorder=5)
    ax.text(7.85, 5.95, '4. Request Forecast (SKU, Store, Horizon 7-90d, Discount %)', ha='center', va='center', fontsize=8.8, fontweight='bold', color='#065F46')

    # 5. Forecaster -> UI: Return Projections & CIs
    ax.annotate('', xy=(4.6, 4.4), xytext=(11.1, 4.4), arrowprops=dict(arrowstyle='->', linestyle='dashed', lw=1.6, color='#065F46'), zorder=5)
    ax.text(7.85, 4.65, '5. Return Point Forecast (yhat) & 95% Uncertainty Bounds', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#065F46')

    # 6. UI -> Supply Chain: Evaluate Inventory
    ax.annotate('', xy=(14.7, 3.4), xytext=(4.6, 3.4), arrowprops=dict(arrowstyle='->', lw=1.6, color='#BE185D'), zorder=5)
    ax.text(9.65, 3.65, '6. Evaluate Inventory (Daily Mean, Std, Lead Time, Current Stock)', ha='center', va='center', fontsize=8.8, fontweight='bold', color='#BE185D')

    # 7. Supply Chain -> UI: Return Stockout Alerts & PO
    ax.annotate('', xy=(4.6, 2.2), xytext=(14.7, 2.2), arrowprops=dict(arrowstyle='->', linestyle='dashed', lw=1.6, color='#BE185D'), zorder=5)
    ax.text(9.65, 2.45, '7. Return Stock Status, Safety Stock, ROP & Vendor PO CSV', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#BE185D')

    # 8. UI -> User: Render Dashboard & Allow PO Export
    ax.annotate('', xy=(1.5, 1.4), xytext=(4.4, 1.4), arrowprops=dict(arrowstyle='->', linestyle='dashed', lw=1.6, color='#1E40AF'), zorder=5)
    ax.text(2.95, 1.65, '8. Render Visual Forecast Charts & 1-Click PO Export', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#1E40AF')

    out_seq = OUT_DIR / "uml_sequence_diagram.png"
    plt.savefig(out_seq, dpi=300, bbox_inches='tight')
    plt.close()
    print("Generated UML Sequence Diagram:", out_seq)

# =============================================================================
# 6. UML ACTIVITY DIAGRAM (Modern Workflow with Clean Branching & No Overlap)
# =============================================================================
def generate_uml_activity_diagram():
    fig, ax = plt.subplots(figsize=(16, 11), dpi=300)
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 11)
    ax.axis('off')
    fig.patch.set_facecolor(COLOR_BG)

    ax.text(8.0, 10.6, 'UML Activity Diagram (End-to-End Operational Workflow)', ha='center', va='center',
            fontsize=20, fontweight='bold', color=COLOR_TEXT_MAIN, fontfamily=FONT_FAMILY)
    ax.text(8.0, 10.25, 'Workflow Execution: Ingestion, Chronological ML Training, Dual Decision Engines & Procurement',
            ha='center', va='center', fontsize=12, color=COLOR_TEXT_MUTED, fontfamily=FONT_FAMILY)

    # Initial Node (Solid black circle)
    init_node = patches.Circle((8.0, 9.6), radius=0.22, facecolor='#0F172A', edgecolor='none', zorder=5)
    ax.add_patch(init_node)
    ax.text(8.0, 9.95, "Start", ha='center', va='center', fontsize=10, fontweight='bold', color='#0F172A')

    # Activity Action Box
    def draw_act(cx, cy, text, w=4.4, h=0.75, col='#1E40AF', bg='#EFF6FF'):
        shadow = patches.FancyBboxPatch((cx - w/2 + 0.05, cy - h/2 - 0.05), w, h,
                                        boxstyle='round,pad=0.08,rounding_size=0.2',
                                        facecolor='#CBD5E1', edgecolor='none', zorder=2)
        ax.add_patch(shadow)
        box = patches.FancyBboxPatch((cx - w/2, cy - h/2), w, h,
                                     boxstyle='round,pad=0.08,rounding_size=0.2',
                                     facecolor=bg, edgecolor=col, linewidth=1.6, zorder=3)
        ax.add_patch(box)
        ax.text(cx, cy, text, ha='center', va='center', fontsize=9.2, fontweight='bold', color=col, zorder=4)

    # Draw Decision Diamond
    def draw_diamond(cx, cy, w=1.8, h=0.7, col='#B45309', bg='#FEF3C7'):
        pts = [[cx, cy + h/2], [cx + w/2, cy], [cx, cy - h/2], [cx - w/2, cy]]
        poly = patches.Polygon(pts, facecolor=bg, edgecolor=col, linewidth=1.5, zorder=3)
        ax.add_patch(poly)

    # Connect Arrow
    def a_to(start, end, label="", l_xy=None, col='#1E293B', rad=0.0):
        con = f'arc3,rad={rad}' if rad != 0.0 else 'arc3'
        ax.annotate('', xy=end, xytext=start,
                    arrowprops=dict(arrowstyle='->', lw=1.6, color=col, connectionstyle=con), zorder=5)
        if label and l_xy:
            ax.text(l_xy[0], l_xy[1], label, ha='center', va='center', fontsize=8.5,
                    fontweight='bold', color=col,
                    bbox=dict(boxstyle='round,pad=0.15', facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=0.6), zorder=6)

    # Sequence of Activities
    # 1. Ingest Data
    draw_act(8.0, 8.8, "Upload & Ingest Multi-CSV Sales Records", col='#1E40AF', bg='#EFF6FF')
    a_to((8.0, 9.38), (8.0, 9.18))

    # 2. Normalize Columns
    draw_act(8.0, 7.8, "Normalize Schema & Impute Missing Dates", col='#1E40AF', bg='#EFF6FF')
    a_to((8.0, 8.42), (8.0, 8.18))

    # 3. Extract Features
    draw_act(8.0, 6.8, "Compute Cyclical Sin/Cos & Demand Lags", col='#D97706', bg='#FFFBEB')
    a_to((8.0, 7.42), (8.0, 7.18))

    # Fork Bar 1 (Horizontal solid bar)
    fork1 = patches.Rectangle((2.4, 5.95), 11.2, 0.12, facecolor='#0F172A', edgecolor='none', zorder=4)
    ax.add_patch(fork1)
    a_to((8.0, 6.42), (8.0, 6.07))

    # Parallel Branch 1: ML Demand Forecast (Left)
    draw_act(3.8, 5.1, "Generate ML Point Forecast\n& 95% Confidence Bounds", w=3.6, h=0.85, col='#065F46', bg='#ECFDF5')
    a_to((3.8, 5.95), (3.8, 5.55))

    # Parallel Branch 2: Supply Chain Inventory (Center)
    draw_act(8.0, 5.1, "Calculate Dynamic Safety Stock,\nReorder Point & Wilson EOQ", w=3.8, h=0.85, col='#7C3AED', bg='#F5F3FF')
    a_to((8.0, 5.95), (8.0, 5.55))

    # Parallel Branch 3: Price Elasticity Simulator (Right)
    draw_act(12.2, 5.1, "Simulate Constant Price\nElasticity & Margin Scenarios", w=3.6, h=0.85, col='#B45309', bg='#FFFBEB')
    a_to((12.2, 5.95), (12.2, 5.55))

    # Join Bar (Horizontal solid bar)
    join1 = patches.Rectangle((2.4, 4.15), 11.2, 0.12, facecolor='#0F172A', edgecolor='none', zorder=4)
    ax.add_patch(join1)
    a_to((3.8, 4.65), (3.8, 4.27))
    a_to((8.0, 4.65), (8.0, 4.27))
    a_to((12.2, 4.65), (12.2, 4.27))

    # Inventory Decision Diamond: Current Stock <= ROP?
    draw_diamond(8.0, 3.2, w=2.4, h=0.8, col='#BE185D', bg='#FDF2F8')
    ax.text(8.0, 3.2, "Stock <= ROP?", ha='center', va='center', fontsize=9.2, fontweight='bold', color='#BE185D', zorder=4)
    a_to((8.0, 4.15), (8.0, 3.6))

    # Branch [Yes]: Generate PO & Critical Alert
    draw_act(4.2, 2.1, "Flag Critical Stockout Risk &\nGenerate Formal PO CSV", w=3.8, h=0.8, col='#BE185D', bg='#FDF2F8')
    a_to((6.8, 3.2), (4.2, 2.5), label="[Yes: Deficit]", l_xy=(5.2, 3.4), col='#BE185D', rad=0.1)

    # Branch [No]: Healthy Status
    draw_act(11.8, 2.1, "Flag Optimal Health &\nLog Audit Metrics", w=3.8, h=0.8, col='#065F46', bg='#ECFDF5')
    a_to((9.2, 3.2), (11.8, 2.5), label="[No: Sufficient]", l_xy=(10.8, 3.4), col='#065F46', rad=-0.1)

    # Merge into Final Dashboard Activity
    draw_act(8.0, 1.0, "Render 7-Tab Interactive Streamlit Dashboard & Expose REST API", w=8.5, h=0.65, col='#1E3A8A', bg='#EFF6FF')
    a_to((4.2, 1.7), (6.5, 1.35), col='#BE185D')
    a_to((11.8, 1.7), (9.5, 1.35), col='#065F46')

    # Final Node (Bullseye circle: solid circle inside outer ring)
    final_outer = patches.Circle((8.0, 0.28), radius=0.22, facecolor='#FFFFFF', edgecolor='#0F172A', lw=2, zorder=4)
    final_inner = patches.Circle((8.0, 0.28), radius=0.13, facecolor='#0F172A', edgecolor='none', zorder=5)
    ax.add_patch(final_outer)
    ax.add_patch(final_inner)
    a_to((8.0, 0.68), (8.0, 0.50))
    ax.text(8.4, 0.28, "End", ha='left', va='center', fontsize=10, fontweight='bold', color='#0F172A')

    out_act = OUT_DIR / "uml_activity_diagram.png"
    plt.savefig(out_act, dpi=300, bbox_inches='tight')
    plt.close()
    print("Generated UML Activity Diagram:", out_act)

if __name__ == "__main__":
    generate_use_case_diagram()
    generate_dfd_diagrams()
    generate_architecture_diagram()
    generate_uml_class_diagram()
    generate_uml_sequence_diagram()
    generate_uml_activity_diagram()
    print("All diagrams generated successfully in:", OUT_DIR)
