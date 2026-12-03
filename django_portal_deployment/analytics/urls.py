
from django.urls import path
from . import views


urlpatterns = [
    path("", views.overview, name="analytics_overview"),

    path("sales/", views.sales, name="sales_analysis"),

    path("customers/", views.customers, name="customer_analysis"),

    path("products/", views.products, name="product_analysis"),

    path(
        "regional-employee/",
        views.regional_employee,
        name="regional_employee_analysis",
    ),

    path(
        "profitability/",
        views.profitability,
        name="profitability_analysis",
    ),

    path("operations/", views.operations, name="operations_analysis"),

    path("ai-insights/", views.ai_insights, name="ai_insights"),
]
