# Supply Chain Risk Intelligence: Dashboard UI/UX Wireframes

![Supply Chain Dashboard Mockup Layout](file:///C:/Users/Hp/.gemini/antigravity/brain/e9e5c577-8608-49a5-a898-d72df93f6e1b/supply_chain_dashboard_mockup_1783414057020.png)

A professional dashboard should feel like a premium software product, not just a collection of default charts. Follow this design guide to build a stunning, C-suite ready visual interface in Power BI.

---

## 1. Visual Style Guide & Theme

To stand out, we will use a **Sleek Cyber-Operations (Dark Glassmorphism)** theme. It reduces eye strain and makes critical colored alerts pop immediately.

### Color Palette (Hex Codes)
*   **Background (Canvas)**: `#0F172A` (Deep Navy Slate)
*   **Card Backgrounds**: `#1E293B` (Translucent Slate, with 10% transparency and a subtle light-grey border `#334155`)
*   **Text (Primary)**: `#F8FAFC` (Off-White)
*   **Text (Secondary)**: `#94A3B8` (Cool Grey)
*   **Accent Color (Primary)**: `#06B6D4` (Neon Teal/Cyan)
*   **KPI Indicators**:
    *   *Safe / Compliant*: `#10B981` (Emerald Green)
    *   *Warning / Moderate Risk*: `#F59E0B` (Amber)
    *   *Critical Risk / Failure*: `#EF4444` (Coral Red)

### Typography & Layout
*   **Font Family**: `Segoe UI` (default Power BI) or `Outfit` / `Inter` if importing custom fonts.
*   **Visual Spacing**: Leave a consistent **12px margin** between all visual containers.
*   **Visual Borders**: Set rounded corners to **8px** on all card containers to soften the interface.

---

## 2. Page 1 Layout: Supply Chain Control Tower
*   **Objective**: Real-time operational overview. Focuses on transit tracking, active delays, and quality metrics.

```
+-------------------------------------------------------------------------------------------------------------------+
|  [Logo] SUPPLY CHAIN RISK INTELLIGENCE                                            [Page 1] [Page 2] [Page 3] (Nav) |
+-------------------------------------------------------------------------------------------------------------------+
|  +--------------------+  +--------------------+  +--------------------+  +--------------------+                   |
|  | TOTAL PROCUREMENT  |  | ON-TIME IN-FULL    |  | ACTIVE SHIPMENTS   |  | DYNAMIC RISK FEEDS |                   |
|  |     $12.4M         |  |    88.5%  (Amber)  |  |      45 Units      |  | 8 Critical Alerts  |                   |
|  +--------------------+  +--------------------+  +--------------------+  +--------------------+                   |
+-------------------------------------------------------------------------------------------------------------------+
|                                                     |                                                             |
|  +-----------------------------------------------+  |  +-------------------------------------------------------+  |
|  | GEOGRAPHICAL CONTROL MAP (Azure Map Visual)   |  |  | ACTIVE TRANSIT BOTTLENECKS (Table)                    |  |
|  |                                               |  |  |                                                       |  |
|  |  - Displays active shipments in transit       |  |  | Ship ID | Supplier     | Route    | ETA     | Status  |  |
|  |    using latitude/longitude coordinates       |  |  |---------|--------------|----------|---------|---------|  |
|  |  - Bubble color: Red (Delayed), Teal (OK)     |  |  | SHP1005 | TaiTech Semi | Taiwan   | Jan 12  | Delayed |  |
|  |  - Size: Shipment Quantity                    |  |  | SHP1022 | Vietnam PCB  | S. China | Jan 17  | Critical|  |
|  |                                               |  |  | SHP1008 | Guadalajara  | Mex Rail | Jan 08  | On-Time |  |
|  |                                               |  |  +-------------------------------------------------------+  |
|  |                                               |  |                                                             |
|  |                                               |  |  +-------------------------------------------------------+  |
|  |                                               |  |  | DEFECT RATE BY CATEGORY (Clustered Bar Chart)         |  |
|  |                                               |  |  |                                                       |  |
|  |                                               |  |  | Displays defect% for chips, batteries, packaging etc. |  |
|  +-----------------------------------------------+  |  +-------------------------------------------------------+  |
|                                                     |                                                             |
+-------------------------------------------------------------------------------------------------------------------+
```

---

## 3. Page 2 Layout: Supplier Performance Ledger

![Supplier Ledger Dashboard Mockup Layout](file:///C:/Users/Hp/.gemini/antigravity/brain/e9e5c577-8608-49a5-a898-d72df93f6e1b/supplier_ledger_dashboard_mockup_1783421183962.png)

*   **Objective**: Auditing supplier health, pricing, and operational compliance.

```
+-------------------------------------------------------------------------------------------------------------------+
|  [Logo] SUPPLIER COMPLIANCE & RISK AUDIT                                          [Page 1] [Page 2] [Page 3] (Nav) |
+-------------------------------------------------------------------------------------------------------------------+
|  +-------------------------------------------------------------------------------------------------------------+  |
|  | SUPPLIER COMPLIANCE SCORECARD (Table with Conditional Formatting)                                           |  |
|  |                                                                                                             |  |
|  | Supplier Name      | Country | Spend ($)  | OTIF %  | Defect % | Lead Time | Volatility | Risk Score (0-100)|  |
|  |--------------------|---------|------------|---------|----------|-----------|------------|-------------------|  |
|  | TaiTech Semi       | Taiwan  | $4.5M      | 93.2%   | 1.1%     | 25.4 days | 4.2 days   | [ 34 ] (Teal)     |  |
|  | Shenzhen Battery   | China   | $2.1M      | 84.1%   | 1.8%     | 26.1 days | 7.1 days   | [ 62 ] (Amber)    |  |
|  | Vietnam PCB        | Vietnam | $0.8M      | 79.5%   | 6.2%     | 32.5 days | 9.8 days   | [ 84 ] (Red)      |  |
|  +-------------------------------------------------------------------------------------------------------------+  |
+-------------------------------------------------------------------------------------------------------------------+
|                                                     |                                                             |
|  +-----------------------------------------------+  |  +-------------------------------------------------------+  |
|  | STRATEGIC SPEND VS. RISK (Scatter Plot)       |  |  | TIME-SERIES LEAD TIME EROSION (Line Chart)            |  |
|  |                                               |  |  |                                                       |  |
|  |  X-Axis: Dynamic Risk Score (0 to 100)        |  |  |  - X-Axis: Year-Month                                 |  |
|  |  Y-Axis: Total Spend ($)                      |  |  |  - Y-Axis: Days                                       |  |
|  |  Size: Defect Quantity                        |  |  |  - Line 1: Promised Lead Time                         |  |
|  |  *Target*: Bottom-left is safe.               |  |  |  - Line 2: Actual Lead Time                           |  |
|  |           Top-right is extreme priority risk!  |  |  |  *Identifies suppliers whose transit performance is   |  |
|  |                                               |  |  |   eroding over time (gap widening)*                   |  |
|  +-----------------------------------------------+  |  +-------------------------------------------------------+  |
|                                                     |                                                             |
+-------------------------------------------------------------------------------------------------------------------+
```

---

## 4. Page 3 Layout: Disruption Simulator & Planner

![Disruption Simulator Dashboard Mockup Layout](file:///C:/Users/Hp/.gemini/antigravity/brain/e9e5c577-8608-49a5-a898-d72df93f6e1b/disruption_simulator_mockup_1783439160727.png)

*   **Objective**: Executive decision planner. Calculates financial impact of simulated disasters.

```
+-------------------------------------------------------------------------------------------------------------------+
|  [Logo] DISRUPTION SIMULATOR & MITIGATION ENGINE                                 [Page 1] [Page 2] [Page 3] (Nav) |
+-------------------------------------------------------------------------------------------------------------------+
|  +-----------------------------+  +--------------------+  +--------------------+  +--------------------+          |
|  |  DISRUPTION COUNTRY SLICER  |  | BASE MONTHLY REV   |  | REVENUE-AT-RISK    |  | NET REVENUE SAFE   |          |
|  |  [ Taiwan                v] |  |     $21.4M         |  |   $14.2M   (Red)   |  |     $7.2M  (Green) |          |
|  +-----------------------------+  +--------------------+  +--------------------+  +--------------------+          |
+-------------------------------------------------------------------------------------------------------------------+
|                                                     |                                                             |
|  +-----------------------------------------------+  |  +-------------------------------------------------------+  |
|  | REVENUE IMPACT BY FINISHED GOODS (Bar Chart)   |  |  | EXPOSED PRODUCTS & BACKUP PLANNER (Table)             |  |
|  |                                               |  |  |                                                       |  |
|  |  - Compares:                                  |  |  | Product Name | Monthly Revenue | Exposed? | Backup Status|  |
|  |    1. Baseline Revenue (Light grey)           |  |  |--------------|-----------------|----------|--------------|  |
|  |    2. Net Safe Revenue (Teal)                 |  |  | Sentinel Laptop| $6.74M        | Yes (Red)| Backup Avail.|  |
|  |  - Select Taiwan: Shows laptop & phone revenue|  |  | Apex Phone 15| $10.78M         | Yes (Red)| Backup Avail.|  |
|  |    drop dramatically due to display shortage. |  |  | Velo Smartwt.| $2.39M          | No       | Safe         |  |
|  |                                               |  |  | Nexus VR Head| $1.79M          | Yes (Red)| NO BACKUP!   |  |
|  +-----------------------------------------------+  |  +-------------------------------------------------------+  |
|                                                     |                                                             |
|                                                     |  +-------------------------------------------------------+  |
|                                                     |  | MITIGATION INSTRUCTIONS DIRECTIVE (Card)              |  |
|                                                     |  |                                                       |  |
|                                                     |  | "Disrupting Taiwan halts displays from Bay Area Opto. |  |
|                                                     |  |  Reroute displays to Guadalajara Glass (Mexico)       |  |
|                                                     |  |  immediately to rescue $17.5M in sales."             |  |
|                                                     |  +-------------------------------------------------------+  |
+-------------------------------------------------------------------------------------------------------------------+
```
