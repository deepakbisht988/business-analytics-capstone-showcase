# Power BI Report Documentation

## 1. Project Overview

**Project:** AI-Powered Business Intelligence & Customer Analytics Platform  
**Report tool:** Microsoft Power BI  
**Report file:** `powerbi/business_analytics_report_and_dashboard.pbix`  
**Documentation status:** Draft — complete after final review

### Purpose

The Power BI report provides an interactive business intelligence view of sales, profitability, product performance, orders, and payments.

The report is designed to help users:
- Review overall business performance.
- Explore sales trends across time.
- Compare profitability across regions and product categories.
- Identify high-performing products.
- Review order and payment outcomes.
- Investigate selected regions and products through drill-through pages.

The report uses the project’s prepared data and validated analytical measures. It is a descriptive and diagnostic reporting solution; it does not claim that observed associations prove causation.

## 2. Power BI Data Model

### 2.1 Model tables

| Table | Role | Grain or purpose |
|---|---|---|
| `DimDate` | Date dimension | One row per calendar date |
| `DimCustomer` | Customer dimension | One row per customer |
| `DimProduct` | Product dimension | One row per product |
| `DimEmployee` | Employee dimension | One row per employee |
| `DimRegion` | Region dimension | One row per region |
| `FactSales` | Sales fact | One row per order line |
| `FactPayments` | Payment fact | One row per order/payment |
| `_Measures` | Measure storage | DAX measures |

### 2.2 Fact-table grain

`FactSales` contains order-line-level records. An order can contain multiple line items.

`FactPayments` contains one payment record per order in the validated dataset.

The two fact tables are kept separate. Payment amounts are not joined directly into the sales line-item fact because that could repeat a payment amount for every line item in an order.

### 2.3 Relationships

The model uses dimension-to-fact relationships with one-to-many cardinality and single-direction filtering.

- `DimCustomer` filters `FactSales` and `FactPayments`.
- `DimProduct` filters `FactSales`.
- `DimEmployee` filters `FactSales` and `FactPayments`.
- `DimRegion` filters `FactSales` and `FactPayments`.
- `DimDate` filters `FactSales` by order date and `FactPayments` by payment date.

The date relationships from `DimDate` to `FactSales[shipping_date]` and `FactSales[delivery_date]` are inactive. Measures can activate these relationships when analysis by shipping or delivery date is required.

There is no direct relationship between `FactSales` and `FactPayments`.

## 3. Report Pages

### 3.1 Executive Overview

**Purpose:** Provide a high-level management summary.

The page includes:
- Net Sales, Total Profit, Profit Margin, and Total Orders KPI cards.
- Monthly Net Sales Trend.
- Profit by Region.
- Net Sales by Product Category.
- Top 10 Products by Profit.
- Year, Region, and Category slicers.

### 3.2 Sales & Trends

**Purpose:** Examine sales performance over time and compare sales across business dimensions.

The page includes:
- Net Sales, Sales YoY %, Total Orders, and Average Order Value KPI cards.
- Monthly Net Sales Trend.
- Net Sales by Region.
- Net Sales by Product Category.
- Monthly Sales and Year-over-Year Growth matrix.

### 3.3 Profitability

**Purpose:** Compare profit and margin performance across regions, categories, and discount levels.

The page includes:
- Total Profit, Profit Margin, Total Cost, and Average Discount KPI cards.
- Profit by Region.
- Profit by Product Category.
- Profit Margin by Discount Band.
- Profitability by Region and Category matrix.

Discount-band comparisons are interpreted as observed associations. They do not, by themselves, establish that discounts caused a change in margin.

### 3.4 Product Performance

**Purpose:** Compare product performance across the product portfolio.

The page includes:
- Units Sold, Net Sales, Total Profit, and Profit Margin KPI cards.
- Top 10 Products by Profit.
- Category Sales and Profit.
- Top 10 Products by Units Sold.
- Product Portfolio Comparison table.

This page provides portfolio-level comparison. It does not duplicate the selected-product analysis on Product Detail.

### 3.5 Payments & Orders

**Purpose:** Review order status and recorded payment outcomes.

The page includes:
- Total Payment Amount, Successful Payment Amount, Successful Payment Rate, and Total Orders KPI cards.
- Orders by Status.
- Orders by Payment Status.
- Recorded Payment Amount by Status.
- Monthly Order and Payment Summary.

Order counts use distinct order IDs. Payment measures are sourced from `FactPayments` and are not added to sales line-item values.

### 3.6 Region Detail

**Purpose:** Provide a drill-through view for a selected region.

The page includes region-level KPIs, monthly sales and profit trends, category profitability, employee profit performance, and order-status analysis.

### 3.7 Product Detail

**Purpose:** Provide a drill-through view for a selected product.

The page includes selected-product KPIs, monthly sales and profit trends, regional sales, and monthly product performance.

### 3.8 Tooltip pages

The report includes two compact report-page tooltips:

- `Region Tooltip` — contextual region metrics and a monthly sales trend.
- `Product Tooltip` — contextual product metrics and a regional sales breakdown.

These tooltip pages provide quick hover information. They do not replace the Region Detail or Product Detail drill-through pages.

### 3.9 QA page

`QA - DAX Validation` is retained for development and measure validation. It is not intended as a normal business-facing report page.

## 4. Main DAX Measures

The report uses validated measures for sales, cost, profit, orders, units, customers, and payments.

| Measure | Definition or purpose |
|---|---|
| Gross Sales | Quantity multiplied by unit price, summed over sales lines |
| Total Discounts | Line gross sales multiplied by discount percentage |
| Net Sales | Gross Sales minus Total Discounts |
| Total Cost | Quantity multiplied by unit cost, summed over sales lines |
| Total Profit | Net Sales minus Total Cost |
| Profit Margin % | Total Profit divided by Net Sales |
| Total Orders | Distinct count of order IDs |
| Total Line Items | Count of sales fact rows |
| Total Units Sold | Sum of quantity |
| Unique Customers | Distinct count of customers with sales |
| Average Order Value | Net Sales divided by Total Orders |
| Average Discount % | Total Discounts divided by Gross Sales |
| Total Payment Amount | Sum of payment amounts from `FactPayments` |
| Successful Payment Amount | Payment amount filtered to Successful status |
| Successful Payment Count | Distinct orders with Successful payment status |
| Successful Payment Rate % | Successful payment count divided by distinct payment orders |

The model also includes time-intelligence, ranking, contribution, selected-value label, and dynamic-title measures used by report visuals.

## 5. Report Interactions

The report includes:

- Year, Region, and Category slicers on the main report pages.
- Single-select Year and multi-select Region/Category behavior.
- Page navigation across the five main report pages.
- Region and Product drill-through pages.
- Report-page tooltips for region and product visuals.
- Dynamic titles that respond to relevant selections.
- Conditional formatting for profitability comparisons.
- Data bars for product portfolio comparisons.

The report was tested for slicer response, navigation, drill-through, tooltip context, dynamic titles, conditional formatting, and unfiltered measure reconciliation.

## 6. Validation Results

The following unfiltered values were validated against the project’s Excel analysis and Power BI QA measures.

| Measure | Validated result |
|---|---:|
| Gross Sales | ₹103,762,798.70 |
| Total Discounts | ₹5,977,453.49 |
| Net Sales | ₹97,785,345.21 |
| Total Cost | ₹75,605,175.12 |
| Total Profit | ₹22,180,170.09 |
| Profit Margin | 22.68% |
| Total Orders | 20,000 |
| Total Line Items | 49,963 |
| Total Units Sold | 150,148 |
| Unique Customers | 4,919 |
| Average Order Value | ₹4,889.27 |
| Total Payment Amount | ₹97,785,344.75 |
| Successful Payment Amount | ₹78,940,396.04 |
| Successful Payment Count | 16,105 |
| Successful Payment Rate | 80.53% |

### Payment reconciliation note

The recorded payment total is ₹0.46 lower than Net Sales.

This difference is documented rather than forced to zero. Payment amount and Net Sales are separate measures sourced from different fact tables.

## 7. Interpretation and Limitations

- The report describes the prepared project dataset; it should not be presented as verified performance for a real company.
- Cancelled, returned, pending, failed, and refunded records are not automatically treated as data errors or financial losses.
- Discount-band comparisons show observed relationships and do not establish causation.
- A successful payment rate is a status-based metric; it should not be interpreted as a complete accounting reconciliation.
- Results depend on the data and business rules defined in this project.

## 8. Final Quality Assurance

The following checks were completed:

- [ ] Main report pages reviewed.
- [ ] Model relationships reviewed.
- [ ] Core measure totals reconciled.
- [ ] Slicers and visual interactions tested.
- [ ] Drill-through behavior tested.
- [ ] Report-page tooltips tested.
- [ ] Dynamic titles tested.
- [ ] Conditional formatting reviewed.
- [ ] Payment reconciliation variance documented.
- [ ] Final report file saved in the project.

Update the checklist only after confirming each item in the final report.

## 9. Deliverable

**Power BI report:** `powerbi/business_analytics_report_and_dashboard.pbix`

The report provides an interactive overview of sales, profitability, product performance, orders, and payments, with supporting drill-through and tooltip experiences.