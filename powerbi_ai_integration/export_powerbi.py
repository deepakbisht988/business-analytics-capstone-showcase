
import csv
import os
import re
from datetime import datetime
from pathlib import Path

import pymysql
import requests
from dotenv import load_dotenv


# --------------------------------------------------
# 1. CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

DB_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "localhost"),
    "port": int(os.getenv("MYSQL_PORT", "3306")),
    "user": os.getenv("MYSQL_USER"),
    "password": os.getenv("MYSQL_PASSWORD"),
    "database": os.getenv("MYSQL_DATABASE", "business_analytics"),
    "charset": "utf8mb4",
    "cursorclass": pymysql.cursors.DictCursor,
    "connect_timeout": 10,
}

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://127.0.0.1:11434/api/generate"
)
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3:0.6b")

GENERATED_AT = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# --------------------------------------------------
# 2. DATABASE CONNECTION AND KPI CALCULATIONS
# --------------------------------------------------

def fetch_business_metrics():
    if not DB_CONFIG["user"] or DB_CONFIG["password"] is None:
        raise ValueError(
            "MYSQL_USER or MYSQL_PASSWORD is missing from your .env file."
        )

    connection = pymysql.connect(**DB_CONFIG)

    try:
        with connection.cursor() as cursor:

            # Main sales and business KPIs
            cursor.execute("""
                SELECT
                    COALESCE(
                        SUM(oi.quantity * oi.unit_price), 0
                    ) AS gross_sales,

                    COALESCE(
                        SUM(
                            oi.quantity * oi.unit_price
                            * oi.discount_percent / 100
                        ), 0
                    ) AS discounts,

                    COALESCE(
                        SUM(
                            oi.quantity * oi.unit_price
                            * (1 - oi.discount_percent / 100)
                        ), 0
                    ) AS net_sales,

                    COALESCE(
                        SUM(oi.quantity * p.unit_cost), 0
                    ) AS total_cost,

                    COUNT(DISTINCT o.order_id) AS total_orders,
                    COUNT(DISTINCT oi.order_item_id) AS total_line_items,
                    COALESCE(SUM(oi.quantity), 0) AS units_sold,
                    COUNT(DISTINCT o.customer_id) AS purchasing_customers

                FROM orders o
                JOIN order_items oi ON o.order_id = oi.order_id
                JOIN products p ON oi.product_id = p.product_id
            """)

            sales = cursor.fetchone()

            # Payment KPIs
            cursor.execute("""
                SELECT
                    COUNT(*) AS payment_count,
                    COALESCE(SUM(amount), 0) AS payment_amount,
                    COALESCE(
                        SUM(
                            CASE
                                WHEN LOWER(payment_status) = 'successful'
                                THEN amount ELSE 0
                            END
                        ), 0
                    ) AS successful_payment_amount,
                    SUM(
                        CASE
                            WHEN LOWER(payment_status) = 'successful'
                            THEN 1 ELSE 0
                        END
                    ) AS successful_payment_count
                FROM payments
            """)

            payments = cursor.fetchone()

            # Order status breakdown
            cursor.execute("""
                SELECT order_status, COUNT(*) AS total
                FROM orders
                GROUP BY order_status
                ORDER BY total DESC
            """)

            order_statuses = cursor.fetchall()

            # Payment status breakdown
            cursor.execute("""
                SELECT payment_status, COUNT(*) AS total
                FROM payments
                GROUP BY payment_status
                ORDER BY total DESC
            """)

            payment_statuses = cursor.fetchall()


            # Monthly sales trend
            cursor.execute("""
                SELECT
                    DATE_FORMAT(o.order_date, '%Y-%m') AS sales_month,
                    ROUND(SUM(
                        oi.quantity * oi.unit_price
                        * (1 - oi.discount_percent / 100)
                    ), 2) AS net_sales,
                    ROUND(SUM(
                        oi.quantity * p.unit_cost
                    ), 2) AS total_cost,
                    COUNT(DISTINCT o.order_id) AS total_orders
                FROM orders o
                JOIN order_items oi ON o.order_id = oi.order_id
                JOIN products p ON oi.product_id = p.product_id
                GROUP BY DATE_FORMAT(o.order_date, '%Y-%m')
                ORDER BY sales_month
            """)
            monthly_sales = cursor.fetchall()

            # Product category performance
            cursor.execute("""
                SELECT
                    p.category,
                    ROUND(SUM(
                        oi.quantity * oi.unit_price
                        * (1 - oi.discount_percent / 100)
                    ), 2) AS net_sales,
                    SUM(oi.quantity) AS units_sold
                FROM order_items oi
                JOIN products p ON oi.product_id = p.product_id
                GROUP BY p.category
                ORDER BY net_sales DESC
            """)
            category_performance = cursor.fetchall()

            # Customer segment performance
            cursor.execute("""
                SELECT
                    COALESCE(c.customer_segment, 'Unspecified')
                        AS customer_segment,
                    COUNT(DISTINCT c.customer_id) AS customers,
                    COUNT(DISTINCT o.order_id) AS total_orders,
                    ROUND(SUM(
                        oi.quantity * oi.unit_price
                        * (1 - oi.discount_percent / 100)
                    ), 2) AS net_sales
                FROM customers c
                JOIN orders o ON c.customer_id = o.customer_id
                JOIN order_items oi ON o.order_id = oi.order_id
                GROUP BY c.customer_segment
                ORDER BY net_sales DESC
            """)
            customer_segments = cursor.fetchall()

            # Top 10 products
            cursor.execute("""
                SELECT
                    p.product_name,
                    p.category,
                    SUM(oi.quantity) AS units_sold,
                    ROUND(SUM(
                        oi.quantity * oi.unit_price
                        * (1 - oi.discount_percent / 100)
                    ), 2) AS net_sales
                FROM order_items oi
                JOIN products p ON oi.product_id = p.product_id
                GROUP BY p.product_id, p.product_name, p.category
                ORDER BY net_sales DESC
                LIMIT 10
            """)
            top_products = cursor.fetchall()


            # Top product categories by net sales
            cursor.execute("""
                SELECT
                    p.category,
                    ROUND(
                        SUM(
                            oi.quantity * oi.unit_price
                            * (1 - oi.discount_percent / 100)
                        ), 2
                    ) AS category_net_sales
                FROM order_items oi
                JOIN products p ON oi.product_id = p.product_id
                GROUP BY p.category
                ORDER BY category_net_sales DESC
                LIMIT 5
            """)

            top_categories = cursor.fetchall()

        # Convert database values into ordinary Python numbers
        for key in (
            "gross_sales", "discounts", "net_sales", "total_cost"
        ):
            sales[key] = float(sales[key] or 0)

        payments["payment_amount"] = float(
            payments["payment_amount"] or 0
        )
        payments["successful_payment_amount"] = float(
            payments["successful_payment_amount"] or 0
        )

        profit = sales["net_sales"] - sales["total_cost"]

        margin = (
            profit / sales["net_sales"] * 100
            if sales["net_sales"] else 0
        )

        order_count = int(sales["total_orders"] or 0)
        payment_count = int(payments["payment_count"] or 0)
        successful_count = int(
            payments["successful_payment_count"] or 0
        )

        metrics = {
            "Gross Sales": sales["gross_sales"],
            "Discounts": sales["discounts"],
            "Net Sales": sales["net_sales"],
            "Total Cost": sales["total_cost"],
            "Profit": profit,
            "Profit Margin (%)": round(margin, 2),
            "Total Orders": order_count,
            "Average Order Value": (
                sales["net_sales"] / order_count if order_count else 0
            ),
            "Units Sold": int(sales["units_sold"] or 0),
            "Line Items": int(sales["total_line_items"] or 0),
            "Purchasing Customers": int(
                sales["purchasing_customers"] or 0
            ),
            "Total Payment Amount": payments["payment_amount"],
            "Successful Payment Amount": (
                payments["successful_payment_amount"]
            ),
            "Successful Payment Count": successful_count,
            "Payment Success Rate (%)": (
                successful_count / payment_count * 100
                if payment_count else 0
            ),
        }

        
        details = {
            "order_statuses": order_statuses,
            "payment_statuses": payment_statuses,
            "top_categories": top_categories,
            "monthly_sales": monthly_sales,
            "category_performance": category_performance,
            "customer_segments": customer_segments,
            "top_products": top_products,
        }

        return metrics, details

    finally:
        connection.close()


# --------------------------------------------------
# 3. EXPORT KPI DATA FOR POWER BI
# --------------------------------------------------

def export_metrics(metrics):
    output_file = BASE_DIR / "business_kpis.csv"

    with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Metric",
            "Value",
            "Generated_At"
        ])

        for metric, value in metrics.items():
            writer.writerow([metric, value, GENERATED_AT])

    print(f"KPI file created: {output_file.name}")


# --------------------------------------------------
# 4. GENERATE AI BUSINESS INSIGHTS WITH OLLAMA
# --------------------------------------------------


def export_table(filename, rows):
    if not rows:
        print(f"No records available for {filename}")
        return

    output_file = BASE_DIR / filename

    with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Dataset created: {filename}")



def generate_ai_insights(metrics, details):
    context = {
        "business_metrics": metrics,
        "order_status_breakdown": details["order_statuses"],
        "payment_status_breakdown": details["payment_statuses"],
        "top_product_categories": details["top_categories"],
    }

    prompt = f"""
You are a business intelligence analyst.

Analyze the following aggregate business data.

DATA:
{context}

Provide exactly four concise numbered insights:
1. Sales and profitability
2. Customer or order performance
3. Product/category performance
4. A practical business recommendation

Rules:
- Use only the supplied data.
- Do not invent figures or causes.
- Clearly distinguish observations from possible explanations.
- Keep recommendations practical.
- Do not execute SQL or generate code.
- Do not repeat the entire dataset.
"""

    
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "think": False,
            "options": {
                "temperature": 0.2,
                "num_predict": 500
            }
        },
        timeout=300
    )

    response.raise_for_status()

    result = response.json()
    answer = result.get("response", "").strip()

    if not answer:
        print("Ollama response details:")
        print("Available fields:", list(result.keys()))
        print("Thinking output:", result.get("thinking", "")[:500])
        raise ValueError(
            "Ollama returned an empty response. "
            "Check the Ollama output above."
        )

    return answer


# --------------------------------------------------
# 5. EXPORT AI INSIGHTS FOR POWER BI
# --------------------------------------------------

def export_insights(answer):
    output_file = BASE_DIR / "ai_insights.csv"

    lines = [
        line.strip()
        for line in answer.splitlines()
        if line.strip()
    ]

    # Remove simple numbering or bullet markers
    cleaned_lines = [
        re.sub(r"^\s*(?:\d+[.)]|[-*])\s*", "", line)
        for line in lines
    ]

    with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Insight_ID",
            "AI_Insight",
            "Generated_At"
        ])

        for index, line in enumerate(cleaned_lines, start=1):
            writer.writerow([
                index,
                line,
                GENERATED_AT
            ])

    print(f"AI insights file created: {output_file.name}")


# --------------------------------------------------
# 6. RUN THE COMPLETE EXPORT
# --------------------------------------------------

def main():
    print("\nStarting Business Intelligence export...\n")

    print("Connecting to MySQL and calculating KPIs...")
    metrics, details = fetch_business_metrics()

    export_metrics(metrics)


    # Export datasets for Power BI charts
    export_table("monthly_sales.csv", details["monthly_sales"])
    export_table(
        "category_performance.csv",
        details["category_performance"]
    )
    export_table(
        "customer_segments.csv",
        details["customer_segments"]
    )
    export_table("top_products.csv", details["top_products"])
    export_table("payment_status.csv", details["payment_statuses"])
    export_table("order_status.csv", details["order_statuses"])


    print("\nConnecting to local Ollama...")
    print(f"Model: {OLLAMA_MODEL}")

    try:
        answer = generate_ai_insights(metrics, details)
        export_insights(answer)
        print("\nAI insights generated successfully.")

    except requests.RequestException as error:
        print(f"\nOllama connection error: {error}")
        print("KPI export succeeded, but AI insights were not generated.")

    except (ValueError, KeyError) as error:
        print(f"\nAI generation error: {error}")
        print("KPI export succeeded, but AI insights were not generated.")

    print("\nExport process completed.")
    print("Output files are in:", BASE_DIR)


if __name__ == "__main__":
    main()
