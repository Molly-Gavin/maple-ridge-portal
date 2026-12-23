from django.test import TestCase


class ErrorPageTests(TestCase):

    def test_missing_page_shows_custom_404(self):
        # Ask for an address that doesn't exist
        response = self.client.get("/this-page-does-not-exist/")

        # The server should answer "Not Found"
        self.assertEqual(response.status_code, 404)

        # Our 404.html should be the page used
        self.assertTemplateUsed(response, "404.html")

        # status_code=404 tells assertContains to expect a 404 and not a 200
        self.assertContains(response, "Page not found", status_code=404)