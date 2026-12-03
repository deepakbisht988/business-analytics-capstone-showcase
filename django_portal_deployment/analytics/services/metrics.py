
from decimal import Decimal, ROUND_HALF_UP

from django.db import connection


ZERO = Decimal("0.00")
ONE_HUNDRED = Decimal("100")


def to_decimal(value):
    """Convert a database result safely into Decimal."""
    return Decimal(str(value or 0))


def money(value):
    """Round a monetary value to two decimal places."""
    return to_decimal(value).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


def calculate_profit_margin(net_sales, profit):
    """Calculate profit margin as a percentage."""

    net_sales = to_decimal(net_sales)
    profit = to_decimal(profit)

    if net_sales == 0:
        return ZERO

    return (
        profit / net_sales * ONE_HUNDRED
    ).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


def calculate_average_order_value(net_sales, total_orders):
    """Calculate average order value."""

    if not total_orders:
        return ZERO

    return (
        to_decimal(net_sales) / Decimal(total_orders)
    ).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


def get_business_metrics():
    """
    Retrieve the main business KPIs from the existing MySQL database.

    Sales and cost calculations use order_items joined to products.
    Order and customer calculations use orders.
    Payment calculations use payments.

    These queries are deliberately separate to avoid join fan-out.
    """

    # 1. Sales, discounts, costs, units, and line items.
    sales_query = """
        SELECT
            COALESCE(
                SUM(oi.quantity * oi.unit_price), 0
            ) AS gross_sales,

            COALESCE(
                SUM(
                    oi.quantity
                    * oi.unit_price
                    * oi.discount_percent / 100
                ), 0
            ) AS total_discounts,

            COALESCE(
                SUM(oi.quantity * p.unit_cost), 0
            ) AS total_cost,

            COALESCE(
                SUM(oi.quantity), 0
            ) AS units_sold,

            COUNT(oi.order_item_id) AS line_items

        FROM order_items oi

        INNER JOIN products p
            ON oi.product_id = p.product_id
    """

    with connection.cursor() as cursor:
        cursor.execute(sales_query)
        sales_row = cursor.fetchone()

    gross_sales = money(sales_row[0])
    total_discounts = money(sales_row[1])
    total_cost = money(sales_row[2])
    units_sold = int(sales_row[3] or 0)
    line_items = int(sales_row[4] or 0)

    net_sales = money(gross_sales - total_discounts)
    profit = money(net_sales - total_cost)

    # 2. Order count and distinct purchasing customers.
    orders_query = """
        SELECT
            COUNT(*) AS total_orders,
            COUNT(DISTINCT customer_id) AS purchasing_customers

        FROM orders
    """

    with connection.cursor() as cursor:
        cursor.execute(orders_query)
        orders_row = cursor.fetchone()

    total_orders = int(orders_row[0] or 0)
    purchasing_customers = int(orders_row[1] or 0)

    # 3. Payment metrics.
    payments_query = """
        SELECT
            COUNT(*) AS total_payment_records,

            COALESCE(
                SUM(amount), 0
            ) AS total_payment_amount,

            COALESCE(
                SUM(
                    CASE
                        WHEN payment_status = %s
                        THEN amount
                        ELSE 0
                    END
                ), 0
            ) AS successful_payment_amount,

            COALESCE(
                SUM(
                    CASE
                        WHEN payment_status = %s
                        THEN 1
                        ELSE 0
                    END
                ), 0
            ) AS successful_payment_count

        FROM payments
    """

    with connection.cursor() as cursor:
        cursor.execute(
            payments_query,
            ["Successful", "Successful"]
        )
        payments_row = cursor.fetchone()

    total_payment_records = int(payments_row[0] or 0)
    total_payment_amount = money(payments_row[1])
    successful_payment_amount = money(payments_row[2])
    successful_payment_count = int(payments_row[3] or 0)

    # 4. Derived KPIs.
    profit_margin = calculate_profit_margin(
        net_sales,
        profit
    )

    average_order_value = calculate_average_order_value(
        net_sales,
        total_orders
    )

    payment_success_rate = calculate_profit_margin(
        total_payment_records,
        successful_payment_count
    )

    # Payment variance is payment total minus net sales.
    # A negative value means payments are lower than net sales.
    payment_variance = money(
        total_payment_amount - net_sales
    )

    # 5. Return one reusable metrics dictionary.
    return {
        "gross_sales": gross_sales,
        "total_discounts": total_discounts,
        "net_sales": net_sales,
        "total_cost": total_cost,
        "profit": profit,
        "profit_margin": profit_margin,

        "total_orders": total_orders,
        "average_order_value": average_order_value,

        "units_sold": units_sold,
        "line_items": line_items,
        "purchasing_customers": purchasing_customers,

        "total_payment_records": total_payment_records,
        "total_payment_amount": total_payment_amount,
        "successful_payment_amount": successful_payment_amount,
        "successful_payment_count": successful_payment_count,
        "payment_success_rate": payment_success_rate,
        "payment_variance": payment_variance,
    }


def get_dashboard_chart_data():
    """
    Return aggregated data for the dashboard charts.

    Each query aggregates at its own natural level to avoid
    multiplying records across unrelated business tables.
    """


    # 1. Monthly net sales and profit.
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

            COALESCE(
                SUM(
                    oi.quantity * oi.unit_price
                    * (1 - oi.discount_percent / 100)
                ), 0
            ) AS net_sales,

            COALESCE(
                SUM(
                    oi.quantity * (
                        oi.unit_price
                        * (1 - oi.discount_percent / 100)
                        - p.unit_cost
                    )
                ), 0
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

    with connection.cursor() as cursor:
        cursor.execute(monthly_query)
        monthly_rows = cursor.fetchall()

    monthly = {
        "labels": [row[1] for row in monthly_rows],
        "sales": [float(row[2] or 0) for row in monthly_rows],
        "profit": [float(row[3] or 0) for row in monthly_rows],
    }

    # 2. Net sales by product category.
    category_query = """
        SELECT
            p.category,

            COALESCE(
                SUM(
                    oi.quantity * oi.unit_price
                    * (1 - oi.discount_percent / 100)
                ), 0
            ) AS net_sales

        FROM order_items oi

        INNER JOIN products p
            ON oi.product_id = p.product_id

        GROUP BY p.category
        ORDER BY net_sales DESC
    """

    with connection.cursor() as cursor:
        cursor.execute(category_query)
        category_rows = cursor.fetchall()

    categories = {
        "labels": [str(row[0]) for row in category_rows],
        "sales": [float(row[1] or 0) for row in category_rows],
    }

    # 3. Order status distribution.
    order_status_query = """
        SELECT
            order_status,
            COUNT(*) AS total
        FROM orders
        GROUP BY order_status
        ORDER BY total DESC
    """

    with connection.cursor() as cursor:
        cursor.execute(order_status_query)
        order_status_rows = cursor.fetchall()

    order_status = {
        "labels": [str(row[0]) for row in order_status_rows],
        "values": [int(row[1]) for row in order_status_rows],
    }

    # 4. Payment status distribution.
    payment_status_query = """
        SELECT
            payment_status,
            COUNT(*) AS total
        FROM payments
        GROUP BY payment_status
        ORDER BY total DESC
    """

    with connection.cursor() as cursor:
        cursor.execute(payment_status_query)
        payment_status_rows = cursor.fetchall()

    payment_status = {
        "labels": [str(row[0]) for row in payment_status_rows],
        "values": [int(row[1]) for row in payment_status_rows],
    }

    return {
        "monthly": monthly,
        "categories": categories,
        "order_status": order_status,
        "payment_status": payment_status,
    }
