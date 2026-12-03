
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from analytics.services.analytics_queries import (
    get_sales_analysis,
    get_customer_analysis,
    get_product_analysis,
    get_regional_employee_analysis,
    get_profitability_analysis,
    get_operations_analysis,
)

from analytics.services.ai_insight_builder import (
    build_business_insight_brief,
    generate_ai_insight_explanation,
)

from analytics.services.ai_qa import answer_business_question

@login_required
def overview(request):
    """Analytics landing page."""

    return render(
        request,
        "analytics/overview.html"
    )


@login_required
def sales(request):
    return render_analysis(
        request,
        "Sales Analysis",
        "Explore monthly sales trends, profitability, and regional sales.",
        get_sales_analysis(),
    )


@login_required
def customers(request):
    return render_analysis(
        request,
        "Customer Analytics",
        "Explore purchasing customer segments and top customer contributions.",
        get_customer_analysis(),
    )


@login_required
def products(request):
    return render_analysis(
        request,
        "Product Analysis",
        "Evaluate product categories, units sold, sales, and profit.",
        get_product_analysis(),
    )


@login_required
def regional_employee(request):
    return render_analysis(
        request,
        "Regional and Employee Performance",
        "Compare regional results and employee sales and profit contributions.",
        get_regional_employee_analysis(),
    )


@login_required
def profitability(request):
    return render_analysis(
        request,
        "Profitability Analysis",
        "Evaluate margins by discount level and product category.",
        get_profitability_analysis(),
    )


@login_required
def operations(request):
    return render_analysis(
        request,
        "Order and Payment Analysis",
        "Monitor order statuses, payment statuses, and payment methods.",
        get_operations_analysis(),
    )


@login_required
def render_analysis(request, title, description, analysis_data):
    """Render an analytics page using the shared detail template."""

    context = {
        "page_title": title,
        "page_description": description,
        "summary": analysis_data["summary"],
        "charts": analysis_data["charts"],
        "tables": analysis_data["tables"],
    }

    return render(
        request,
        "analytics/detail.html",
        context
    )


@login_required
def ai_insights(request):
    """Display verified business insights and natural-language Q&A."""

    brief = build_business_insight_brief()

    metric_items = [
        (key.replace("_", " ").title(), value)
        for key, value in brief["verified_metrics"].items()
    ]

    context = {
        "brief": brief,
        "metric_items": metric_items,
        "question": "",
        "qa_result": None,
        "ai_explanation": None,
        "ai_error": None,
    }

    if request.method == "POST":
        action = request.POST.get("action", "").strip()

        if action == "ask":
            question = request.POST.get("question", "")
            context["question"] = question

            try:
                context["qa_result"] = answer_business_question(
                    question
                )
            except ValueError as exc:
                context["qa_result"] = {
                    "supported": False,
                    "answer": str(exc),
                    "source": "Input validation",
                }

        elif action == "generate_ai":
            try:
                result = generate_ai_insight_explanation()

                context["brief"] = result["verified_brief"]
                context["ai_explanation"] = result["ai_explanation"]

            except RuntimeError:
                context["ai_error"] = (
                    "The local AI service is unavailable. Check that Ollama is "
                    "running and qwen3:0.6b is installed. Your verified Python "
                    "business metrics remain available."
                )

    return render(
        request,
        "analytics/ai_insights.html",
        context,
    )