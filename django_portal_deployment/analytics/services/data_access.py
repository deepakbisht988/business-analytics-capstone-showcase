from django.db import connection


BUSINESS_TABLES = (
    "regions",
    "customers",
    "products",
    "employees",
    "orders",
    "order_items",
    "payments",
)


def get_business_table_counts():
    """
    Return row counts for the existing business tables.
    These tables are read only from this service.
    """

    available_tables = set(
        connection.introspection.table_names()
    )

    table_counts = {}

    with connection.cursor() as cursor:
        for table in BUSINESS_TABLES:

            if table not in available_tables:
                raise RuntimeError(
                    f"Required business table is missing: {table}"
                )

            quoted_table = connection.ops.quote_name(table)

            cursor.execute(
                f"SELECT COUNT(*) FROM {quoted_table}"
            )

            table_counts[table] = cursor.fetchone()[0]

    return table_counts


def get_database_connection_status():
    """
    Check whether the configured database is usable.
    """

    connection.ensure_connection()

    return {
        "database": connection.settings_dict["NAME"],
        "engine": connection.settings_dict["ENGINE"],
        "connected": connection.is_usable(),
    }