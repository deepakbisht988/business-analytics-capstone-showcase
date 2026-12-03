# Phase 4 — Data Cleaning

## 1. Objective

The objective of this phase is to transform the raw CSV datasets into analysis-ready datasets using Python and Pandas.

The cleaning process includes data inspection, missing-value analysis, duplicate detection, data-type conversion, and business-rule validation.

---

## 2. Input Data

The input datasets are stored in:

```text
data/raw/
```

The seven datasets are:

* regions.csv
* customers.csv
* products.csv
* employees.csv
* orders.csv
* order_items.csv
* payments.csv

---

## 3. Data Inspection

Each dataset is inspected using Pandas operations including:

* `head()`
* `shape`
* `columns`
* `dtypes`
* `isna()`
* `duplicated()`

The purpose is to understand the structure and quality of the raw data before transformations are applied.

---

## 4. Missing Value Analysis

Missing values are counted for every column and their percentages are calculated.

The orders dataset contains missing values in shipping and delivery dates.

These missing values are considered valid when an order has not yet reached the corresponding fulfillment stage.

Therefore, these values are preserved rather than replaced with artificial dates.

This prevents the cleaning process from introducing incorrect business information.

---

## 5. Duplicate Handling

Duplicate rows are checked using:

```python
df.duplicated()
```

If duplicate records are detected, they are removed using:

```python
df.drop_duplicates()
```

The raw dataset itself is never modified.

---

## 6. Data Type Conversion

The following fields are converted into appropriate analytical data types.

### Date fields

* date_of_birth
* registration_date
* joining_date
* order_date
* shipping_date
* delivery_date
* payment_date

These fields are converted using Pandas `to_datetime()`.

### Numeric fields

* quantity
* unit_price
* discount_percent
* amount

These fields are converted to numeric types.

---

## 7. Business Validation

The following impossible or invalid conditions are checked:

* Negative product cost
* Negative selling price
* Negative quantity
* Discount percentage outside 0–100
* Shipping date before order date
* Delivery date before order date
* Delivery date before shipping date
* Negative payment amount

The business rules are based on the requirements of the capstone project.

---

## 8. Cleaning Decisions

| Issue                  | Action   | Reason                                          |
| ---------------------- | -------- | ----------------------------------------------- |
| Missing shipping date  | Preserve | Valid for orders not yet shipped                |
| Missing delivery date  | Preserve | Valid for orders not yet delivered              |
| Duplicate rows         | Remove   | Prevent duplicate analytical records            |
| Incorrect date type    | Convert  | Required for time-series analysis               |
| Incorrect numeric type | Convert  | Required for calculations                       |
| Negative quantity      | Validate | Quantity cannot be negative                     |
| Discount outside 0–100 | Validate | Percentage must be within business range        |
| Invalid date sequence  | Validate | Order lifecycle must follow chronological order |

---

## 9. Output Data

The cleaned datasets are stored in:

```text
data/cleaned/
```

The original files in `data/raw/` are preserved as the source layer.

---

## 10. Quality Gate

The cleaned datasets must satisfy:

* No unintended duplicate rows
* Correct analytical data types
* Valid numeric ranges
* Valid order-date relationships
* Valid discount percentages
* Valid quantities
* Valid payment amounts
* Preserved legitimate NULL values

---

# Phase 4B — Feature Engineering

## 1. Objective

The objective of feature engineering is to transform cleaned transactional data into analysis-ready datasets containing business metrics, time-based features, and customer-level analytical measures.

The project outline specifically requires features including age, age buckets, Revenue, Discount Amount, Net Sales, Cost, Profit, Profit Margin, date features, and customer-level metrics.

## 2. Input Data

Feature engineering uses the cleaned datasets stored in:

`data/cleaned/`

Input datasets:

* regions.csv
* customers.csv
* products.csv
* employees.csv
* orders.csv
* order_items.csv
* payments.csv

The cleaned data is preserved and is not overwritten.

## 3. Financial Features

### Revenue

Revenue is calculated as:

`Quantity × Unit Price`

### Discount Amount

Discount Amount is calculated as:

`Revenue × Discount Percentage / 100`

### Net Sales

Net Sales is calculated as:

`Revenue − Discount Amount`

### Cost

Cost is calculated as:

`Quantity × Unit Cost`

### Profit

Profit is calculated as:

`Net Sales − Cost`

### Profit Margin

Profit Margin is calculated as:

`Profit / Net Sales × 100`

Zero net-sales cases are handled safely to avoid division-by-zero errors.

## 4. Date Features

The following order-date features were created:

* Order Year
* Order Month
* Order Month Number
* Order Quarter
* Order Week
* Order Day
* Order Day Name

These features support monthly, quarterly, weekly, and daily business analysis.

## 5. Customer Features

Customer-level features include:

* Age
* Age Bucket
* Total Orders
* Total Quantity
* Total Revenue
* Total Profit
* Average Order Value
* First Purchase Date
* Last Purchase Date
* Customer Type

Customer Type is classified as:

* New
* Repeat

Customers with more than one order are classified as Repeat customers.

## 6. Output Datasets

Three feature-engineered datasets are generated:

### order_items_features.csv

Contains order-item-level financial and time-based features.

### customers_features.csv

Contains customer demographic and aggregated purchasing metrics.

### orders_features.csv

Contains order-level date features and customer purchase classification.

## 7. Validation

Feature engineering was validated by checking:

* Row counts
* Financial calculation formulas
* Product-cost merge completeness
* Order-date merge completeness
* Customer metric validity

The engineered order-item dataset retains the current 49,963 order-item records.

## 8. Business Value

Feature engineering converts raw transactional fields into business metrics that can directly support:

* Sales analysis
* Profitability analysis
* Discount analysis
* Customer segmentation
* New versus repeat customer analysis
* Time-series analysis
* Product performance analysis
* Regional analysis
* BI dashboard development


