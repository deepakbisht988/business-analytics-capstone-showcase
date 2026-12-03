
# Tableau Business Analytics & Executive Story Documentation

## 1. Project Overview

**Project:** AI-Powered Business Intelligence & Customer Analytics Platform  
**Tool:** Tableau Desktop  
**Development Workbook:** business_analytics_story_QA.twb  
**Final Presentation Workbook:** business_analytics_story.twb  
**Packaged Workbook:** business_analytics_story_final.twbx

### Objective
Develop an interactive Tableau analytics solution to analyze sales, customers, products, profitability, regional performance, and business growth.

The solution provides executive dashboards and a structured analytical story to support data-driven business decisions.

## 2. Data Sources

The Tableau workbook uses seven cleaned CSV datasets:

| Dataset | Expected Records |
|---|---:|
| regions | 10 |
| customers | 5,000 |
| products | 500 |
| employees | 100 |
| orders | 20,000 |
| order_items | 49,963 |
| payments | 20,000 |

Data is sourced from the project's `data/cleaned/` directory.

## 3. Data Model and Relationships

The workbook uses Tableau logical relationships.

| Primary Table | Related Table | Relationship Key | Cardinality |
|---|---|---|---|
| orders | order_items | order_id | One-to-many |
| orders | customers | customer_id | Many-to-one |
| orders | employees | employee_id | Many-to-one |
| orders | regions | region_id | Many-to-one |
| orders | payments | order_id | One-to-one |
| order_items | products | product_id | Many-to-one |

Referential integrity is configured conservatively as Some Records Match.

## 4. Advanced Calculations

The workbook includes:

- Fixed Level of Detail (LOD) expressions for customer lifetime sales and order counts.
- INCLUDE and EXCLUDE LOD expressions for customer and product analysis.
- Table calculations for running totals, percent of total, rankings, month-over-month changes, and moving averages.
- Parameter-driven business metric selection.
- Parameter-driven date-period selection.
- Product sales threshold analysis.
- Cohort retention calculations.
- Product sales and profit contribution calculations.
- Customer sales and profit concentration calculations.
- Monthly and year-over-year sales growth calculations.
- Order-level value, profit, units, and margin calculations.
- Customer spending segmentation.

## 5. Analytical Worksheets

The workbook includes analytical views for:

- Customer cohort retention.
- Customer sales and profit concentration.
- Regional customer concentration.
- Product sales and profit Pareto analysis.
- Product contribution summary.
- Monthly sales and profit trends.
- Monthly sales growth.
- Year-over-year growth.
- Sales seasonality and volatility.
- Order value distribution and box plot.
- Customer spending distribution.
- Monthly sales distribution.
- Product margin distribution.
- Order margin distribution.
- Statistical KPI summary.
- Other completed regional and geographic analysis views.

## 6. Executive Dashboards

### 6.1 Executive Overview

Provides an executive-level view of business performance, including sales, profit, profitability, order activity, and regional performance.

Includes interactive dashboard filters and actions, along with parameter-driven analysis where configured.

### 6.2 Customer & Product Intelligence

Focuses on customer retention, customer sales concentration, and product sales and profit contribution.

Includes cohort retention and customer/product analytical views.

### 6.3 Profitability & Growth

Contains:

- Product Margin Distribution.
- Order Margin Distribution.
- Monthly Sales Growth Analysis.
- Year over Year Growth Analysis.

Provides visibility into profitability variation and sales growth over time.

## 7. Tableau Executive Story

**Story Name:** Business Analytics Executive Story

The story contains four points:

1. Business Performance Overview.
2. Customer & Product Intelligence.
3. Profitability & Growth.
4. Business Insights & Conclusions.

The story reuses the completed dashboards and concludes with business insights and recommended actions.

## 8. Interactivity

The Tableau solution includes the configured interactive features:

- Order Date filtering.
- Region filtering.
- Category and Product filtering where relevant.
- Dashboard filter actions.
- Highlight actions.
- Parameter-driven business metric analysis.
- Parameter-driven date-period analysis.
- Dashboard navigation and story navigation.

## 9. Business Validation

The Tableau analysis was checked against previously validated project results.

| Metric | Validated Result |
|---|---:|
| Gross sales | ₹103,762,798.70 |
| Discounts | ₹5,977,453.49 |
| Net sales | ₹97,785,345.21 |
| Total cost | ₹75,605,175.12 |
| Total profit | ₹22,180,170.09 |
| Profit margin | 22.68% |
| Total orders | 20,000 |
| Average order value | Approx. ₹4,889.27 |
| Units sold | 150,148 |

### Payment Reconciliation

Total payment amount is ₹97,785,344.75, which is ₹0.46 below net sales.

This difference was retained and documented rather than artificially adjusted.

## 10. Quality Assurance

Completed QA checks include:

- Data source and relationship validation.
- Calculation and aggregation checks.
- Dashboard filter and action testing.
- Parameter control testing.
- Story navigation checks.
- Reconciliation against validated business results.
- Visual layout and readability review.

### Performance Recording Exception

Formal Tableau performance recording was intentionally skipped.

This is a documented limitation of the QA evidence. It does not mean that a formal performance recording was completed.

## 11. Deliverables

| Deliverable | Location |
|---|---|
| Development workbook | tableau/workbooks/business_analytics_story_QA.twb |
| Final presentation workbook | tableau/workbooks/business_analytics_story.twb |
| Packaged workbook | tableau/workbooks/business_analytics_story_final.twbx |
| Dashboard and story screenshots | tableau/screenshots/ |
| Dashboard PDF exports, if available | tableau/exports/ |
| Tableau documentation | documentation/10_tableau_analytical_story_documentation.md |

## 12. Conclusion

The Tableau solution provides an interactive analytical environment for understanding business performance, customer behavior, product contribution, profitability, and sales growth.

The three executive dashboards and four-point analytical story bring the completed analysis together in a presentation-ready format.

The final Tableau deliverables complement the project's Excel, SQL, Python, and Power BI components.
