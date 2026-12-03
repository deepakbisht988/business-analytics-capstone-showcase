
"""
AI Business Context Service

Prepares verified business metrics from the existing analytics
service for use by a local LLM.

The LLM receives structured business metrics only.
It does not access MySQL or execute SQL queries.
"""

import json
import math

from datetime import date, datetime, timezone
from decimal import Decimal
from numbers import Integral, Real
from typing import Any, Dict

from analytics.services.metrics import get_business_metrics


def make_json_safe(value: Any) -> Any:
    """
    Convert supported Python values into JSON-compatible values.

    Decimal values are preserved as strings to avoid losing
    financial precision during conversion.
    """

    if value is None:
        return None

    if isinstance(value, bool):
        return value

    if isinstance(value, Decimal):
        if not value.is_finite():
            raise ValueError("Non-finite Decimal value found.")
        return format(value, "f")

    if isinstance(value, Integral):
        return int(value)

    if isinstance(value, Real):
        number = float(value)

        if not math.isfinite(number):
            raise ValueError("Non-finite numeric value found.")

        return number

    if isinstance(value, (datetime, date)):
        return value.isoformat()

    if isinstance(value, str):
        return value

    if isinstance(value, dict):
        return {
            str(key): make_json_safe(item)
            for key, item in value.items()
        }

    if isinstance(value, (list, tuple)):
        return [make_json_safe(item) for item in value]

    # Support scalar types such as NumPy integer/float values.
    if hasattr(value, "item") and callable(value.item):
        return make_json_safe(value.item())

    raise TypeError(
        f"Unsupported value type in business context: "
        f"{type(value).__name__}"
    )


def build_ai_business_context() -> Dict[str, Any]:
    """
    Build a structured business context from existing
    validated Python analytics.

    No direct database queries are performed here.
    """

    metrics = get_business_metrics()

    if not isinstance(metrics, dict):
        raise TypeError(
            "get_business_metrics() must return a dictionary."
        )

    if not metrics:
        raise ValueError(
            "Business metrics are empty. "
            "AI context cannot be generated."
        )

    safe_metrics = make_json_safe(metrics)

    context = {
        "metadata": {
            "project": "Business Intelligence and Customer Analytics",
            "context_version": "1.0",
            "source": "Existing Python analytics service",
            "currency": "INR",
            "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        },

        "business_metrics": safe_metrics,

        "interpretation_rules": [
            "Use only the business metrics supplied in this context.",
            "Do not invent missing values or business facts.",
            "Do not independently recalculate financial KPIs.",
            "Preserve the supplied numerical values.",
            "Clearly distinguish facts from interpretations.",
            "Do not claim that an association proves causation.",
            "If information is unavailable, say so explicitly.",
            "Do not expose customer personal information.",
            "Do not generate SQL or execute database operations.",
        ],

        "limitations": [
            "This context contains approved aggregate business metrics.",
            "It does not contain unrestricted database records.",
            "Conclusions must be limited to the supplied information.",
        ],
    }

    return context


def build_ai_business_context_json() -> str:
    """
    Return the structured business context as JSON text.
    """

    context = build_ai_business_context()

    return json.dumps(
        context,
        ensure_ascii=False,
        indent=2,
        allow_nan=False,
    )
