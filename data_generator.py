import csv
import random
import os
import math
from datetime import datetime, timedelta

# Create data directory
output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
os.makedirs(output_dir, exist_ok=True)

# Set random seed for reproducibility
random.seed(42)

# Define reference data
SUPPLIERS = [
    {"supplier_id": "SUP001", "name": "TaiTech Semiconductor", "country": "Taiwan", "region": "APAC", "financial_score": 3.2, "reliability_rating": 0.92, "category": "Chips & Microcontrollers", "backup_id": "SUP002"},
    {"supplier_id": "SUP002", "name": "Seoul Microelectronics", "country": "South Korea", "region": "APAC", "financial_score": 2.8, "reliability_rating": 0.90, "category": "Chips & Microcontrollers", "backup_id": "SUP001"},
    {"supplier_id": "SUP003", "name": "Shenzhen Battery Corp", "country": "China", "region": "APAC", "financial_score": 1.9, "reliability_rating": 0.85, "category": "Power & Batteries", "backup_id": "SUP004"},
    {"supplier_id": "SUP004", "name": "Osaka Energy Cells", "country": "Japan", "region": "APAC", "financial_score": 3.6, "reliability_rating": 0.96, "category": "Power & Batteries", "backup_id": "SUP003"},
    {"supplier_id": "SUP005", "name": "Rhineland Precision Casting", "country": "Germany", "region": "EMEA", "financial_score": 3.1, "reliability_rating": 0.94, "category": "Chassis & Metals", "backup_id": "SUP006"},
    {"supplier_id": "SUP006", "name": "Pilsen Metalworks", "country": "Czech Republic", "region": "EMEA", "financial_score": 2.5, "reliability_rating": 0.88, "category": "Chassis & Metals", "backup_id": "SUP005"},
    {"supplier_id": "SUP007", "name": "Bay Area Optoelectronics", "country": "USA", "region": "AMER", "financial_score": 4.1, "reliability_rating": 0.97, "category": "Displays & Optics", "backup_id": "SUP008"},
    {"supplier_id": "SUP008", "name": "Guadalajara Glass Systems", "country": "Mexico", "region": "AMER", "financial_score": 2.3, "reliability_rating": 0.87, "category": "Displays & Optics", "backup_id": "SUP007"},
    {"supplier_id": "SUP009", "name": "Vietnam Circuit Boards", "country": "Vietnam", "region": "APAC", "financial_score": 1.7, "reliability_rating": 0.80, "category": "PCBs", "backup_id": "SUP010"},
    {"supplier_id": "SUP010", "name": "Bangalore Board Designs", "country": "India", "region": "APAC", "financial_score": 2.6, "reliability_rating": 0.89, "category": "PCBs", "backup_id": "SUP009"},
    {"supplier_id": "SUP011", "name": "Apex Packaging Solutions", "country": "USA", "region": "AMER", "financial_score": 3.5, "reliability_rating": 0.95, "category": "Packaging", "backup_id": "SUP012"},
    {"supplier_id": "SUP012", "name": "Sao Paulo Paper & Print", "country": "Brazil", "region": "AMER", "financial_score": 1.6, "reliability_rating": 0.76, "category": "Packaging", "backup_id": "SUP011"}
]

PARTS = [
    {"part_id": "PRT001", "name": "T-300 Microcontroller", "category": "Chips & Microcontrollers", "unit_cost": 45.0, "supplier_id": "SUP001", "criticality": "Critical"},
    {"part_id": "PRT002", "name": "S-100 Flash Memory", "category": "Chips & Microcontrollers", "unit_cost": 15.0, "supplier_id": "SUP002", "criticality": "High"},
    {"part_id": "PRT003", "name": "L-5000 Lithium Battery", "category": "Power & Batteries", "unit_cost": 28.5, "supplier_id": "SUP003", "criticality": "Critical"},
    {"part_id": "PRT004", "name": "Solid-State Power Module", "category": "Power & Batteries", "unit_cost": 50.0, "supplier_id": "SUP004", "criticality": "Critical"},
    {"part_id": "PRT005", "name": "Aluminum Unibody Case", "category": "Chassis & Metals", "unit_cost": 35.0, "supplier_id": "SUP005", "criticality": "Medium"},
    {"part_id": "PRT006", "name": "Steel Support Hinges", "category": "Chassis & Metals", "unit_cost": 8.0, "supplier_id": "SUP006", "criticality": "Low"},
    {"part_id": "PRT007", "name": "6.1-inch OLED Display", "category": "Displays & Optics", "unit_cost": 85.0, "supplier_id": "SUP007", "criticality": "Critical"},
    {"part_id": "PRT008", "name": "Camera Lens Module", "category": "Displays & Optics", "unit_cost": 42.0, "supplier_id": "SUP008", "criticality": "High"},
    {"part_id": "PRT009", "name": "8-Layer Motherboard PCB", "category": "PCBs", "unit_cost": 18.0, "supplier_id": "SUP009", "criticality": "High"},
    {"part_id": "PRT010", "name": "Flexible Connection Ribbon", "category": "PCBs", "unit_cost": 4.5, "supplier_id": "SUP010", "criticality": "Medium"},
    {"part_id": "PRT011", "name": "Recycled Retail Carton", "category": "Packaging", "unit_cost": 3.0, "supplier_id": "SUP011", "criticality": "Low"},
    {"part_id": "PRT012", "name": "Eco-Friendly Protective Sleeve", "category": "Packaging", "unit_cost": 1.2, "supplier_id": "SUP012", "criticality": "Low"}
]

PRODUCTS = [
    {"product_id": "PROD_SENTINEL", "name": "Sentinel Laptop Pro", "retail_price": 1499.0, "monthly_demand": 4500},
    {"product_id": "PROD_APEX", "name": "Apex Phone 15", "retail_price": 899.0, "monthly_demand": 12000},
    {"product_id": "PROD_VELO", "name": "Velo Smartwatch", "retail_price": 299.0, "monthly_demand": 8000},
    {"product_id": "PROD_NEXUS", "name": "Nexus VR Headset", "retail_price": 599.0, "monthly_demand": 3000}
]

# BOM mapping: product_id -> list of (part_id, quantity)
BOM = [
    # Sentinel Laptop
    ("PROD_SENTINEL", "PRT001", 1), # Microcontroller
    ("PROD_SENTINEL", "PRT002", 2), # Flash Memory
    ("PROD_SENTINEL", "PRT004", 1), # Power Module
    ("PROD_SENTINEL", "PRT005", 1), # Aluminum Case
    ("PROD_SENTINEL", "PRT006", 2), # Hinges
    ("PROD_SENTINEL", "PRT007", 1), # OLED Display
    ("PROD_SENTINEL", "PRT009", 1), # PCB
    ("PROD_SENTINEL", "PRT010", 3), # Ribbon Cables
    ("PROD_SENTINEL", "PRT011", 1), # Carton
    # Apex Phone
    ("PROD_APEX", "PRT001", 1),
    ("PROD_APEX", "PRT002", 1),
    ("PROD_APEX", "PRT003", 1), # Lithium Battery
    ("PROD_APEX", "PRT007", 1), # Display
    ("PROD_APEX", "PRT008", 2), # Lens Module
    ("PROD_APEX", "PRT009", 1),
    ("PROD_APEX", "PRT010", 2),
    ("PROD_APEX", "PRT011", 1),
    # Velo Smartwatch
    ("PROD_VELO", "PRT001", 1),
    ("PROD_VELO", "PRT003", 1),
    ("PROD_VELO", "PRT008", 1),
    ("PROD_VELO", "PRT010", 1),
    ("PROD_VELO", "PRT012", 1), # Protective sleeve
    # Nexus VR Headset
    ("PROD_NEXUS", "PRT001", 2),
    ("PROD_NEXUS", "PRT002", 2),
    ("PROD_NEXUS", "PRT004", 1),
    ("PROD_NEXUS", "PRT007", 2), # Dual Displays
    ("PROD_NEXUS", "PRT008", 4), # Multiple camera tracking lenses
    ("PROD_NEXUS", "PRT009", 2),
    ("PROD_NEXUS", "PRT010", 4),
    ("PROD_NEXUS", "PRT011", 1)
]

# Write Dimensions & BOM
def write_csv(filename, headers, rows):
    path = os.path.join(output_dir, filename)
    with open(path, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
    print(f"Generated {filename}")

# Generate Dimension files
write_csv('dim_suppliers.csv', 
          ['supplier_id', 'name', 'country', 'region', 'financial_score', 'reliability_rating', 'category', 'backup_supplier_id'],
          [[s['supplier_id'], s['name'], s['country'], s['region'], s['financial_score'], s['reliability_rating'], s['category'], s['backup_id']] for s in SUPPLIERS])

write_csv('dim_parts.csv', 
          ['part_id', 'name', 'category', 'unit_cost', 'supplier_id', 'criticality'],
          [[p['part_id'], p['name'], p['category'], p['unit_cost'], p['supplier_id'], p['criticality']] for p in PARTS])

write_csv('dim_products.csv', 
          ['product_id', 'name', 'retail_price', 'monthly_demand'],
          [[pr['product_id'], pr['name'], pr['retail_price'], pr['monthly_demand']] for pr in PRODUCTS])

write_csv('fact_bom.csv', 
          ['product_id', 'part_id', 'quantity_required'],
          [[b[0], b[1], b[2]] for b in BOM])

# Generate Purchase Orders (fact_purchase_orders)
# Date range: 2023-01-01 to 2025-12-31 (3 years)
start_date = datetime(2023, 1, 1)
end_date = datetime(2025, 12, 31)
total_days = (end_date - start_date).days

# Disruptions to inject (creating historical patterns)
# 1. Port strike in US West Coast: Oct 1, 2023 - Oct 20, 2023 (affects US/AMER deliveries by ocean)
# 2. Typhoon in Taiwan: Aug 12, 2024 - Aug 22, 2024 (affects Taiwan suppliers by 15-20 days)
# 3. Panama Canal Bottleneck: Jan 15, 2025 - Mar 15, 2025 (affects Asia to US East Coast shipping by 12-18 days)
# 4. Financial distress at Supplier 9 (Vietnam PCBs): Mid 2025 onwards (slow delays and 15% defect rate increase)

po_rows = []
po_id_counter = 100000

# We place orders every few days for each part depending on product demand
part_suppliers = {p['part_id']: p['supplier_id'] for p in PARTS}
part_costs = {p['part_id']: p['unit_cost'] for p in PARTS}

# Standard lead times per supplier region
lead_time_defaults = {
    "AMER": 5,   # Shortest transit to US factory
    "EMEA": 15,  # Moderate ocean/air
    "APAC": 25   # Long ocean transit
}

print("Generating Purchase Orders...")
for day_idx in range(total_days):
    current_date = start_date + timedelta(days=day_idx)
    
    # Place orders every Monday and Thursday
    if current_date.weekday() in [0, 3]:
        for part in PARTS:
            part_id = part['part_id']
            sup_id = part['supplier_id']
            sup_info = next(s for s in SUPPLIERS if s['supplier_id'] == sup_id)
            region = sup_info['region']
            
            # Determine order volume based on part demand
            # Sentinel: 4500/mo, Apex: 12000/mo, Velo: 8000/mo, Nexus: 3000/mo
            # Approximate usage rate per week (divided by 8 order cycles per month)
            base_qty = 0
            if part_id == 'PRT001': base_qty = 3500  # Microcontrollers (all products)
            elif part_id == 'PRT002': base_qty = 4000
            elif part_id == 'PRT003': base_qty = 2500  # Batteries (Phone/Watch)
            elif part_id == 'PRT004': base_qty = 1000  # Power modules
            elif part_id == 'PRT005': base_qty = 600   # Laptop cases
            elif part_id == 'PRT006': base_qty = 1200  # Hinges
            elif part_id == 'PRT007': base_qty = 3000  # OLED displays
            elif part_id == 'PRT008': base_qty = 4500  # Lenses
            elif part_id == 'PRT009': base_qty = 3000  # PCBs
            elif part_id == 'PRT010': base_qty = 5000  # Ribbons
            elif part_id == 'PRT011': base_qty = 2500  # Cartons
            elif part_id == 'PRT012': base_qty = 1000  # Protective sleeves
            
            # Add some random demand variance (+/- 15%)
            qty_ordered = int(base_qty * random.uniform(0.85, 1.15))
            if qty_ordered == 0:
                continue
                
            po_id = f"PO{po_id_counter}"
            po_id_counter += 1
            
            # Base parameters
            base_lead = lead_time_defaults[region]
            promised_lead = base_lead + random.randint(0, 3)
            promised_date = current_date + timedelta(days=promised_lead)
            
            # Calculate actual delivery days with risk and disruption factors
            actual_delay = 0
            
            # 1. Base supplier reliability penalty
            if random.random() > sup_info['reliability_rating']:
                actual_delay += random.randint(1, 7)
                
            # 2. Geopolitical/weather events
            # Disruption 1: US West Coast Port Strike (Oct 1 - Oct 20, 2023)
            if datetime(2023, 10, 1) <= current_date <= datetime(2023, 10, 20):
                if region == "AMER" and sup_info['country'] != "USA": # Mexico/Brazil deliveries delayed
                    actual_delay += random.randint(10, 15)
                elif region == "APAC": # Asia ocean freight blocked
                    actual_delay += random.randint(14, 25)
                    
            # Disruption 2: Taiwan Typhoon (Aug 12 - Aug 22, 2024)
            if datetime(2024, 8, 12) <= current_date <= datetime(2024, 8, 22):
                if sup_info['country'] == "Taiwan":
                    actual_delay += random.randint(12, 22)
                elif sup_info['country'] == "South Korea": # Region congestion
                    actual_delay += random.randint(4, 8)
                    
            # Disruption 3: Panama Canal Drought (Jan 15 - Mar 15, 2025)
            if datetime(2025, 1, 15) <= current_date <= datetime(2025, 3, 15):
                if region == "APAC": # Long transit delayed
                    actual_delay += random.randint(10, 18)
                    
            # Disruption 4: Supplier SUP009 (Vietnam PCBs) financial distress (mid 2025 onwards)
            if current_date >= datetime(2025, 6, 1) and sup_id == "SUP009":
                actual_delay += random.randint(8, 18) # Slowed lead times due to raw material cash shortages
                
            actual_lead = promised_lead + actual_delay
            actual_delivery_date = current_date + timedelta(days=actual_lead)
            
            # Short-shipments (Quantity Received vs Ordered)
            # Default fill rate: 98%
            fill_rate = 0.98
            if sup_id == "SUP009" and current_date >= datetime(2025, 6, 1):
                fill_rate = 0.85 # Cash crunch = lower stock fulfilment
            elif sup_id == "SUP003" and random.random() < 0.1:
                fill_rate = 0.90 # China battery occasionally short ships
                
            qty_received = qty_ordered
            if random.random() > fill_rate:
                qty_received = int(qty_ordered * random.uniform(0.85, 0.97))
                
            # Defect rates
            # Base defect: 0.5% - 2%
            base_defect_rate = 0.01
            if sup_id == "SUP012": # Brazil Packaging (lower quality)
                base_defect_rate = 0.04
            elif sup_id == "SUP009" and current_date >= datetime(2025, 6, 1):
                base_defect_rate = 0.06 # Quality slips during financial crisis
                
            defect_rate = base_defect_rate * random.uniform(0.8, 1.5)
            qty_defective = int(qty_received * defect_rate)
            
            # Unit Cost and Total Order Value
            unit_cost = part_costs[part_id]
            # Inflation adjustment (prices go up 3% per year starting 2024)
            if current_date.year == 2024:
                unit_cost *= 1.03
            elif current_date.year == 2025:
                unit_cost *= 1.06
            unit_cost = round(unit_cost, 2)
            total_value = round(qty_ordered * unit_cost, 2)
            
            po_rows.append([
                po_id, part_id, sup_id, 
                current_date.strftime('%Y-%m-%d'),
                promised_date.strftime('%Y-%m-%d'),
                actual_delivery_date.strftime('%Y-%m-%d'),
                qty_ordered, qty_received, qty_defective,
                unit_cost, total_value
            ])

write_csv('fact_purchase_orders.csv',
          ['po_id', 'part_id', 'supplier_id', 'order_date', 'promised_date', 'actual_delivery_date', 
           'quantity_ordered', 'quantity_received', 'quantity_defective', 'unit_cost', 'total_value'],
          po_rows)


# Generate Shipments (fact_shipments)
# These represent "active shipments in transit" as of TODAY (simulated today = 2026-01-05, just after our historical PO dates)
# Let's generate 45 active shipments in transit
print("Generating Active Shipments...")
shipment_rows = []
shipping_routes = [
    # (Route, Mode, Start Lat/Lon, End Lat/Lon)
    ("Taiwan Strait - Pacific - LA Port", "Ocean", 24.0, 121.0, 33.7, -118.2, "SUP001"),
    ("East China Sea - Pacific - LA Port", "Ocean", 31.2, 121.5, 33.7, -118.2, "SUP003"),
    ("Sea of Japan - Pacific - Seattle Port", "Ocean", 34.6, 135.5, 47.6, -122.3, "SUP004"),
    ("Rotterdam - Atlantic - NY Port", "Ocean", 51.9, 4.4, 40.7, -74.0, "SUP005"),
    ("Prague - Air - Chicago O'Hare", "Air", 50.1, 14.2, 41.9, -87.9, "SUP006"),
    ("Guadalajara - Rail - El Paso", "Rail", 20.6, -103.3, 31.7, -106.4, "SUP008"),
    ("South China Sea - Pacific - LA Port", "Ocean", 10.8, 106.6, 33.7, -118.2, "SUP009"),
    ("Bangalore - Air - San Francisco", "Air", 12.9, 77.5, 37.6, -122.3, "SUP010"),
    ("Sao Paulo - Ocean - Miami Port", "Ocean", -23.5, -46.6, 25.7, -80.1, "SUP012")
]

simulated_today = datetime(2026, 1, 5)

for i in range(1, 46):
    ship_id = f"SHP{1000 + i}"
    route_choice = random.choice(shipping_routes)
    route_name, mode, start_lat, start_lon, end_lat, end_lon, sup_id = route_choice
    
    # Random parts in shipment
    parts_from_sup = [p for p in PARTS if p['supplier_id'] == sup_id]
    if not parts_from_sup:
        part_id = "PRT001"
    else:
        part_id = random.choice(parts_from_sup)['part_id']
        
    qty = random.randint(1000, 8000)
    
    # Shipment timestamps
    ship_date = simulated_today - timedelta(days=random.randint(2, 22))
    est_transit = 25 if mode == "Ocean" else 5
    eta_date = ship_date + timedelta(days=est_transit)
    
    # Calculate current location (interpolated percentage of completion)
    days_elapsed = (simulated_today - ship_date).days
    progress = min(days_elapsed / est_transit, 0.95) # cap at 95% if still in transit
    
    current_lat = round(start_lat + (end_lat - start_lat) * progress, 4)
    current_lon = round(start_lon + (end_lon - start_lon) * progress, 4)
    
    # Randomly assign status & delay risks
    status = "On-Time"
    risk_level = "Low"
    notes = "Transit proceeding normally"
    
    # Add localized risk triggers
    if i in [5, 12, 28]: # Suez/Panama route issue simulation
        status = "Delayed"
        risk_level = "High"
        notes = "Route Detour: Port congestion"
        eta_date += timedelta(days=7)
    elif i in [8, 19]:
        status = "Delayed"
        risk_level = "Medium"
        notes = "Weather Delay: Severe seas"
        eta_date += timedelta(days=3)
    elif i in [22, 37] and sup_id == "SUP009":
        status = "Delayed"
        risk_level = "Critical"
        notes = "Customs Hold: Document discrepancies"
        eta_date += timedelta(days=12)
        
    shipment_rows.append([
        ship_id, part_id, sup_id, route_name, mode,
        ship_date.strftime('%Y-%m-%d'),
        eta_date.strftime('%Y-%m-%d'),
        status, risk_level, current_lat, current_lon, notes, qty
    ])

write_csv('fact_shipments.csv',
          ['shipment_id', 'part_id', 'supplier_id', 'route_name', 'transport_mode', 
           'ship_date', 'estimated_delivery_date', 'status', 'risk_level', 
           'current_latitude', 'current_longitude', 'status_notes', 'shipment_quantity'],
          shipment_rows)


# Generate External Risk Feeds (fact_external_risk_feeds)
# Historical log of risk incidents
print("Generating External Risk Feed Log...")
risk_events = [
    # Date, Location, Event Type, Severity, Description
    ("2023-04-12", "South China Sea", "Weather", "Medium", "Tropical storm causes shipping delays across APAC routes."),
    ("2023-10-01", "US West Coast Ports", "Labor Dispute", "High", "Port labor strike shuts down ocean cargo terminals for 20 days."),
    ("2024-03-08", "Global Semiconductor Sector", "Market Supply", "Medium", "Silicon shortage leads to component price hikes of 3-5%."),
    ("2024-08-12", "Taiwan Strait", "Weather", "High", "Typhoon Gaemi forces closures of major shipping lanes and ports."),
    ("2024-11-20", "Red Sea", "Geopolitical", "Critical", "Cargo ship diversions around Africa add 10-14 days to EMEA shipments."),
    ("2025-01-15", "Panama Canal", "Climate Drought", "High", "Water levels reduce daily ship crossings, delaying APAC to US East Coast shipping."),
    ("2025-06-01", "Vietnam Manufacturing Hubs", "Supplier Finance", "Medium", "Credit crunch at local component factories triggers delivery slowdowns."),
    ("2025-10-18", "Germany Industrial Grid", "Energy Cost", "Medium", "Electricity price spike forces temporary shifts in foundry schedules.")
]

write_csv('fact_external_risk_feeds.csv',
          ['event_date', 'location', 'event_type', 'severity', 'description'],
          risk_events)

print("\n--- All supply chain data generated successfully in data/ directory! ---")
print("Move on to modeling and DAX configuration.")
