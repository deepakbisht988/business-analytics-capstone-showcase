
from django.test import TestCase
from django.contrib.auth import get_user_model
from unittest.mock import patch


class DashboardPageTests(TestCase):

    def setUp(self):
        User = get_user_model()

        self.user = User.objects.create_user(
            username="dashboard_test_user",
            password="TestPassword123!"
        )

    @patch("dashboard.views.get_business_metrics")
    @patch("dashboard.views.get_dashboard_chart_data")
    def test_homepage_renders_dashboard_content(
        self,
        mock_chart_data,
        mock_metrics
    ):
        self.client.force_login(self.user)

        mock_metrics.return_value = {}
        mock_chart_data.return_value = {}

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Business Intelligence Dashboard")
        self.assertContains(response, "Monthly Sales and Profit")
        self.assertContains(response, "Payment Reconciliation")

        mock_metrics.assert_called_once()
        mock_chart_data.assert_called_once()

    def test_login_page_renders_login_form(self):
        response = self.client.get("/accounts/login/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="username"')
        self.assertContains(response, 'name="password"')
