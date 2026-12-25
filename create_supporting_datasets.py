import os
import pandas as pd
import numpy as np

DATASET_DIR = "dataset"
os.makedirs(DATASET_DIR, exist_ok=True)

# ==============================================================================
# 1. INVENTORY STOCK MASTER CSV (dataset/inventory_stock.csv)
# ==============================================================================
def generate_inventory_csv():
    warehouses = [
        {"hub": "North Hub - New Delhi", "region": "North"},
        {"hub": "South Hub - Bengaluru", "region": "South"},
        {"hub": "East Hub - Kolkata", "region": "East"},
        {"hub": "West Hub - Mumbai", "region": "West"},
        {"hub": "Central Hub - Bhopal", "region": "Central"}
    ]

    products = [
        {"id": "SKU-EL-101", "name": "UltraBook Pro Laptop", "cat": "Electronics", "cost": 850.0, "price": 1200.0, "lead": 4, "safety": 25},
        {"id": "SKU-EL-102", "name": "Nova 5G Smartphone", "cat": "Electronics", "cost": 480.0, "price": 750.0, "lead": 3, "safety": 40},
        {"id": "SKU-AU-201", "name": "Noise-Cancelling Headphones", "cat": "Audio", "cost": 110.0, "price": 180.0, "lead": 3, "safety": 35},
        {"id": "SKU-WE-301", "name": "Smart Fitness Watch", "cat": "Wearables", "cost": 90.0, "price": 150.0, "lead": 2, "safety": 30},
        {"id": "SKU-FU-401", "name": "Ergonomic Office Chair", "cat": "Furniture", "cost": 170.0, "price": 280.0, "lead": 5, "safety": 15},
        {"id": "SKU-AC-501", "name": "Mechanical Gaming Keyboard", "cat": "Accessories", "cost": 55.0, "price": 95.0, "lead": 3, "safety": 45},
        {"id": "SKU-EL-103", "name": "4K Ultra HD Monitor", "cat": "Electronics", "cost": 220.0, "price": 350.0, "lead": 4, "safety": 20},
        {"id": "SKU-AC-502", "name": "Wireless Charging Pad", "cat": "Accessories", "cost": 18.0, "price": 35.0, "lead": 2, "safety": 60}
    ]

    np.random.seed(42)
    rows = []
    for wh in warehouses:
        for p in products:
            curr_stock = int(np.random.randint(20, 280))
            avg_daily_demand = round(p["safety"] * 0.45, 1)
            reorder_point = int(np.ceil((p["lead"] * avg_daily_demand) + p["safety"]))
            
            if curr_stock <= reorder_point * 0.5:
                status = "CRITICAL STOCKOUT RISK"
            elif curr_stock <= reorder_point:
                status = "LOW - REORDER REQUIRED"
            else:
                status = "OPTIMAL"

            holding_cost_monthly = round(curr_stock * p["cost"] * 0.015, 2)

            rows.append({
                "Product_ID": p["id"],
                "Product_Name": p["name"],
                "Category": p["cat"],
                "Warehouse_Hub": wh["hub"],
                "Region": wh["region"],
                "Current_Stock_Units": curr_stock,
                "Safety_Stock_Buffer": p["safety"],
                "Reorder_Point_ROP": reorder_point,
                "Supplier_Lead_Time_Days": p["lead"],
                "Unit_Cost_Price": p["cost"],
                "Selling_Price": p["price"],
                "Stock_Status": status,
                "Monthly_Holding_Cost_USD": holding_cost_monthly
            })

    df_inv = pd.DataFrame(rows)
    path = os.path.join(DATASET_DIR, "inventory_stock.csv")
    df_inv.to_csv(path, index=False)
    print(f"[SUCCESS] Created {path} ({len(df_inv)} rows)")

# ==============================================================================
# 2. PROMOTIONS & MARKETING CAMPAIGNS CSV (dataset/promotions_marketing.csv)
# ==============================================================================
def generate_promotions_csv():
    campaigns = [
        {"id": "CMP-2024-Q1", "name": "New Year Tech Carnival", "start": "2024-01-01", "end": "2024-01-10", "cat": "Electronics", "reg": "All Regions", "disc": 15, "channel": "Google Ads & YouTube", "budget": 8500, "lift": 28.5, "roi": 3.8},
        {"id": "CMP-2024-Q1B", "name": "Republic Mega Tech Week", "start": "2024-01-20", "end": "2024-01-26", "cat": "All Categories", "reg": "North & West", "disc": 20, "channel": "Meta & Instagram", "budget": 12000, "lift": 34.0, "roi": 4.1},
        {"id": "CMP-2024-Q2", "name": "Summer Audio & Wearables Beat", "start": "2024-04-15", "end": "2024-04-25", "cat": "Audio", "reg": "South & East", "disc": 25, "channel": "Influencer Sponsorships", "budget": 6500, "lift": 31.2, "roi": 3.4},
        {"id": "CMP-2024-Q2B", "name": "Ergo-Workplace Upgrade Fest", "start": "2024-05-10", "end": "2024-05-20", "cat": "Furniture", "reg": "West & Central", "disc": 15, "channel": "LinkedIn & Email Blast", "budget": 4200, "lift": 19.8, "roi": 2.9},
        {"id": "CMP-2024-Q3", "name": "Back-to-College Campus Blitz", "start": "2024-07-25", "end": "2024-08-15", "cat": "Electronics", "reg": "All Regions", "disc": 20, "channel": "Campus Drives & Digital", "budget": 16000, "lift": 42.5, "roi": 4.6},
        {"id": "CMP-2024-Q3B", "name": "Independence Super Bonanza", "start": "2024-08-10", "end": "2024-08-18", "cat": "All Categories", "reg": "All Regions", "disc": 25, "channel": "TV & Billboard Hoardings", "budget": 22000, "lift": 48.0, "roi": 4.9},
        {"id": "CMP-2024-Q4", "name": "Diwali Festival of Tech Mega Sale", "start": "2024-10-20", "end": "2024-11-05", "cat": "All Categories", "reg": "All Regions", "disc": 30, "channel": "Omnichannel (TV + Digital + POS)", "budget": 35000, "lift": 65.4, "roi": 5.8},
        {"id": "CMP-2024-Q4B", "name": "Black Friday & Cyber Week Storm", "start": "2024-11-24", "end": "2024-11-30", "cat": "Electronics", "reg": "North & South", "disc": 35, "channel": "Flash Sale Social Boost", "budget": 18500, "lift": 56.0, "roi": 5.2},
        {"id": "CMP-2024-Q4C", "name": "Christmas & Year-End Countdown", "start": "2024-12-20", "end": "2024-12-31", "cat": "Accessories", "reg": "All Regions", "disc": 25, "channel": "App Push Notifications & Ads", "budget": 14000, "lift": 39.5, "roi": 4.3},
        {"id": "CMP-2025-Q1", "name": "New Year Fitness & Wearables Kickoff", "start": "2025-01-02", "end": "2025-01-15", "cat": "Wearables", "reg": "All Regions", "disc": 20, "channel": "Fitness Influencers & Meta", "budget": 9500, "lift": 35.8, "roi": 4.0}
    ]

    df_promo = pd.DataFrame(campaigns)
    path = os.path.join(DATASET_DIR, "promotions_marketing.csv")
    df_promo.to_csv(path, index=False)
    print(f"[SUCCESS] Created {path} ({len(df_promo)} rows)")

# ==============================================================================
# 3. STORE LOCATIONS & REGIONAL NETWORK CSV (dataset/store_locations.csv)
# ==============================================================================
def generate_stores_csv():
    stores = [
        {"id": "STR-DEL-01", "name": "Connaught Place SuperStore", "city": "New Delhi", "region": "North", "tier": "Tier-1", "format": "Flagship Experience Center", "sqft": 14500, "footfall": 42000, "manager": "Rajesh Malhotra", "rating": 4.8},
        {"id": "STR-CHD-02", "name": "Sector 17 Retail Hub", "city": "Chandigarh", "region": "North", "tier": "Tier-2", "format": "High-Street Outlet", "sqft": 7500, "footfall": 21000, "manager": "Simran Kaur", "rating": 4.6},
        {"id": "STR-JPR-03", "name": "Pink City Mall Store", "city": "Jaipur", "region": "North", "tier": "Tier-2", "format": "Mall Store", "sqft": 6200, "footfall": 18500, "manager": "Vikram Rathore", "rating": 4.5},
        
        {"id": "STR-BLR-01", "name": "Indiranagar Tech Pavilion", "city": "Bengaluru", "region": "South", "tier": "Tier-1", "format": "Flagship Experience Center", "sqft": 16000, "footfall": 49000, "manager": "Ananya Hegde", "rating": 4.9},
        {"id": "STR-CHN-02", "name": "Express Avenue MegaStore", "city": "Chennai", "region": "South", "tier": "Tier-1", "format": "Mall Store", "sqft": 11000, "footfall": 34000, "manager": "Karthik Subramanian", "rating": 4.7},
        {"id": "STR-HYD-03", "name": "Hitech City Innovation Hub", "city": "Hyderabad", "region": "South", "tier": "Tier-1", "format": "Tech Lounge Outlet", "sqft": 9500, "footfall": 29000, "manager": "Pooja Reddy", "rating": 4.8},

        {"id": "STR-MUM-01", "name": "Bandra West Premium Store", "city": "Mumbai", "region": "West", "tier": "Tier-1", "format": "Flagship Experience Center", "sqft": 18000, "footfall": 54000, "manager": "Amit Deshmukh", "rating": 4.9},
        {"id": "STR-PUN-02", "name": "Koregaon Park Tech Studio", "city": "Pune", "region": "West", "tier": "Tier-1", "format": "High-Street Outlet", "sqft": 8200, "footfall": 26000, "manager": "Sneha Joshi", "rating": 4.7},
        {"id": "STR-AHM-03", "name": "SG Highway Electronic Plaza", "city": "Ahmedabad", "region": "West", "tier": "Tier-2", "format": "Mall Store", "sqft": 8800, "footfall": 24000, "manager": "Harsh Patel", "rating": 4.6},

        {"id": "STR-KOL-01", "name": "Park Street Heritage Store", "city": "Kolkata", "region": "East", "tier": "Tier-1", "format": "High-Street Outlet", "sqft": 9800, "footfall": 28000, "manager": "Sourav Banerjee", "rating": 4.7},
        {"id": "STR-BBI-02", "name": "Janpath Digital World", "city": "Bhubaneswar", "region": "East", "tier": "Tier-2", "format": "Mall Store", "sqft": 6500, "footfall": 17000, "manager": "Debasis Nayak", "rating": 4.5},
        {"id": "STR-PAT-03", "name": "Fraser Road Express Store", "city": "Patna", "region": "East", "tier": "Tier-2", "format": "Express Tech Hub", "sqft": 5200, "footfall": 14000, "manager": "Ravi Kumar Sinha", "rating": 4.4},

        {"id": "STR-BPL-01", "name": "DB City Mall SuperStore", "city": "Bhopal", "region": "Central", "tier": "Tier-2", "format": "Mall Store", "sqft": 7800, "footfall": 20000, "manager": "Manish Sharma", "rating": 4.6},
        {"id": "STR-IND-02", "name": "Treasure Island Flagship", "city": "Indore", "region": "Central", "tier": "Tier-2", "format": "High-Street Outlet", "sqft": 8500, "footfall": 23500, "manager": "Deepak Chouhan", "rating": 4.7},
        {"id": "STR-NGP-03", "name": "Dharampeth Tech Galleria", "city": "Nagpur", "region": "Central", "tier": "Tier-2", "format": "Express Tech Hub", "sqft": 5900, "footfall": 16000, "manager": "Priyanka Tiwari", "rating": 4.5}
    ]

    df_stores = pd.DataFrame(stores)
    path = os.path.join(DATASET_DIR, "store_locations.csv")
    df_stores.to_csv(path, index=False)
    print(f"[SUCCESS] Created {path} ({len(df_stores)} rows)")

# ==============================================================================
# 4. SUPPLIERS & PROCUREMENT LOGISTICS CSV (dataset/suppliers_vendors.csv)
# ==============================================================================
def generate_suppliers_csv():
    suppliers = [
        {
            "Supplier_ID": "SUP-EL-101",
            "Supplier_Name": "Apex Silicon Microelectronics Ltd",
            "Category": "Electronics",
            "Primary_Product_Supplied": "UltraBook Pro Laptop",
            "Fulfillment_Warehouse_Hub": "North Hub - New Delhi",
            "Supplier_City": "New Delhi",
            "Supplier_State_Country": "Delhi, India",
            "Lead_Time_Days": 4,
            "Reliability_Score": 4.9,
            "On_Time_Delivery_Rate_Pct": 98.4,
            "Min_Order_Quantity_MOQ": 25,
            "Payment_Terms": "Net 30 Days",
            "Contact_Email": "supply@apexsilicon.com",
            "Contract_Status": "Active - Preferred Partner"
        },
        {
            "Supplier_ID": "SUP-EL-102",
            "Supplier_Name": "NovaCore Mobile Dynamics Inc",
            "Category": "Electronics",
            "Primary_Product_Supplied": "Nova 5G Smartphone",
            "Fulfillment_Warehouse_Hub": "North Hub - New Delhi",
            "Supplier_City": "Noida",
            "Supplier_State_Country": "Uttar Pradesh, India",
            "Lead_Time_Days": 3,
            "Reliability_Score": 4.85,
            "On_Time_Delivery_Rate_Pct": 97.6,
            "Min_Order_Quantity_MOQ": 50,
            "Payment_Terms": "Net 30 Days",
            "Contact_Email": "logistics@novacore.com",
            "Contract_Status": "Active - Preferred Partner"
        },
        {
            "Supplier_ID": "SUP-EL-103",
            "Supplier_Name": "AeroTech Display Technologies",
            "Category": "Electronics",
            "Primary_Product_Supplied": "4K Ultra HD Monitor",
            "Fulfillment_Warehouse_Hub": "South Hub - Bengaluru",
            "Supplier_City": "Bengaluru",
            "Supplier_State_Country": "Karnataka, India",
            "Lead_Time_Days": 4,
            "Reliability_Score": 4.75,
            "On_Time_Delivery_Rate_Pct": 95.8,
            "Min_Order_Quantity_MOQ": 30,
            "Payment_Terms": "Net 45 Days",
            "Contact_Email": "procure@aerotechdisplays.com",
            "Contract_Status": "Active - Certified Supplier"
        },
        {
            "Supplier_ID": "SUP-AU-201",
            "Supplier_Name": "Quantum Acoustix Sound Labs",
            "Category": "Audio",
            "Primary_Product_Supplied": "Noise-Cancelling Headphones",
            "Fulfillment_Warehouse_Hub": "South Hub - Bengaluru",
            "Supplier_City": "Bengaluru",
            "Supplier_State_Country": "Karnataka, India",
            "Lead_Time_Days": 3,
            "Reliability_Score": 4.88,
            "On_Time_Delivery_Rate_Pct": 98.1,
            "Min_Order_Quantity_MOQ": 40,
            "Payment_Terms": "Net 30 Days",
            "Contact_Email": "orders@quantumacoustix.com",
            "Contract_Status": "Active - Preferred Partner"
        },
        {
            "Supplier_ID": "SUP-AU-202",
            "Supplier_Name": "SonicWave Pro Components",
            "Category": "Audio",
            "Primary_Product_Supplied": "Noise-Cancelling Headphones",
            "Fulfillment_Warehouse_Hub": "East Hub - Kolkata",
            "Supplier_City": "Kolkata",
            "Supplier_State_Country": "West Bengal, India",
            "Lead_Time_Days": 4,
            "Reliability_Score": 4.65,
            "On_Time_Delivery_Rate_Pct": 94.2,
            "Min_Order_Quantity_MOQ": 35,
            "Payment_Terms": "Net 45 Days",
            "Contact_Email": "b2b@sonicwave.io",
            "Contract_Status": "Active - Certified Supplier"
        },
        {
            "Supplier_ID": "SUP-WE-301",
            "Supplier_Name": "Synapse Smart Wearables Pvt Ltd",
            "Category": "Wearables",
            "Primary_Product_Supplied": "Smart Fitness Watch",
            "Fulfillment_Warehouse_Hub": "South Hub - Bengaluru",
            "Supplier_City": "Hyderabad",
            "Supplier_State_Country": "Telangana, India",
            "Lead_Time_Days": 2,
            "Reliability_Score": 4.92,
            "On_Time_Delivery_Rate_Pct": 99.0,
            "Min_Order_Quantity_MOQ": 40,
            "Payment_Terms": "Net 30 Days",
            "Contact_Email": "dispatch@synapsewear.com",
            "Contract_Status": "Active - Preferred Partner"
        },
        {
            "Supplier_ID": "SUP-WE-302",
            "Supplier_Name": "PulseBio Sensor Systems",
            "Category": "Wearables",
            "Primary_Product_Supplied": "Smart Fitness Watch",
            "Fulfillment_Warehouse_Hub": "West Hub - Mumbai",
            "Supplier_City": "Pune",
            "Supplier_State_Country": "Maharashtra, India",
            "Lead_Time_Days": 3,
            "Reliability_Score": 4.78,
            "On_Time_Delivery_Rate_Pct": 96.5,
            "Min_Order_Quantity_MOQ": 50,
            "Payment_Terms": "Net 30 Days",
            "Contact_Email": "sales@pulsebiosensors.com",
            "Contract_Status": "Active - Certified Supplier"
        },
        {
            "Supplier_ID": "SUP-FU-401",
            "Supplier_Name": "KraftWood Office Furnishings Co",
            "Category": "Furniture",
            "Primary_Product_Supplied": "Ergonomic Office Chair",
            "Fulfillment_Warehouse_Hub": "West Hub - Mumbai",
            "Supplier_City": "Mumbai",
            "Supplier_State_Country": "Maharashtra, India",
            "Lead_Time_Days": 5,
            "Reliability_Score": 4.70,
            "On_Time_Delivery_Rate_Pct": 95.0,
            "Min_Order_Quantity_MOQ": 15,
            "Payment_Terms": "Net 45 Days",
            "Contact_Email": "corporate@kraftwood.in",
            "Contract_Status": "Active - Preferred Partner"
        },
        {
            "Supplier_ID": "SUP-FU-402",
            "Supplier_Name": "ErgoSpine Industrial Designs",
            "Category": "Furniture",
            "Primary_Product_Supplied": "Ergonomic Office Chair",
            "Fulfillment_Warehouse_Hub": "Central Hub - Bhopal",
            "Supplier_City": "Indore",
            "Supplier_State_Country": "Madhya Pradesh, India",
            "Lead_Time_Days": 5,
            "Reliability_Score": 4.62,
            "On_Time_Delivery_Rate_Pct": 93.8,
            "Min_Order_Quantity_MOQ": 20,
            "Payment_Terms": "Net 60 Days",
            "Contact_Email": "supply@ergospine.com",
            "Contract_Status": "Active - Certified Supplier"
        },
        {
            "Supplier_ID": "SUP-AC-501",
            "Supplier_Name": "ProGamer Mechanical Peripherals",
            "Category": "Accessories",
            "Primary_Product_Supplied": "Mechanical Gaming Keyboard",
            "Fulfillment_Warehouse_Hub": "East Hub - Kolkata",
            "Supplier_City": "Kolkata",
            "Supplier_State_Country": "West Bengal, India",
            "Lead_Time_Days": 3,
            "Reliability_Score": 4.82,
            "On_Time_Delivery_Rate_Pct": 97.2,
            "Min_Order_Quantity_MOQ": 50,
            "Payment_Terms": "Net 30 Days",
            "Contact_Email": "wholesale@progamertech.com",
            "Contract_Status": "Active - Preferred Partner"
        },
        {
            "Supplier_ID": "SUP-AC-502",
            "Supplier_Name": "HyperCharge Inductive Systems",
            "Category": "Accessories",
            "Primary_Product_Supplied": "Wireless Charging Pad",
            "Fulfillment_Warehouse_Hub": "South Hub - Bengaluru",
            "Supplier_City": "Chennai",
            "Supplier_State_Country": "Tamil Nadu, India",
            "Lead_Time_Days": 2,
            "Reliability_Score": 4.95,
            "On_Time_Delivery_Rate_Pct": 99.4,
            "Min_Order_Quantity_MOQ": 100,
            "Payment_Terms": "Net 30 Days",
            "Contact_Email": "shipments@hypercharge.io",
            "Contract_Status": "Active - Preferred Partner"
        },
        {
            "Supplier_ID": "SUP-AC-503",
            "Supplier_Name": "VoltEdge Power Solutions",
            "Category": "Accessories",
            "Primary_Product_Supplied": "Wireless Charging Pad",
            "Fulfillment_Warehouse_Hub": "Central Hub - Bhopal",
            "Supplier_City": "Bhopal",
            "Supplier_State_Country": "Madhya Pradesh, India",
            "Lead_Time_Days": 3,
            "Reliability_Score": 4.68,
            "On_Time_Delivery_Rate_Pct": 94.6,
            "Min_Order_Quantity_MOQ": 80,
            "Payment_Terms": "Net 30 Days",
            "Contact_Email": "bhopal@voltedgepower.com",
            "Contract_Status": "Active - Certified Supplier"
        },
        {
            "Supplier_ID": "SUP-LOG-601",
            "Supplier_Name": "FastTrack Cargo & Freight Express",
            "Category": "Logistics & Transport",
            "Primary_Product_Supplied": "Multi-Modal Freight Logistics",
            "Fulfillment_Warehouse_Hub": "North Hub - New Delhi",
            "Supplier_City": "Gurugram",
            "Supplier_State_Country": "Haryana, India",
            "Lead_Time_Days": 2,
            "Reliability_Score": 4.91,
            "On_Time_Delivery_Rate_Pct": 98.7,
            "Min_Order_Quantity_MOQ": 50,
            "Payment_Terms": "Net 15 Days",
            "Contact_Email": "ops@fasttrackfreight.com",
            "Contract_Status": "Active - Strategic Alliance"
        },
        {
            "Supplier_ID": "SUP-LOG-602",
            "Supplier_Name": "TransPeninsula Supply Chain Logistics",
            "Category": "Logistics & Transport",
            "Primary_Product_Supplied": "Southern Regional Distribution",
            "Fulfillment_Warehouse_Hub": "South Hub - Bengaluru",
            "Supplier_City": "Bengaluru",
            "Supplier_State_Country": "Karnataka, India",
            "Lead_Time_Days": 2,
            "Reliability_Score": 4.89,
            "On_Time_Delivery_Rate_Pct": 98.2,
            "Min_Order_Quantity_MOQ": 50,
            "Payment_Terms": "Net 15 Days",
            "Contact_Email": "dispatch@transpeninsula.in",
            "Contract_Status": "Active - Strategic Alliance"
        },
        {
            "Supplier_ID": "SUP-PKG-701",
            "Supplier_Name": "EcoPack Sustainable Packaging Solutions",
            "Category": "Packaging Materials",
            "Primary_Product_Supplied": "Shock-Absorbing Molded Pulp & Cartons",
            "Fulfillment_Warehouse_Hub": "Central Hub - Bhopal",
            "Supplier_City": "Nagpur",
            "Supplier_State_Country": "Maharashtra, India",
            "Lead_Time_Days": 3,
            "Reliability_Score": 4.84,
            "On_Time_Delivery_Rate_Pct": 97.5,
            "Min_Order_Quantity_MOQ": 200,
            "Payment_Terms": "Net 30 Days",
            "Contact_Email": "procure@ecopacksolutions.in",
            "Contract_Status": "Active - Certified Supplier"
        }
    ]

    df_suppliers = pd.DataFrame(suppliers)
    path = os.path.join(DATASET_DIR, "suppliers_vendors.csv")
    df_suppliers.to_csv(path, index=False)
    print(f"[SUCCESS] Created {path} ({len(df_suppliers)} rows)")

if __name__ == "__main__":
    generate_inventory_csv()
    generate_promotions_csv()
    generate_stores_csv()
    generate_suppliers_csv()
