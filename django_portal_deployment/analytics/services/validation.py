
from decimal import Decimal

from analytics.services.metrics import get_business_metrics


EXPECTED_METRICS = {
    "gross_sales": Decimal("103762798.70"),
    "total_discounts": Decimal("5977453.49"),
    "net_sales": Decimal("97785345.21"),
    "total_cost": Decimal("75605175.12"),
    "profit": Decimal("22180170.09"),
    "profit_margin": Decimal("22.68"),

    "total_orders": 20000,
    "average_order_value": Decimal("4889.27"),

    "units_sold": 150148,
    "line_items": 49963,
    "purchasing_customers": 4919,

    "total_payment_records": 20000,
    "total_payment_amount": Decimal("97785344.75"),
    "successful_payment_amount": Decimal("78940396.04"),
    "successful_payment_count": 16105,
    "payment_success_rate": Decimal("80.53"),
    "payment_variance": Decimal("-0.46"),
}


def validate_business_metrics():
    """Compare live database metrics against validated benchmarks."""

    actual = get_business_metrics()
    results = {}

    for metric, expected in EXPECTED_METRICS.items():
        observed = actual[metric]
        results[metric] = {
            "expected": expected,
            "actual": observed,
            "passed": observed == expected,
        }

    return results
