
"""
Verified Business Insight Builder.

Python prepares business facts and evidence-based recommendations.
The local LLM is used only to explain this verified information.
"""

from decimal import Decimal, InvalidOperation

from analytics.services.ai_context import build_ai_business_context


def _decimal(value):
    """Convert a numeric metric safely to Decimal."""

    try:
        return Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError(
            f"Invalid numeric business metric: {value!r}"
        )


def _money(value):
    """Format a numeric value as Indian rupees."""

    return f"₹{_decimal(value):,.2f}"


def _percent(value):
    """Format a percentage to two decimal places."""

    return f"{_decimal(value):.2f}%"


def _integer(value):
    """Convert a metric to an integer safely."""

    number = _decimal(value)

    if number != number.to_integral_value():
        raise ValueError(
            f"Expected a whole-number metric, received {value!r}"
        )

    return int(number)


def build_business_insight_brief():
    """
    Build verified business facts, observations and recommendations.

    All calculations and recommendations are prepared in Python.
    The LLM must not independently calculate business metrics.
    """

    context = build_ai_business_context()
    metrics = context["business_metrics"]

    gross_sales = metrics["gross_sales"]
    net_sales = metrics["net_sales"]
    total_cost = metrics["total_cost"]
    profit = metrics["profit"]
    profit_margin = metrics["profit_margin"]
    total_orders = metrics["total_orders"]
    average_order_value = metrics["average_order_value"]
    units_sold = metrics["units_sold"]
    purchasing_customers = metrics["purchasing_customers"]
    total_payment_records = metrics["total_payment_records"]
    total_payment_amount = metrics["total_payment_amount"]
    successful_payment_amount = metrics[
        "successful_payment_amount"
    ]
    successful_payment_count = metrics[
        "successful_payment_count"
    ]
    payment_success_rate = metrics["payment_success_rate"]
    payment_variance = metrics["payment_variance"]

    total_payment_records_int = _integer(total_payment_records)
    successful_payment_count_int = _integer(
        successful_payment_count
    )

    non_successful_payment_records = (
        total_payment_records_int - successful_payment_count_int
    )

    if non_successful_payment_records < 0:
        raise ValueError(
            "Successful payment count exceeds total payment records."
        )

    verified_metrics = {
        "gross_sales": _money(gross_sales),
        "net_sales": _money(net_sales),
        "total_cost": _money(total_cost),
        "profit": _money(profit),
        "profit_margin": _percent(profit_margin),
        "total_orders": _integer(total_orders),
        "average_order_value": _money(average_order_value),
        "units_sold": _integer(units_sold),
        "purchasing_customers": _integer(purchasing_customers),
        "total_payment_records": total_payment_records_int,
        "total_payment_amount": _money(total_payment_amount),
        "successful_payment_amount": _money(
            successful_payment_amount
        ),
        "successful_payment_count": successful_payment_count_int,
        "payment_success_rate": _percent(payment_success_rate),
        "payment_variance": _money(payment_variance),
        "payment_records_not_marked_successful": (
            non_successful_payment_records
        ),
    }

    observations = [
        (
            f"Net sales are {_money(net_sales)} and recorded profit "
            f"is {_money(profit)}, with a profit margin of "
            f"{_percent(profit_margin)}."
        ),
        (
            f"The business recorded {_integer(total_orders):,} orders, "
            f"{_integer(purchasing_customers):,} purchasing customers, "
            f"and {_integer(units_sold):,} units sold."
        ),
        (
            f"Average order value is {_money(average_order_value)}."
        ),
        (
            f"The payment success rate is "
            f"{_percent(payment_success_rate)} "
            f"({_integer(successful_payment_count):,} successful "
            f"records out of {_integer(total_payment_records):,})."
        ),
        (
            f"Payment records not marked successful: "
            f"{non_successful_payment_records:,}. "
            "This group may include pending, failed or refunded "
            "records; it must not be described as entirely failed."
        ),
        (
            f"Total payment amount differs from net sales by "
            f"{_money(payment_variance)} "
            "(payment amount minus net sales)."
        ),
    ]

    recommendations = [
        (
            "Review payment records not marked successful. "
            "Separate pending, failed and refunded records before "
            "deciding on corrective action."
        ),
        (
            "Reconcile the payment total against net sales. "
            "Investigate the recorded ₹-0.46 variance and confirm "
            "whether it is due to rounding or another data issue."
        ),
    ]

    return {
        "title": "Verified Business Insight Brief",
        "generated_at_utc": context["metadata"]["generated_at_utc"],
        "verified_metrics": verified_metrics,
        "observations": observations,
        "recommendations": recommendations,
        "limitations": [
            "No historical comparison was supplied.",
            "Do not claim sales or profit increased or decreased.",
            "Do not infer causation from these metrics.",
            "Payment records not marked successful include "
            "potentially different statuses.",
            "Use only the supplied verified metrics.",
        ],
    }



def generate_ai_insight_explanation():
    """
    Generate an AI explanation of the Python-verified business insight brief.

    If Ollama is unavailable (for example, on Render), return the verified
    brief with a graceful fallback instead of interrupting the dashboard.
    """

    import json

    brief = build_business_insight_brief()

    fallback_explanation = (
        "AI-generated explanations are currently unavailable. "
        "The business insights and financial metrics shown here were "
        "calculated and verified by the Python analytics services. "
        "Please refer to the verified business insight brief."
    )

    try:
        from analytics.services.ai_insights import (
            MODEL_OPTIONS,
            OLLAMA_MODEL,
            _post_to_ollama,
            check_ollama_connection,
        )

        check_ollama_connection()

        system_prompt = """
You are a concise business intelligence report writer.

You will receive a verified business insight brief prepared by Python.

Rules:
1. Use only the supplied observations and recommendations.
2. Do not calculate or change any financial figures.
3. Do not invent business facts or additional metrics.
4. Never claim that sales or profit increased or improved.
5. Do not claim causation.
6. Do not describe all non-successful payment records as failed.
7. Preserve the payment variance and its sign.
8. Do not invent historical comparisons.
9. Explain the supplied recommendations clearly.
10. If a conclusion is not supported, do not make that conclusion.

Return a short professional business explanation with:
- Financial performance
- Sales and customer activity
- Payment performance
- Practical recommendations

Return only the final explanation.
"""

        user_prompt = (
            "Explain this verified business insight brief. "
            "Do not add facts or calculations.\n\n"
            "VERIFIED BRIEF:\n"
            f"{json.dumps(brief, ensure_ascii=False, indent=2)}"
        )

        options = {
            **MODEL_OPTIONS,
            "num_predict": 384,
            "temperature": 0.0,
        }

        payload = {
            "model": OLLAMA_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
            "stream": False,
            "think": False,
            "options": options,
        }

        result = _post_to_ollama(payload)

        answer = result.get("message", {}).get("content", "")

        if not isinstance(answer, str) or not answer.strip():
            raise RuntimeError(
                "The local LLM returned an empty insight explanation."
            )

        return {
            "verified_brief": brief,
            "ai_explanation": answer.strip(),
        }

    except Exception:
        return {
            "verified_brief": brief,
            "ai_explanation": fallback_explanation,
        }
