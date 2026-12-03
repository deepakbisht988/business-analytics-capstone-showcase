
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AIInsightsViewTests(TestCase):

    def setUp(self):
        user_model = get_user_model()

        self.user = user_model.objects.create_user(
            username="ai_test_user",
            password="TestPassword123!",
        )

        self.url = reverse("ai_insights")

        self.sample_brief = {
            "title": "Business Insight Brief",
            "generated_at_utc": "2026-11-23T00:00:00+00:00",
            "verified_metrics": {
                "profit": "₹22,180,170.09",
                "profit_margin": "22.68%",
            },
            "observations": [
                "Recorded profit is ₹22,180,170.09."
            ],
            "recommendations": [
                "Review payment records not marked successful."
            ],
            "limitations": [
                "No historical comparison was supplied."
            ],
        }

    @patch(
        "analytics.views.build_business_insight_brief"
    )
    def test_ai_insights_requires_login(self, mock_brief):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 302)
        self.assertIn("/accounts/login/", response.url)

        mock_brief.assert_not_called()

    @patch(
        "analytics.views.build_business_insight_brief"
    )
    def test_authenticated_user_can_open_ai_insights(
        self,
        mock_brief,
    ):
        mock_brief.return_value = self.sample_brief

        self.client.force_login(self.user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "analytics/ai_insights.html",
        )

        self.assertContains(response, "Verified Business Metrics")
        self.assertContains(response, "Profit Margin")
        self.assertContains(response, "22.68%")

    @patch(
        "analytics.views.answer_business_question"
    )
    @patch(
        "analytics.views.build_business_insight_brief"
    )
    def test_business_question_returns_answer(
        self,
        mock_brief,
        mock_qa,
    ):
        mock_brief.return_value = self.sample_brief

        mock_qa.return_value = {
            "supported": True,
            "question": "What is our profit?",
            "answer": "Recorded business profit is ₹22,180,170.09.",
            "source": "Python verified business metrics",
        }

        self.client.force_login(self.user)

        response = self.client.post(
            self.url,
            {
                "action": "ask",
                "question": "What is our profit?",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            "Recorded business profit is ₹22,180,170.09.",
        )

        mock_qa.assert_called_once_with("What is our profit?")

    @patch(
        "analytics.views.generate_ai_insight_explanation"
    )
    @patch(
        "analytics.views.build_business_insight_brief"
    )
    def test_ai_explanation_is_generated_on_request(
        self,
        mock_brief,
        mock_explanation,
    ):
        mock_brief.return_value = self.sample_brief

        mock_explanation.return_value = {
            "verified_brief": self.sample_brief,
            "ai_explanation": "This is a test AI explanation.",
        }

        self.client.force_login(self.user)

        response = self.client.post(
            self.url,
            {"action": "generate_ai"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            "This is a test AI explanation.",
        )

        mock_explanation.assert_called_once()

    @patch(
        "analytics.views.generate_ai_insight_explanation"
    )
    @patch(
        "analytics.views.build_business_insight_brief"
    )
    def test_ollama_failure_preserves_verified_metrics(
        self,
        mock_brief,
        mock_explanation,
    ):
        mock_brief.return_value = self.sample_brief
        mock_explanation.side_effect = RuntimeError(
            "Internal connection details"
        )

        self.client.force_login(self.user)

        response = self.client.post(
            self.url,
            {"action": "generate_ai"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "22.68%")
        self.assertContains(
            response,
            "The local AI service is unavailable.",
        )
        self.assertNotContains(
            response,
            "Internal connection details",
        )
