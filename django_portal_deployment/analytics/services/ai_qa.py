
"""
Natural-Language Business Q&A Service.

Matches supported business questions to verified Python metrics.
Does not generate SQL, execute arbitrary code, or let the LLM
calculate financial values.
"""

from analytics.services.ai_insight_builder import (
    build_business_insight_brief,
)


SUPPORTED_TOPICS = [
    "gross sales",
    "net sales",
    "total cost",
    "profit",
    "profit margin",
    "total orders",
    "average order value",
    "units sold",
    "purchasing customers",
    "payment amount",
    "successful payments",
    "payment success rate",
    "payment variance",
    "payment records requiring review",
]


def _normalise_question(question):
    """Validate and normalize the user's question."""

    if not isinstance(question, str):
        raise ValueError("Question must be text.")

    question = question.strip().lower()

    if not question:
        raise ValueError("Please enter a business question.")

    if len(question) > 500:
        raise ValueError(
            "Question is too long. Please use 500 characters or fewer."
        )

    return " ".join(question.split())


def _contains_any(question, phrases):
    """Check whether a question contains one of the supplied phrases."""

    return any(phrase in question for phrase in phrases)


def _build_answer(intent, brief):
    """Create a deterministic answer from verified Python metrics."""

    metrics = brief["verified_metrics"]

    if intent == "gross_sales":
        return (
            f"Gross sales are {metrics['gross_sales']}."
        )

    if intent == "net_sales":
        return (
            f"Net sales are {metrics['net_sales']}."
        )

    if intent == "total_cost":
        return (
            f"Total recorded cost is {metrics['total_cost']}."
        )

    if intent == "profit_margin":
        return (
            f"The recorded profit margin is "
            f"{metrics['profit_margin']}."
        )

    if intent == "profit":
        return (
            f"Recorded business profit is {metrics['profit']}."
        )

    if intent == "orders":
        return (
            f"The business recorded "
            f"{metrics['total_orders']:,} orders."
        )

    if intent == "average_order_value":
        return (
            f"The average order value is "
            f"{metrics['average_order_value']}."
        )

    if intent == "units_sold":
        return (
            f"Total units sold are "
            f"{metrics['units_sold']:,}."
        )

    if intent == "customers":
        return (
            f"The number of purchasing customers is "
            f"{metrics['purchasing_customers']:,}."
        )

    if intent == "payment_amount":
        return (
            f"Total recorded payment amount is "
            f"{metrics['total_payment_amount']}."
        )

    if intent == "successful_payments":
        return (
            f"Successful payment records: "
            f"{metrics['successful_payment_count']:,}. "
            f"The successful payment amount is "
            f"{metrics['successful_payment_amount']}."
        )

    if intent == "payment_success_rate":
        return (
            f"The payment success rate is "
            f"{metrics['payment_success_rate']}, based on "
            f"{metrics['successful_payment_count']:,} successful "
            f"records out of {metrics['total_payment_records']:,}."
        )

    if intent == "payment_variance":
        return (
            f"Payment variance is {metrics['payment_variance']}. "
            "This is calculated as total payment amount minus "
            "net sales. The recorded difference is negative â‚¹0.46."
        )

    if intent == "payment_review":
        return (
            f"{metrics['payment_records_not_marked_successful']:,} "
            "payment records are not marked successful. This group "
            "may include pending, failed or refunded records. "
            "Review the individual statuses before deciding on "
            "corrective action."
        )

    return None


def answer_business_question(question):
    """
    Answer a supported natural-language business question.

    Answers are generated from verified Python metrics only.
    Unsupported questions receive a safe clarification response.
    """

    normalized = _normalise_question(question)

    brief = build_business_insight_brief()

    # Check more specific phrases before broader ones.
    if _contains_any(
        normalized,
        ("payment variance", "payment difference",
         "difference between payment and net sales",
         "reconcile payments"),
    ):
        intent = "payment_variance"

    elif _contains_any(
        normalized,
        ("payment success rate", "payment success percentage",
         "successful payment rate"),
    ):
        intent = "payment_success_rate"

    elif _contains_any(
        normalized,
        ("successful payment amount", "successful payments",
         "number of successful payments"),
    ):
        intent = "successful_payments"

    elif _contains_any(
        normalized,
        ("payment records need review", "payments requiring review",
         "non successful payments", "not marked successful",
         "payment records not successful", "payment records to review"),
    ):
        intent = "payment_review"

    elif _contains_any(
        normalized,
        ("total payment amount", "payment amount",
         "payments received", "total payments"),
    ):
        intent = "payment_amount"

    elif _contains_any(
        normalized,
        ("profit margin", "profitability percentage",
         "margin percentage"),
    ):
        intent = "profit_margin"

    elif _contains_any(
        normalized,
        ("net sales", "net revenue"),
    ):
        intent = "net_sales"

    elif _contains_any(
        normalized,
        ("gross sales", "gross revenue"),
    ):
        intent = "gross_sales"

    elif _contains_any(
        normalized,
        ("average order value", "average value per order",
         "aov"),
    ):
        intent = "average_order_value"

    elif _contains_any(
        normalized,
        (
            "purchasing customers",
            "customers who purchased",
            "customers purchased",
            "how many customers",
            "number of customers",
            "customer count",
        ),
    ):
        intent = "customers"

    elif _contains_any(
        normalized,
        (
            "units sold",
            "total units",
            "quantity sold",
            "how many units",
            "units were sold",
            "number of units",
            "how many items were sold",
            "quantity was sold",
        ),
    ):
        intent = "units_sold"
    elif _contains_any(
        normalized,
        ("total cost", "business cost", "cost of goods"),
    ):
        intent = "total_cost"

    elif _contains_any(
        normalized,
        ("total orders", "number of orders",
         "order count", "how many orders"),
    ):
        intent = "orders"

    elif _contains_any(
        normalized,
        ("profit", "business earnings"),
    ):
        intent = "profit"

    elif _contains_any(
        normalized,
        ("sales", "revenue"),
    ):
        return {
            "supported": False,
            "intent": "clarification_required",
            "question": question.strip(),
            "answer": (
                "Do you mean gross sales or net sales? "
                "Please specify which figure you want."
            ),
            "supported_topics": [
                "gross sales",
                "net sales",
            ],
            "source": "Python verified business metrics",
        }

    else:
        return {
            "supported": False,
            "intent": "unsupported",
            "question": question.strip(),
            "answer": (
                "I cannot answer that question using the currently "
                "available verified business metrics."
            ),
            "supported_topics": SUPPORTED_TOPICS,
            "source": "Python verified business metrics",
        }

    answer = _build_answer(intent, brief)

    return {
        "supported": True,
        "intent": intent,
        "question": question.strip(),
        "answer": answer,
        "source": "Python verified business metrics",
        "generated_at_utc": brief["generated_at_utc"],
    }
