
from django.db import connection


def _query_rows(query, params=None):
    """
    Execute a read-only analytical query and return dictionaries.
    """

    with connection.cursor() as cursor:
        if params is None:
            cursor.execute(query)
        else:
            cursor.execute(query, params)

        columns = [column[0] for column in cursor.description]

        return [
            dict(zip(columns, row))
            for row in cursor.fetchall()
        ]


def _chart_values(rows, label_key, value_key):
    """Convert query results into Chart.js labels and values."""

    return {
        "labels": [str(row[label_key]) for row in rows],
        "values": [float(row[value_key] or 0) for row in rows],
    }


def _table(headers, rows):
    """Prepare consistent table data for analytics templates."""

    return {
        "headers": headers,
        "rows": rows,
    }


# =========================================================
# 1. SALES ANALYSIS
# =========================================================

def get_sales_analysis():

    if connection.vendor == "postgresql":
        month_key_sql = "TO_CHAR(o.order_date, 'YYYY-MM')"
        month_label_sql = "TO_CHAR(o.order_date, 'Mon YYYY')"
    else:
        month_key_sql = "DATE_FORMAT(o.order_date, '%Y-%m')"
        month_label_sql = "DATE_FORMAT(o.order_date, '%b %Y')"

    monthly_query = f"""
        SELECT
            {month_key_sql} AS month_key,
            {month_label_sql} AS month_label,

            SUM(
                oi.quantity * oi.unit_price
                * (1 - oi.discount_percent / 100)
            ) AS net_sales,

            SUM(
                oi.quantity * (
                    oi.unit_price
                    * (1 - oi.discount_percent / 100)
                    - p.unit_cost
                )
            ) AS profit

        FROM orders o

        INNER JOIN order_items oi
            ON o.order_id = oi.order_id

        INNER JOIN products p
            ON oi.product_id = p.product_id

        GROUP BY
            {month_key_sql},
            {month_label_sql}

        ORDER BY month_key
    """

    monthly_rows = _query_rows(monthly_query)

    region_query = """
        SELECT
            r.region_name AS region,

            COUNT(DISTINCT o.order_id) AS total_orders,

            SUM(
                oi.quantity * oi.unit_price
                * (1 - oi.discount_percent / 100)
            ) AS net_sales

        FROM orders o

        INNER JOIN regions r
            ON o.region_id = r.region_id

        INNER JOIN order_items oi
            ON o.order_id = oi.order_id

        GROUP BY r.region_id, r.region_name

        ORDER BY net_sales DESC
    """

    region_rows = _query_rows(region_query)

    charts = [
        {
            "id": "monthlySalesChart",
            "title": "Monthly Sales and Profit",
            "type": "line",
            "labels": [row["month_label"] for row in monthly_rows],
            "datasets": [
                {
                    "label": "Net Sales",
                    "data": [float(row["net_sales"] or 0) for row in monthly_rows],
                },
                {
                    "label": "Profit",
                    "data": [float(row["profit"] or 0) for row in monthly_rows],
                },
            ],
        },
        {
            "id": "regionalSalesChart",
            "title": "Sales by Region",
            "type": "bar",
            "indexAxis": "y",
            "labels": [row["region"] for row in region_rows],
            "datasets": [
                {
                    "label": "Net Sales",
                    "data": [float(row["net_sales"] or 0) for row in region_rows],
                }
            ],
        },
    ]

    tables = [
        _table(
            ["Region", "Orders", "Net Sales"],
            [
                [
                    row["region"],
                    f'{row["total_orders"]:,}',
                    f'₹{row["net_sales"]:,.2f}',
                ]
                for row in region_rows
            ],
        )
    ]

    return {
        "summary": [
            {"label": "Months Analysed", "value": f"{len(monthly_rows):,}"},
            {"label": "Regions", "value": f"{len(region_rows):,}"},
        ],
        "charts": charts,
        "tables": tables,
    }


# =========================================================
# 2. CUSTOMER ANALYTICS
# =========================================================

def get_customer_analysis():

    segment_query = """
        SELECT
            COALESCE(c.customer_segment, 'Unclassified') AS segment,

            COUNT(DISTINCT c.customer_id) AS customers,

            SUM(
                oi.quantity * oi.unit_price
                * (1 - oi.discount_percent / 100)
            ) AS net_sales

        FROM customers c

        INNER JOIN orders o
            ON c.customer_id = o.customer_id

        INNER JOIN order_items oi
            ON o.order_id = oi.order_id

        GROUP BY c.customer_segment

        ORDER BY customers DESC
    """

    segment_rows = _query_rows(segment_query)

    customer_query = """
        SELECT
            c.customer_id,
            c.customer_name,
            COALESCE(c.customer_segment, 'Unclassified') AS segment,

            COUNT(DISTINCT o.order_id) AS total_orders,

            SUM(
                oi.quantity * oi.unit_price
                * (1 - oi.discount_percent / 100)
            ) AS net_sales

        FROM customers c

        INNER JOIN orders o
            ON c.customer_id = o.customer_id

        INNER JOIN order_items oi
            ON o.order_id = oi.order_id

        GROUP BY
            c.customer_id,
            c.customer_name,
            c.customer_segment

        ORDER BY net_sales DESC

        LIMIT 10
    """

    customer_rows = _query_rows(customer_query)

    charts = [
        {
            "id": "customerSegmentChart",
            "title": "Purchasing Customers by Segment",
            "type": "doughnut",
            "labels": [row["segment"] for row in segment_rows],
            "datasets": [
                {
                    "label": "Customers",
                    "data": [int(row["customers"]) for row in segment_rows],
                }
            ],
        },
        {
            "id": "segmentSalesChart",
            "title": "Net Sales by Customer Segment",
            "type": "bar",
            "labels": [row["segment"] for row in segment_rows],
            "datasets": [
                {
                    "label": "Net Sales",
                    "data": [float(row["net_sales"] or 0) for row in segment_rows],
                }
            ],
        },
    ]

    tables = [
        _table(
            ["Customer ID", "Customer", "Segment", "Orders", "Net Sales"],
            [
                [
                    row["customer_id"],
                    row["customer_name"],
                    row["segment"],
                    f'{row["total_orders"]:,}',
                    f'₹{row["net_sales"]:,.2f}',
                ]
                for row in customer_rows
            ],
        )
    ]

    return {
        "summary": [
            {
                "label": "Purchasing Customers",
                "value": f'{sum(row["customers"] for row in segment_rows):,}',
            },
            {"label": "Customer Segments", "value": f"{len(segment_rows):,}"},
        ],
        "charts": charts,
        "tables": tables,
    }


# =========================================================
# 3. PRODUCT ANALYSIS
# =========================================================

def get_product_analysis():

    category_query = """
        SELECT
            p.category,

            SUM(
                oi.quantity * oi.unit_price
                * (1 - oi.discount_percent / 100)
            ) AS net_sales,

            SUM(
                oi.quantity * (
                    oi.unit_price
                    * (1 - oi.discount_percent / 100)
                    - p.unit_cost
                )
            ) AS profit,

            SUM(oi.quantity) AS units_sold

        FROM order_items oi

        INNER JOIN products p
            ON oi.product_id = p.product_id

        GROUP BY p.category

        ORDER BY net_sales DESC
    """

    category_rows = _query_rows(category_query)

    product_query = """
        SELECT
            p.product_id,
            p.product_name,
            p.category,

            SUM(oi.quantity) AS units_sold,

            SUM(
                oi.quantity * oi.unit_price
                * (1 - oi.discount_percent / 100)
            ) AS net_sales,

            SUM(
                oi.quantity * (
                    oi.unit_price
                    * (1 - oi.discount_percent / 100)
                    - p.unit_cost
                )
            ) AS profit

        FROM products p

        INNER JOIN order_items oi
            ON p.product_id = oi.product_id

        GROUP BY
            p.product_id,
            p.product_name,
            p.category

        ORDER BY net_sales DESC

        LIMIT 10
    """

    product_rows = _query_rows(product_query)

    charts = [
        {
            "id": "categorySalesChart",
            "title": "Net Sales by Product Category",
            "type": "bar",
            "indexAxis": "y",
            "labels": [row["category"] for row in category_rows],
            "datasets": [
                {
                    "label": "Net Sales",
                    "data": [float(row["net_sales"] or 0) for row in category_rows],
                }
            ],
        },
        {
            "id": "categoryProfitChart",
            "title": "Profit by Product Category",
            "type": "bar",
            "labels": [row["category"] for row in category_rows],
            "datasets": [
                {
                    "label": "Profit",
                    "data": [float(row["profit"] or 0) for row in category_rows],
                }
            ],
        },
    ]

    tables = [
        _table(
            ["Product ID", "Product", "Category", "Units", "Net Sales", "Profit"],
            [
                [
                    row["product_id"],
                    row["product_name"],
                    row["category"],
                    f'{row["units_sold"]:,}',
                    f'₹{row["net_sales"]:,.2f}',
                    f'₹{row["profit"]:,.2f}',
                ]
                for row in product_rows
            ],
        )
    ]

    return {
        "summary": [
            {"label": "Categories", "value": f"{len(category_rows):,}"},
            {"label": "Top Products Displayed", "value": f"{len(product_rows):,}"},
        ],
        "charts": charts,
        "tables": tables,
    }


# =========================================================
# 4. REGIONAL AND EMPLOYEE PERFORMANCE
# =========================================================

def get_regional_employee_analysis():

    region_query = """
        SELECT
            r.region_name AS region,

            COUNT(DISTINCT o.order_id) AS total_orders,

            SUM(
                oi.quantity * oi.unit_price
                * (1 - oi.discount_percent / 100)
            ) AS net_sales,

            SUM(
                oi.quantity * (
                    oi.unit_price
                    * (1 - oi.discount_percent / 100)
                    - p.unit_cost
                )
            ) AS profit

        FROM regions r

        INNER JOIN orders o
            ON r.region_id = o.region_id

        INNER JOIN order_items oi
            ON o.order_id = oi.order_id

        INNER JOIN products p
            ON oi.product_id = p.product_id

        GROUP BY r.region_id, r.region_name

        ORDER BY net_sales DESC
    """

    region_rows = _query_rows(region_query)

    employee_query = """
        SELECT
            e.employee_id,
            e.employee_name,
            r.region_name AS region,

            COUNT(DISTINCT o.order_id) AS total_orders,

            SUM(
                oi.quantity * oi.unit_price
                * (1 - oi.discount_percent / 100)
            ) AS net_sales,

            SUM(
                oi.quantity * (
                    oi.unit_price
                    * (1 - oi.discount_percent / 100)
                    - p.unit_cost
                )
            ) AS profit

        FROM employees e

        INNER JOIN regions r
            ON e.region_id = r.region_id

        INNER JOIN orders o
            ON e.employee_id = o.employee_id

        INNER JOIN order_items oi
            ON o.order_id = oi.order_id

        INNER JOIN products p
            ON oi.product_id = p.product_id

        GROUP BY
            e.employee_id,
            e.employee_name,
            r.region_name

        ORDER BY net_sales DESC

        LIMIT 10
    """

    employee_rows = _query_rows(employee_query)

    charts = [
        {
            "id": "regionPerformanceChart",
            "title": "Regional Sales Performance",
            "type": "bar",
            "indexAxis": "y",
            "labels": [row["region"] for row in region_rows],
            "datasets": [
                {
                    "label": "Net Sales",
                    "data": [float(row["net_sales"] or 0) for row in region_rows],
                }
            ],
        },
        {
            "id": "employeeProfitChart",
            "title": "Profit by Top 10 Employees",
            "type": "bar",
            "indexAxis": "y",
            "labels": [row["employee_name"] for row in employee_rows],
            "datasets": [
                {
                    "label": "Profit",
                    "data": [float(row["profit"] or 0) for row in employee_rows],
                }
            ],
        },
    ]

    tables = [
        _table(
            ["Region", "Orders", "Net Sales", "Profit"],
            [
                [
                    row["region"],
                    f'{row["total_orders"]:,}',
                    f'₹{row["net_sales"]:,.2f}',
                    f'₹{row["profit"]:,.2f}',
                ]
                for row in region_rows
            ],
        ),
        _table(
            ["Employee ID", "Employee", "Region", "Orders", "Net Sales", "Profit"],
            [
                [
                    row["employee_id"],
                    row["employee_name"],
                    row["region"],
                    f'{row["total_orders"]:,}',
                    f'₹{row["net_sales"]:,.2f}',
                    f'₹{row["profit"]:,.2f}',
                ]
                for row in employee_rows
            ],
        ),
    ]

    return {
        "summary": [
            {"label": "Regions", "value": f"{len(region_rows):,}"},
            {"label": "Top Employees Displayed", "value": f"{len(employee_rows):,}"},
        ],
        "charts": charts,
        "tables": tables,
    }


# =========================================================
# 5. PROFITABILITY AND DISCOUNT ANALYSIS
# =========================================================

def get_profitability_analysis():

    if connection.vendor == "postgresql":
        discount_band_sql = "CONCAT(CAST(oi.discount_percent AS TEXT), '%')"
    else:
        discount_band_sql = "CONCAT(CAST(oi.discount_percent AS CHAR), '%')"

    discount_query = f"""
        SELECT
            {discount_band_sql} AS discount_band,

            SUM(
                oi.quantity * oi.unit_price
                * (1 - oi.discount_percent / 100)
            ) AS net_sales,

            SUM(
                oi.quantity * (
                    oi.unit_price
                    * (1 - oi.discount_percent / 100)
                    - p.unit_cost
                )
            ) AS profit,

            CASE
                WHEN SUM(
                    oi.quantity * oi.unit_price
                    * (1 - oi.discount_percent / 100)
                ) = 0
                THEN 0

                ELSE
                    100 * SUM(
                        oi.quantity * (
                            oi.unit_price
                            * (1 - oi.discount_percent / 100)
                            - p.unit_cost
                        )
                    ) / SUM(
                        oi.quantity * oi.unit_price
                        * (1 - oi.discount_percent / 100)
                    )
            END AS profit_margin

        FROM order_items oi

        INNER JOIN products p
            ON oi.product_id = p.product_id

        GROUP BY oi.discount_percent

        ORDER BY oi.discount_percent
    """

    discount_rows = _query_rows(discount_query)

    category_query = """
        SELECT
            p.category,

            SUM(
                oi.quantity * oi.unit_price
                * (1 - oi.discount_percent / 100)
            ) AS net_sales,

            SUM(
                oi.quantity * (
                    oi.unit_price
                    * (1 - oi.discount_percent / 100)
                    - p.unit_cost
                )
            ) AS profit,

            CASE
                WHEN SUM(
                    oi.quantity * oi.unit_price
                    * (1 - oi.discount_percent / 100)
                ) = 0
                THEN 0

                ELSE
                    100 * SUM(
                        oi.quantity * (
                            oi.unit_price
                            * (1 - oi.discount_percent / 100)
                            - p.unit_cost
                        )
                    ) / SUM(
                        oi.quantity * oi.unit_price
                        * (1 - oi.discount_percent / 100)
                    )
            END AS profit_margin

        FROM order_items oi

        INNER JOIN products p
            ON oi.product_id = p.product_id

        GROUP BY p.category

        ORDER BY profit_margin DESC
    """

    category_rows = _query_rows(category_query)

    charts = [
        {
            "id": "discountMarginChart",
            "title": "Profit Margin by Discount Percentage",
            "type": "line",
            "labels": [row["discount_band"] for row in discount_rows],
            "datasets": [
                {
                    "label": "Profit Margin (%)",
                    "data": [float(row["profit_margin"] or 0) for row in discount_rows],
                }
            ],
        },
        {
            "id": "categoryMarginChart",
            "title": "Profit Margin by Category",
            "type": "bar",
            "labels": [row["category"] for row in category_rows],
            "datasets": [
                {
                    "label": "Profit Margin (%)",
                    "data": [float(row["profit_margin"] or 0) for row in category_rows],
                }
            ],
        },
    ]

    tables = [
        _table(
            ["Discount Band", "Net Sales", "Profit", "Margin"],
            [
                [
                    row["discount_band"],
                    f'₹{row["net_sales"]:,.2f}',
                    f'₹{row["profit"]:,.2f}',
                    f'{row["profit_margin"]:.2f}%',
                ]
                for row in discount_rows
            ],
        ),
        _table(
            ["Category", "Net Sales", "Profit", "Margin"],
            [
                [
                    row["category"],
                    f'₹{row["net_sales"]:,.2f}',
                    f'₹{row["profit"]:,.2f}',
                    f'{row["profit_margin"]:.2f}%',
                ]
                for row in category_rows
            ],
        ),
    ]

    return {
        "summary": [
            {"label": "Discount Bands", "value": f"{len(discount_rows):,}"},
            {"label": "Categories", "value": f"{len(category_rows):,}"},
        ],
        "charts": charts,
        "tables": tables,
    }


# =========================================================
# 6. ORDER AND PAYMENT OPERATIONS
# =========================================================

def get_operations_analysis():

    order_status_query = """
        SELECT
            order_status AS status,
            COUNT(*) AS total
        FROM orders
        GROUP BY order_status
        ORDER BY total DESC
    """

    order_rows = _query_rows(order_status_query)

    payment_status_query = """
        SELECT
            payment_status AS status,
            COUNT(*) AS total,
            SUM(amount) AS payment_amount
        FROM payments
        GROUP BY payment_status
        ORDER BY total DESC
    """

    payment_rows = _query_rows(payment_status_query)

    payment_method_query = """
        SELECT
            payment_method AS method,
            COUNT(*) AS transactions,
            SUM(amount) AS payment_amount
        FROM payments
        GROUP BY payment_method
        ORDER BY payment_amount DESC
    """

    method_rows = _query_rows(payment_method_query)

    charts = [
        {
            "id": "operationsOrderStatusChart",
            "title": "Order Status Distribution",
            "type": "doughnut",
            "labels": [row["status"] for row in order_rows],
            "datasets": [
                {
                    "label": "Orders",
                    "data": [int(row["total"]) for row in order_rows],
                }
            ],
        },
        {
            "id": "operationsPaymentStatusChart",
            "title": "Payment Status Distribution",
            "type": "doughnut",
            "labels": [row["status"] for row in payment_rows],
            "datasets": [
                {
                    "label": "Payments",
                    "data": [int(row["total"]) for row in payment_rows],
                }
            ],
        },
        {
            "id": "paymentMethodChart",
            "title": "Payment Amount by Method",
            "type": "bar",
            "labels": [row["method"] for row in method_rows],
            "datasets": [
                {
                    "label": "Payment Amount",
                    "data": [float(row["payment_amount"] or 0) for row in method_rows],
                }
            ],
        },
    ]

    tables = [
        _table(
            ["Order Status", "Orders"],
            [
                [row["status"], f'{row["total"]:,}']
                for row in order_rows
            ],
        ),
        _table(
            ["Payment Status", "Transactions", "Payment Amount"],
            [
                [
                    row["status"],
                    f'{row["total"]:,}',
                    f'₹{row["payment_amount"]:,.2f}',
                ]
                for row in payment_rows
            ],
        ),
        _table(
            ["Payment Method", "Transactions", "Payment Amount"],
            [
                [
                    row["method"],
                    f'{row["transactions"]:,}',
                    f'₹{row["payment_amount"]:,.2f}',
                ]
                for row in method_rows
            ],
        ),
    ]

    return {
        "summary": [
            {
                "label": "Order Records",
                "value": f'{sum(row["total"] for row in order_rows):,}',
            },
            {
                "label": "Payment Records",
                "value": f'{sum(row["total"] for row in payment_rows):,}',
            },
            {
                "label": "Payment Methods",
                "value": f"{len(method_rows):,}",
            },
        ],
        "charts": charts,
        "tables": tables,
    }
