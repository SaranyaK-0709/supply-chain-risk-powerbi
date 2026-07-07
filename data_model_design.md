# Supply Chain Risk Intelligence: Data Model Design

A robust, optimized data model is the backbone of any professional Power BI report. For this project, we utilize a **Multi-Fact Star Schema** combined with a **Bridge Table** (Bill of Materials) to handle complex relationships between products, parts, and suppliers.

---

## 1. The Schema Diagram

```mermaid
erDiagram
    dim_suppliers ||--o{ fact_purchase_orders : "1:N (supplier_id)"
    dim_suppliers ||--o{ fact_shipments : "1:N (supplier_id)"
    dim_parts ||--o{ fact_purchase_orders : "1:N (part_id)"
    dim_parts ||--o{ fact_shipments : "1:N (part_id)"
    
    dim_parts ||--o{ fact_bom : "1:N (part_id)"
    dim_products ||--o{ fact_bom : "1:N (product_id)"
    
    dim_date ||--o{ fact_purchase_orders : "1:N (Active: order_date)"
    dim_date ||--o{ fact_purchase_orders : "1:N (Inactive: promised_date)"
    dim_date ||--o{ fact_purchase_orders : "1:N (Inactive: actual_delivery_date)"
    
    dim_date ||--o{ fact_shipments : "1:N (Active: ship_date)"
    dim_date ||--o{ fact_shipments : "1:N (Inactive: estimated_delivery_date)"
    
    dim_date ||--o{ fact_external_risk_feeds : "1:N (event_date)"
```

---

## 2. Table Specifications

### A. Dimensions (Socio-Economic & Catalog Entities)
*   **`dim_suppliers`**: Contains supplier profiles.
    *   *Primary Key*: `supplier_id`
    *   *Key Columns*: `name`, `country`, `region`, `category`, `backup_supplier_id`
    *   *Analytical Attributes*: `financial_score` (Altman Z-Score to evaluate bankruptcy risk), `reliability_rating` (contractual agreement base target).
*   **`dim_parts`**: Technical components details.
    *   *Primary Key*: `part_id`
    *   *Foreign Key*: `supplier_id` (links to primary source supplier)
    *   *Attributes*: `name`, `category`, `unit_cost`, `criticality` (`Critical`, `High`, `Medium`, `Low`).
*   **`dim_products`**: Finished goods sold to consumers.
    *   *Primary Key*: `product_id`
    *   *Attributes*: `name`, `retail_price`, `monthly_demand`.
*   **`dim_date` (Calendar)**: A generated table containing standard date intelligence fields (Year, Month, Quarter, Week, Day of Week, Fiscal Period). *See the DAX file for the auto-generation code.*

### B. Bridges & Cross-Filter Maps
*   **`fact_bom` (Bill of Materials)**: Resolves the relationship between Finished Products and raw Parts. A product requires multiple parts; a single part can belong to multiple products.
    *   *Composite Keys*: `product_id` + `part_id`
    *   *Value columns*: `quantity_required` (number of parts needed to build one finished unit).
    *   *Cross-filtering direction*: set to **Both** directions between `dim_products` and `fact_bom`, allowing part-level disruptions to filter product demand calculations.

### C. Facts (Transactions & Telemetry)
*   **`fact_purchase_orders`**: Procurement ledger containing orders placed over a 3-year period.
    *   *Keys*: `po_id`, `part_id`, `supplier_id`
    *   *Date Keys*: `order_date`, `promised_date`, `actual_delivery_date`
    *   *Metrics*: `quantity_ordered`, `quantity_received`, `quantity_defective`, `unit_cost`, `total_value`.
*   **`fact_shipments`**: Operational status of current active transit routes (simulated live "Control Tower" view).
    *   *Keys*: `shipment_id`, `part_id`, `supplier_id`
    *   *Dates*: `ship_date`, `estimated_delivery_date`
    *   *Telemetry*: `current_latitude`, `current_longitude` (used for maps).
    *   *Attributes*: `route_name`, `transport_mode` (`Ocean`, `Air`, `Rail`, `Road`), `status` (`On-Time`, `Delayed`), `risk_level`, `status_notes`, `shipment_quantity`.
*   **`fact_external_risk_feeds`**: Log of macroeconomic, weather, and geopolitical incidents.
    *   *Date Key*: `event_date`
    *   *Attributes*: `location`, `event_type`, `severity`, `description`.

---

## 3. Advanced Modeling Techniques Applied

### I. Role-Playing Date Relationships
In `fact_purchase_orders`, a single order has three distinct date fields. Creating three physical date tables would clutter the model. Instead, we create a single `dim_date` table and establish three relationships:
1.  **Active Relationship**: `dim_date[Date]` $\rightarrow$ `fact_purchase_orders[order_date]`
2.  **Inactive Relationship**: `dim_date[Date]` $\rightarrow$ `fact_purchase_orders[promised_date]`
3.  **Inactive Relationship**: `dim_date[Date]` $\rightarrow$ `fact_purchase_orders[actual_delivery_date]`

In our DAX calculations, when we want to calculate metrics based on when items actually arrived (e.g., historical delays), we use the DAX function `USERELATIONSHIP` to temporarily activate the secondary relation.

### II. Bill of Materials (BOM) Many-to-Many Propagation
By connecting `dim_products` $\rightarrow$ `fact_bom` $\leftarrow$ `dim_parts`, we build a bridge that lets us propagate a component failure up to a finished product.
*   **Scenario**: A shortage occurs in `PRT001` (Microcontrollers).
*   **Data Path**: Power BI filters `dim_parts` to `PRT001`. The filter flows down to `fact_bom`, selecting all rows with `PRT001`.
*   **Bidirectional Filter**: Because the relationship between `dim_products` and `fact_bom` is set to **Both**, the filter flows upwards to `dim_products`, identifying the products (`Sentinel Laptop`, `Apex Phone`, `Velo Smartwatch`, `Nexus VR`) that rely on this microcontroller.
*   This structure powers the **What-If Disruption Simulator**.
