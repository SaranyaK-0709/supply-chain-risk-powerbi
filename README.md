# Global Supply Chain Risk Intelligence & Disruption Simulator

Welcome to your professional Power BI portfolio project! This repository contains all the assets, data engineering scripts, and documentation required to build an executive-level **Supply Chain Risk Intelligence Command Center**.

This project is specifically designed to demonstrate **enterprise-grade data modeling, advanced DAX time-intelligence, multi-fact schemas, and interactive what-if forecasting** to prospective employers.

---

## Project Structure

*   `data/` - Subfolder containing generated CSV datasets (Customers, Suppliers, Products, BOM, Purchase Orders, Shipments, Risk Feeds).
*   `data_generator.py` - Python script used to synthesize the CSV datasets with realistic business trends and disruption variables.
*   [data_model_design.md](file:///C:/Users/Hp/.gemini/antigravity/scratch/powerbi-supply-chain-risk/data_model_design.md) - Detailed guide for setting up the Star Schema and table relationships.
*   [dax_measures.md](file:///C:/Users/Hp/.gemini/antigravity/scratch/powerbi-supply-chain-risk/dax_measures.md) - Complete code library for the DAX measures, calendar table, and simulator logic.
*   [dashboard_wireframes.md](file:///C:/Users/Hp/.gemini/antigravity/scratch/powerbi-supply-chain-risk/dashboard_wireframes.md) - UI/UX styling rules and structural layouts for the 3 report pages.

---

## Step-by-Step Build Guide

### Phase 1: Set Up & Data Import
1.  **Open Power BI Desktop**.
2.  Click **Get Data** $\rightarrow$ **Text/CSV**.
3.  Navigate to the `data/` folder in your workspace and import the following 7 files:
    *   `dim_suppliers.csv`
    *   `dim_parts.csv`
    *   `dim_products.csv`
    *   `fact_bom.csv`
    *   `fact_purchase_orders.csv`
    *   `fact_shipments.csv`
    *   `fact_external_risk_feeds.csv`
4.  In the Power Query Editor, verify that the column types are correctly detected:
    *   IDs and codes (e.g., `supplier_id`, `po_id`) should be **Text**.
    *   Quantities and counts should be **Whole Number**.
    *   Amounts (`unit_cost`, `total_value`, `retail_price`) should be **Decimal Number** or **Fixed Decimal Number** (Currency).
    *   Dates (e.g., `order_date`, `promised_date`) should be **Date**.
5.  Click **Close & Apply**.

### Phase 2: Establish the Data Model
1.  Go to the **Model View** (left-hand sidebar).
2.  Arrange your tables in a Star Schema format (dimensions on top, facts on the bottom).
3.  Drag and drop fields to create the relationships specified in [data_model_design.md](file:///C:/Users/Hp/.gemini/antigravity/scratch/powerbi-supply-chain-risk/data_model_design.md).
4.  **Critical Modeling Step**: Double-click the relationship line between `dim_products` and `fact_bom`. Change the **Cross filter direction** from *Single* to **Both**. This allows component disruptions to filter product queries.

### Phase 3: Create the Date Table & DAX Measures
1.  Go to **Modeling** $\rightarrow$ **New Table** and paste the dynamic date table script from [dax_measures.md](file:///C:/Users/Hp/.gemini/antigravity/scratch/powerbi-supply-chain-risk/dax_measures.md) to create the `Dim_Date` table.
2.  Connect `Dim_Date[Date]` to `fact_purchase_orders[order_date]` (active relationship). Connect it also to `promised_date` and `actual_delivery_date` (these will automatically be dotted lines, indicating inactive relationships).
3.  Right-click `Dim_Date` and select **Mark as date table**.
4.  Create a blank table to hold your measures: Click **Enter Data** $\rightarrow$ name the table `_Measures` $\rightarrow$ click Load.
5.  Select `_Measures`, click **New Measure**, and paste the measures from [dax_measures.md](file:///C:/Users/Hp/.gemini/antigravity/scratch/powerbi-supply-chain-risk/dax_measures.md). 
6.  Once you add your first measure, delete the empty "Column 1" from the table so that the `_Measures` folder moves to the top of your fields list with a calculator icon.
7.  **Create the Disruption Table**: Go to **Modeling** $\rightarrow$ **New Table** and paste the code from *Step 5a* of [dax_measures.md](file:///C:/Users/Hp/.gemini/antigravity/scratch/powerbi-supply-chain-risk/dax_measures.md) to generate the disconnected country table.

### Phase 4: Construct the Dashboard UI
1.  Apply the dark slate canvas theme: Select the canvas background, set color to `#0F172A`, and opacity to `0%`.
2.  Add a top header ribbon with your dashboard title and navigation buttons.
3.  Construct **Page 1 (Control Tower)**, **Page 2 (Supplier Ledger)**, and **Page 3 (What-If Disruption Simulator)** using the wireframes in [dashboard_wireframes.md](file:///C:/Users/Hp/.gemini/antigravity/scratch/powerbi-supply-chain-risk/dashboard_wireframes.md) as a blueprint.
4.  Configure conditional formatting on tables: e.g., colour Supplier Risk Scores red if they are $> 70$, orange if $> 40$, and green otherwise.

---

## Portfolio Write-Up Template (For your GitHub / LinkedIn)

Copy-paste this markdown template into your GitHub portfolio repository's main `README.md` once you publish the project:

```markdown
# Portfolio Project: Global Supply Chain Risk Intelligence & Disruption Simulator

## Executive Summary
This interactive Power BI project acts as a strategic early-warning system and financial simulator designed to manage supply chain risks for a global electronics manufacturer. By integrating traditional operational procurement metrics with external risk telemetry and a custom What-If scenario engine, this dashboard allows C-suite executives to model geographic disruptions (e.g., port closures, labor strikes, weather disasters) and instantly calculate financial exposure.

### Key Business Insights Discovered:
1.  **Vulnerability Bottleneck**: 66.4% of total company revenue is exposed to disruptions originating in Taiwan due to sole-source reliance on `SUP001` (TaiTech Semiconductor) for microchips.
2.  **Slipping Supplier Performance**: `SUP009` (Vietnam PCBs) showed a 22% drop in OTIF% and a 300% surge in defect rates starting in mid-2025, correlating with financial distress (Altman Z-Score of 1.7).
3.  **Active Transit Bottlenecks**: Identified 7 ocean shipments carrying over 32k units currently delayed due to congestion in the Panama Canal, enabling managers to reroute upcoming shipments via air freight or West Coast rail.

## Technical Architecture & Schema
The dashboard runs on a multi-fact star schema optimized for fast querying and complex filter propagation.

*   **Data Model**: 3 Dimensions (`dim_suppliers`, `dim_parts`, `dim_products`), 1 Date Dimension (`dim_date`), 1 Bridge Table (`fact_bom`), and 3 Fact Tables (`fact_purchase_orders`, `fact_shipments`, `fact_external_risk_feeds`).
*   **Active vs. Inactive Relationships**: Leveraged `USERELATIONSHIP` in DAX to handle multiple dates (Order, Promised, Actual Delivery) without duplicating date tables.
*   **Bidirectional Cross-Filtering**: Configured bidirectional filtering on the Bill of Materials (BOM) bridge to propagate raw component shortages upward to estimate finished product revenue losses.
*   **Scenario Modeling**: Built a disconnected parameter table (`Sim_Disrupted_Country`) to drive dynamic "What-If" calculations without modifying the underlying database.

## Key DAX Calculations
*   **OTIF (On-Time In-Full) %**: Evaluates whether orders arrive on-time and complete.
*   **Dynamic Supplier Risk Score**: A weighted index combining operational delivery (OTIF), product quality (Defects), and financial health (Altman Z-Score).
*   **Revenue-at-Risk ($)**: A query-time calculated measure that traces affected parts up through the BOM to isolate and sum up the revenue of affected finished products.
```
