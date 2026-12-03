# Excel Business Analysis

## Project: AI-Powered Business Intelligence & Customer Analytics Platform

## 1. Purpose

The Excel analysis phase converts the project's cleaned business data into validated business calculations, segment-level analysis, exception checks, and a management report.

The workbook is `business_analysis.xlsx`. It supports the wider analytics workflow by providing a traceable analysis layer between the MySQL business analysis and the Power BI dashboard phase.

The objectives are to:

- Organize the project data into structured Excel tables.
- Calculate and reconcile business performance measures.
- Analyze regional, category, employee, and customer performance.
- Examine discount-related profitability patterns.
- Identify areas that merit further investigation.
- Prepare a management-facing report supported by validated totals.

## 2. Position in the Project Workflow

The Excel phase follows Python-based data generation, cleaning, feature engineering, exploratory data analysis, statistical analysis, and MySQL business analysis.

The project workflow is:

1. Generate and prepare the project data using Python.
2. Store and analyze the relational data using MySQL.
3. Perform detailed business calculations and segmentation in Excel.
4. Document and validate the Excel results.
5. Build Power BI dashboards using the established business definitions.
6. Continue with the remaining project components defined in the capstone outline.

Excel is used for business analysis and reporting; it does not replace the Python data preparation or MySQL relational analysis stages.

## 3. Workbook Structure

### 3.1 Source data worksheets

| Worksheet | Excel table | Purpose |
|---|---|---|
| `02_Raw_Orders` | `tblOrders` | Order-level records and order status |
| `03_Raw_Order_Items` | `tblOrderItems` | Individual product lines associated with orders |
| `04_Raw_Customers` | `tblCustomers` | Customer attributes |
| `05_Raw_Products` | `tblProducts` | Product, category, and pricing attributes |
| `06_Raw_Employees` | `tblEmployees` | Employee reference data |
| `07_Raw_Regions` | `tblRegions` | Region reference data |
| `08_Raw_Payments` | `tblPayments` | Payment records and payment status |

These worksheets form the workbook's source layer. Their records are used by the downstream calculation and analysis worksheets.

Expected source record counts are:

- Regions: 10
- Customers: 5,000
- Products: 500
- Employees: 100
- Orders: 20,000
- Order items: 49,963
- Payments: 20,000

These are the expected counts for the current project dataset. Recheck them if the source data is regenerated or replaced.

### 3.2 Business analysis worksheets

| Worksheet | Responsibility |
|---|---|
| `10_Business_Calculations` | Business calculations, reconciliations, data-quality checks, pricing exceptions, discount and margin analysis, order/payment risk checks, and management exception tracking |
| `11_Pivot_Source` | Line-item-level analytical source used for PivotTable analysis |
| `12_Region_Analysis` | Regional sales, profit, cost, gross revenue, and discount analysis |
| `13_Category_Analysis` | Product-category sales, profit, cost, gross revenue, and discount analysis |
| `14_Employee_Analysis` | Employee-level sales, profit, cost, line-item activity, margin, rank, and review indicators |
| `15_Customer_Analysis` | Customer-level value and purchasing-pattern analysis |
| `16_Management_Report` | Executive summary, business highlights, management action plan, methodology, limitations, and report validation |

## 4. Analytical Data Structure

The `11_Pivot_Source` worksheet contains 49,963 order-item records. The analytical grain is the individual order line, rather than one row per order or one row per customer.

Its fields include order date and status, customer ID, employee ID, product ID and name, category, quantity, unit price, discount, gross revenue, discount amount, net sales, unit cost, total cost, profit, region ID and name, profit margin, and a source check.

This grain allows the analysis to aggregate product-line results by region, category, employee, and customer-related dimensions where the required identifiers are available.

**Important:** An order can contain multiple order items. Therefore, counting rows in the PivotTable source measures line items, not distinct orders. Employee activity counts in `14_Employee_Analysis` are line-item counts and must not be described as unique order counts.

## 5. Business Definitions

The following definitions are used in the management report and must remain consistent in subsequent dashboards.

### Gross revenue

Gross revenue is the revenue before the recorded discount amount, according to the project's validated sales calculations.

### Discount amount

The monetary discount applied to the relevant order item, aggregated across the selected reporting scope.

### Net sales

Net sales are calculated as:

`Net Sales = Gross Revenue - Discount Amount`

### Total cost

Total cost is the aggregate cost associated with the sold quantities, according to the project's existing calculation logic.

### Profit

Profit is calculated as:

`Profit = Net Sales - Total Cost`

### Profit margin

Profit margin is calculated as:

`Profit Margin = Profit / Net Sales`

The overall project margin of 22.68% is the benchmark used for the documented regional and category comparisons. It is a descriptive comparison threshold, not an independently established industry standard.

### Average order value

Average order value is net sales divided by the number of qualifying orders, using a consistent order-counting rule:

`AOV = Net Sales / Number of Orders`

The reported overall average order value is approximately ₹4,889.27.

## 6. Company-Level Results

The completed Excel analysis produced the following validated business totals.

| Measure | Result |
|---|---:|
| Gross revenue | ₹103,762,798.70 |
| Discount amount | ₹5,977,453.49 |
| Net sales | ₹97,785,345.21 |
| Total cost | ₹75,605,175.12 |
| Total profit | ₹22,180,170.09 |
| Profit margin | 22.68% |
| Total orders | 20,000 |
| Order-item records | 49,963 |
| Average order value | Approximately ₹4,889.27 |

These figures describe the current project dataset. They should not be represented as verified results from a real commercial organization.

## 7. Regional Analysis

The `12_Region_Analysis` worksheet aggregates net sales, profit, total cost, gross revenue, and discount amount by region.

### Key finding

Ahmedabad ranked first in both net sales and total profit.

- Net sales: ₹10,664,184.31
- Profit: ₹2,396,085.12
- Profit margin: approximately 22.47%

The following regions had margins below the overall 22.68% benchmark:

- Ahmedabad: 22.47%
- Bengaluru: 22.54%
- Mumbai Metro: 22.56%
- Kolkata: 22.54%
- Lucknow: 22.66%

These regions are candidates for further investigation. The differences alone do not prove weak management, poor pricing, or higher operating costs. Further analysis should examine product mix, discounts, costs, and performance over time.

The regional PivotTable grand totals reconcile to the company-level sales, profit, cost, gross revenue, and discount totals.

## 8. Category Analysis

The `13_Category_Analysis` worksheet aggregates sales and profitability by product category.

### Key findings

- **Home Appliances** recorded the highest net sales: ₹20,834,503.01.
- **Sports** generated the highest total profit: ₹5,059,872.53, with a margin of 24.33%.
- **Furniture** recorded a margin of 20.87%, below the overall 22.68% benchmark.
- **Fashion** recorded a margin of 22.53%.

Sports generated more profit than Home Appliances despite slightly lower net sales. This demonstrates why category performance should be evaluated using profit as well as sales.

Furniture merits additional product-level analysis. Its lower observed margin does not, by itself, establish the cause. Product mix, discounts, unit costs, and individual product margins should be investigated before making recommendations.

The category PivotTable grand totals reconcile to the company-level totals.

## 9. Employee Analysis

The `14_Employee_Analysis` worksheet evaluates employee performance using net sales, profit, total cost, profit margin, line-item activity, sales rank, and a management review indicator.

### Key findings

- Employee 20 recorded the highest net sales: ₹1,178,667.00.
- Employee 81 recorded the highest profit: ₹271,026.79.
- Employee 20's observed profit margin was approximately 21.28%, below the 22.68% company benchmark.
- Employee 60's observed profit margin was approximately 22.91%.

The highest-sales employee is not necessarily the highest-profit employee. Employee-level performance should therefore be evaluated across sales, profit, margin, and activity rather than sales alone.

Employee 20's margin is a reason to investigate product mix, discounts, and costs; it is not sufficient evidence of poor performance.

The employee PivotTable totals reconcile to the company-level net sales, profit, cost, and line-item totals.

## 10. Customer Analysis

The `15_Customer_Analysis` worksheet contains the completed customer-level analysis. It should be used to identify and compare customer value and purchasing patterns using the metrics actually calculated in that worksheet.

Customer-related reporting should use verified values from the workbook, including any customer rankings, repeat-purchase measures, or customer counts that have been calculated.

Do not insert unsupported customer names, rankings, repeat-purchase rates, or risk labels into this document.

Any retention recommendation should be based on the observed customer metrics and a clearly defined measurement period. A customer should not be classified as at risk unless the project defines an appropriate rule, such as a documented purchase-recency threshold.

## 11. Discount and Margin Analysis

The completed discount-band analysis compares observed margins across the recorded discount levels.

| Discount band | Line items | Observed profit margin |
|---|---:|---:|
| 0% | 20,082 | 27.14% |
| 5% | 12,360 | 23.13% |
| 10% | 10,029 | 19.09% |
| 15% | 4,958 | 14.58% |
| 20% | 2,534 | 8.99% |

The observed margin is lower in the higher discount bands in this dataset.

This is a descriptive association, not proof that discounts alone caused the margin difference. The products, categories, costs, and quantities represented in each band may differ. Any pricing-policy recommendation should compare like-for-like products or categories and account for the relevant cost structure.

## 12. Data Quality and Exception Analysis

The `10_Business_Calculations` worksheet includes checks related to source reconciliation, pricing, discount and margin exposure, order and payment statuses, and management exceptions.

The pricing checks for the 500-product dataset reported:

- 500 products with valid pricing checks.
- 0 loss-priced products.
- 0 products with missing cost or selling price.
- 0% pricing exception rate.

These results describe the checks performed on the current data. They do not mean that every possible business, operational, or data-quality risk has been ruled out.

Order statuses and payment statuses should be interpreted separately. Cancelled, returned, refunded, failed, and pending records are not automatically data errors or financial losses. Their business meaning depends on the relevant transaction and reconciliation rules.

The completed customer analysis does not require an unrelated rewrite of `10_Business_Calculations`. Update the existing calculation worksheet only if a genuine discrepancy, corrected source, or newly defined check requires it.

## 13. Management Report

The `16_Management_Report` worksheet presents the completed analysis in a management-facing format.

It contains:

1. An executive summary.
2. Business performance highlights.
3. A management action plan.
4. Methodology, definitions, and limitations.
5. Final report validation.

The report prioritizes findings that can be supported by the current calculations, including the company-wide profitability baseline, regional performance, category performance, discount-band margin differences, employee performance differences, and customer purchasing analysis.

Recommendations requiring additional investigation are distinguished from calculations and checks already completed. An action should not be marked complete merely because it has been proposed; the investigation or validation must actually have been performed.

## 14. Final Validation

The management report records the following company-level checks.

| Validation check | Expected result |
|---|---:|
| Net sales | ₹97,785,345.21 |
| Profit | ₹22,180,170.09 |
| Total cost | ₹75,605,175.12 |
| Order count | 20,000 |
| Profit margin | 22.68% |

The regional and category PivotTable grand totals must also be checked against these company-level results.

A check should be marked PASS only after the corresponding actual value has been verified against the source or analytical worksheet. Matching a manually typed value is not sufficient evidence of reconciliation.

Re-run these checks if the source records, calculation formulas, PivotTables, or reporting scope change.

## 15. Limitations

- The analysis describes the supplied project dataset, not verified real-world company performance.
- Segment-level differences are descriptive and do not establish causation.
- A high-sales result does not necessarily imply the highest profit or margin.
- Employee line-item counts are not distinct order counts.
- Customer conclusions must be supported by the actual outputs in `15_Customer_Analysis`.
- Status counts alone do not establish financial losses or data errors.
- The 22.68% company margin is a project-specific comparison benchmark, not an industry benchmark.
- The Excel workbook is an analytical and reporting artifact; the documented calculations should remain consistent with the project's Python and MySQL definitions.

## 16. Handoff to Power BI

Before building the Power BI dashboards:

1. Preserve the completed `business_analysis.xlsx` workbook.
2. Verify the final report validation checks.
3. Use the definitions in this document for net sales, profit, profit margin, and order counts.
4. Decide and document the data source and refresh approach for Power BI.
5. Reconcile the initial Power BI totals against the validated Excel totals.
6. Ensure that every dashboard visual has a clear business question and a consistent aggregation level.
7. Keep descriptive findings separate from hypotheses that require additional investigation.

The Excel phase provides the validated business definitions, baseline results, segment-level findings, and management questions that will guide the next dashboard phase.
