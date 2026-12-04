from django.test import TestCase


class TestError404(TestCase):
    def test_unknown_url_returns_custom_404_page(self) -> None:
        response = self.client.get("/this-page-does-not-exist/")

        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, "404.html")
        self.assertContains(response, "Page not found", status_code=404)
