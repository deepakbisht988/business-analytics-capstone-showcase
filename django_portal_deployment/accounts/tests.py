
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class PortalAuthenticationTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            username="portal_test_user",
            password="TestPassword!2026"
        )

    def test_login_page_is_accessible(self):
        response = self.client.get(reverse("login"))
        self.assertEqual(response.status_code, 200)

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("dashboard_home"))
        self.assertEqual(response.status_code, 302)

    def test_analytics_pages_require_login(self):
        protected_urls = [
            reverse("analytics_overview"),
            reverse("sales_analysis"),
            reverse("customer_analysis"),
            reverse("product_analysis"),
            reverse("regional_employee_analysis"),
            reverse("profitability_analysis"),
            reverse("operations_analysis"),
        ]

        for url in protected_urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 302)

    def test_valid_user_can_login(self):
        logged_in = self.client.login(
            username="portal_test_user",
            password="TestPassword!2026"
        )
        self.assertTrue(logged_in)

    def test_invalid_credentials_are_rejected(self):
        logged_in = self.client.login(
            username="portal_test_user",
            password="WrongPassword"
        )
        self.assertFalse(logged_in)

    def test_admin_requires_staff_permission(self):
        self.client.login(
            username="portal_test_user",
            password="TestPassword!2026"
        )

        response = self.client.get(reverse("admin:index"))
        self.assertEqual(response.status_code, 302)
