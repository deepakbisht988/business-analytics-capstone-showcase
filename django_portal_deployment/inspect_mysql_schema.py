
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.db import connection

tables = (
    "regions",
    "customers",
    "products",
    "employees",
    "orders",
    "order_items",
    "payments",
)

with connection.cursor() as cursor:
    print("\nDATABASE CONNECTION")
    print("Engine:", connection.settings_dict["ENGINE"])
    print("Database:", connection.settings_dict["NAME"])

    print("\nTABLE COLUMNS")
    cursor.execute("""
        SELECT TABLE_NAME, COLUMN_NAME, COLUMN_TYPE,
               IS_NULLABLE, COLUMN_KEY, EXTRA
        FROM information_schema.COLUMNS
        WHERE TABLE_SCHEMA = DATABASE()
          AND TABLE_NAME IN (
              'regions', 'customers', 'products', 'employees',
              'orders', 'order_items', 'payments'
          )
        ORDER BY TABLE_NAME, ORDINAL_POSITION
    """)

    for row in cursor.fetchall():
        print(row)

    print("\nFOREIGN KEYS")
    cursor.execute("""
        SELECT TABLE_NAME, COLUMN_NAME,
               REFERENCED_TABLE_NAME, REFERENCED_COLUMN_NAME
        FROM information_schema.KEY_COLUMN_USAGE
        WHERE TABLE_SCHEMA = DATABASE()
          AND REFERENCED_TABLE_NAME IS NOT NULL
          AND TABLE_NAME IN (
              'regions', 'customers', 'products', 'employees',
              'orders', 'order_items', 'payments'
          )
        ORDER BY TABLE_NAME, COLUMN_NAME
    """)

    for row in cursor.fetchall():
        print(row)

    print("\nROW COUNTS")
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM `{table}`")
        print(f"{table}: {cursor.fetchone()[0]}")
