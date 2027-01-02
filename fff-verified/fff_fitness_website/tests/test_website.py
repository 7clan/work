from odoo.tests import HttpCase, tagged


@tagged("post_install", "-at_install")
class TestFFFWebsite(HttpCase):
    def test_home_is_read_only_preview(self):
        response = self.url_open("/fff")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Feminine Force Fitness", response.text)
        self.assertIn("noindex", response.headers.get("X-Robots-Tag", ""))
        self.assertNotIn("/fff/checkout", response.text)
