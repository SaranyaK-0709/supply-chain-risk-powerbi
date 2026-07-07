# Supply Chain Risk Intelligence: Advanced DAX Measures

This file contains the complete repository of formulas and metrics for your Power BI project. These measures are organized by analytical area and include comments explaining how the logic operates.

---

## 1. Dynamic Date Dimension Table (DAX Calendar)
Create this table by going to **Modeling** $\rightarrow$ **New Table** in Power BI, and paste the following code:

```dax
Dim_Date = 
VAR MinDate = DATE(2023, 1, 1)
VAR MaxDate = DATE(2026, 12, 31)
RETURN
ADDCOLUMNS (
    CALENDAR (MinDate, MaxDate),
    "Year", YEAR([Date]),
    "Quarter", "Q" & FORMAT([Date], "Q"),
    "Month Name", FORMAT([Date], "mmmm"),
    "Month Number", MONTH([Date]),
    "Month-Year", FORMAT([Date], "mmm-yyyy"),
    "Month-Year Sort", YEAR([Date]) * 100 + MONTH([Date]),
    "Week Number", WEEKNUM([Date]),
    "Day of Week", FORMAT([Date], "dddd"),
    "Day of Week Sort", WEEKDAY([Date], 2), # 1 = Monday
    "Is Weekend", IF(WEEKDAY([Date], 2) IN {6, 7}, "Weekend", "Weekday")
)
```
> [!IMPORTANT]
> Mark this table as a **Date Table** in Power BI (Right-click `Dim_Date` $\rightarrow$ **Mark as date table**).

---

## 2. Standard Procurement Metrics

### Total Purchase Orders
```dax
Total_POs = COUNTROWS(fact_purchase_orders)
```

### Total Procurement Spend
```dax
Total_Spend = SUM(fact_purchase_orders[total_value])
```

### Quality Defect Rate %
```dax
Defect_Rate_Pct = 
DIVIDE(
    SUM(fact_purchase_orders[quantity_defective]),
    SUM(fact_purchase_orders[quantity_received]),
    0
)
```

---

## 3. Operational Performance & SLA (OTIF)

### On-Time In-Full (OTIF) Orders Count
An order is considered OTIF only if:
1. It arrives **on or before** the promised date.
2. The quantity received is **equal to or greater than** the quantity ordered.

```dax
OTIF_Orders = 
CALCULATE(
    COUNTROWS(fact_purchase_orders),
    FILTER(
        fact_purchase_orders,
        fact_purchase_orders[actual_delivery_date] <= fact_purchase_orders[promised_date] &&
        fact_purchase_orders[quantity_received] >= fact_purchase_orders[quantity_ordered]
    )
)
```

### OTIF % (On-Time In-Full Ratio)
```dax
OTIF_Pct = DIVIDE([OTIF_Orders], [Total_POs], 0)
```

### Average Actual Lead Time (Days)
We use `USERELATIONSHIP` here to analyze lead time based on the active `order_date` relationship while computing difference to `actual_delivery_date`.
```dax
Avg_Lead_Time = 
AVERAGEX(
    fact_purchase_orders,
    VALUE(fact_purchase_orders[actual_delivery_date] - fact_purchase_orders[order_date])
)
```

### Lead Time Volatility (Standard Deviation)
High lead time standard deviation represents an unstable and risky supplier.
```dax
Lead_Time_Volatility = 
STDEVX.S(
    fact_purchase_orders,
    VALUE(fact_purchase_orders[actual_delivery_date] - fact_purchase_orders[order_date])
)
```

---

## 4. Dynamic Supplier Risk Scoring
We build a dynamic, weighted **Risk Score (0 to 100)** for each supplier. This score is calculated on the fly as filters are applied.

**Weights**:
*   *OTIF Penalty*: 40% (high failure = high risk)
*   *Defect Rate Penalty*: 30% (high defects = high risk)
*   *Financial Risk (Altman Z-Score)*: 30% (Z-Score < 1.8 indicates bankruptcy distress)

```dax
Supplier_Risk_Score = 
VAR AvgOTIF = [OTIF_Pct]
VAR AvgDefects = [Defect_Rate_Pct]
VAR AltmanZ = AVERAGE(dim_suppliers[financial_score])

-- 1. OTIF Penalty (0 to 40)
VAR OTIF_Penalty = (1 - AvgOTIF) * 40

-- 2. Defect Penalty (0 to 30, capped at 10% defects max penalty)
VAR Defect_Penalty = MIN(AvgDefects / 0.10, 1) * 30

-- 3. Financial Distress Penalty (0 to 30)
VAR Finance_Penalty = 
    IF(AltmanZ < 1.8, 30, 
        IF(AltmanZ < 3.0, 10, 0)
    )

-- 4. Calculate Combined Score
VAR Combined_Score = OTIF_Penalty + Defect_Penalty + Finance_Penalty
RETURN
    IF(ISBLANK(AvgOTIF), BLANK(), Combined_Score)
```

---

## 5. What-If Disruption Simulator (Revenue-at-Risk)

To build the simulator, we create a **Disconnected Parameter Table** that holds selection options (e.g., countries or specific suppliers to disrupt). Since it has no relationships to the rest of the model, we use DAX to force the logic.

### Step 5a: Create Disruption Parameter Table
Go to **Modeling** $\rightarrow$ **New Table** and paste:

```dax
Sim_Disrupted_Country = 
DISTINCT(dim_suppliers[country])
```
Add a slicer to Page 3 of the report using `Sim_Disrupted_Country[country]`.

### Step 5b: What-If Calculations

### Baseline Projected Revenue (Monthly)
Calculates the total revenue generated if all products meet their monthly sales demand target.
```dax
Baseline_Monthly_Revenue = 
SUMX(
    dim_products,
    dim_products[monthly_demand] * dim_products[retail_price]
)
```

### Revenue-at-Risk ($)
This measure tracks which parts come from the disrupted country. It then uses the Bill of Materials (BOM) to find all finished products that depend on those parts and sums up their revenue.

```dax
Revenue_at_Risk = 
-- Get the country selected in the Disruption Slicer
VAR SelectedDisruptedCountry = SELECTEDVALUE(Sim_Disrupted_Country[country])
RETURN
    IF(
        ISBLANK(SelectedDisruptedCountry),
        0,
        -- Find all finished products affected
        SUMX(
            dim_products,
            VAR ProductID = dim_products[product_id]
            
            -- Check if this product uses ANY parts supplied by the disrupted country
            VAR HasAffectedParts = 
                CALCULATE(
                    COUNTROWS(fact_bom),
                    RELATED(dim_parts[supplier_id]) IN 
                        CALCULATETABLE(
                            VALUES(dim_suppliers[supplier_id]),
                            dim_suppliers[country] = SelectedDisruptedCountry
                        ),
                    fact_bom[product_id] = ProductID
                )
            RETURN
                -- If it has affected parts, its entire revenue is at risk
                IF(HasAffectedParts > 0, dim_products[monthly_demand] * dim_products[retail_price], 0)
        )
    )
```

### Risk Exposure % (Relative Impact)
```dax
Risk_Exposure_Pct = DIVIDE([Revenue_at_Risk], [Baseline_Monthly_Revenue], 0)
```

### Mitigation Priority Alert
Flags products that are highly critical, have a high revenue at risk, and do not have an active backup supplier.
```dax
Mitigation_Action_Flag = 
VAR Exposure = [Risk_Exposure_Pct]
RETURN
    IF(
        Exposure = 0, "Safe",
        IF(
            CALCULATE(
                COUNTROWS(dim_suppliers),
                ISBLANK(dim_suppliers[backup_supplier_id]) || dim_suppliers[backup_supplier_id] = ""
            ) > 0,
            "⚠️ CRITICAL - NO BACKUP SUPPLIER",
            "⚡ REROUTE - BACKUP AVAILABLE"
        )
    )
```
