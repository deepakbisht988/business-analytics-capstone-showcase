
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from analytics.services.metrics import (
    get_business_metrics,
    get_dashboard_chart_data,
)


@login_required
def home(request):
    """
    Main BI dashboard.

    Retrieves live KPIs and chart data from MySQL.
    """

    metrics = get_business_metrics()
    chart_data = get_dashboard_chart_data()

    context = {
        "metrics": metrics,
        "chart_data": chart_data,
    }

    return render(
        request,
        "dashboard/home.html",
        context
    )
