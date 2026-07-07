# Global Supply Chain Risk Intelligence Dashboard

An interactive dark-themed Power BI dashboard built to track global logistics, audit supplier performance, and run "What-If" scenario simulations to calculate revenue exposure from supply chain disruptions.

---

## Dashboard Pages

### 1. Global Logistics Control Tower
*Tracks active shipments in transit, transport modes, and quality defect rates.*

`![Page 1: Control Tower](page1.png)`

### 2. Supplier Performance Ledger
*Evaluates supplier reliability (OTIF%), defect rates, and identifies high-risk vendors.*

`![Page 2: Supplier Ledger](page2.png)`

### 3. Disruption Simulator
*Simulates regional shutdowns (e.g. Taiwan, China) to calculate Revenue-at-Risk ($) and locate backup suppliers.*

`![Page 3: Disruption Simulator](page3.png)`

---

## Key Features
*   **What-If Simulator Slicer**: Dynamically calculate financial exposure ($) when a country is shut down.
*   **On-Time In-Full (OTIF) %**: Operational SLA tracking.
*   **Dynamic Supplier Risk Score**: A 0-100 score blending delivery delays, defect rates, and financial health (Altman Z-Score).
*   **Star Schema Model**: Connects transaction data (purchase orders, active shipments) using a Bill of Materials (BOM) bridge table.

---

## How to Open
1. Download **Power BI Desktop** (free).
2. Open the file **`Supply Chain Risk Intelligence.pbix`**.
3. All source data is located in the `data/` folder.
