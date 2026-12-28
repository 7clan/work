from odoo.tests import HttpCase, tagged

@tagged("-at_install", "post_install")
class TestFitnessWebsite(HttpCase):
    def test_public_home(self):
        r = self.url_open("/fitness")
        self.assertEqual(r.status_code, 200)
        self.assertIn('id="services"', r.text)
        self.assertIn('id="packages"', r.text)
        self.assertIn("noindex", r.headers.get("X-Robots-Tag", ""))

    def test_demo_success(self):
        r = self.url_open("/fitness/checkout?package=8&provider=tabby&result=success")
        self.assertEqual(r.status_code, 200)
        self.assertIn("لم يُخصم أي مبلغ", r.text)
        self.assertIn('role="status"', r.text)

    def test_bad_query(self):
        for url in (
            "/fitness/checkout?package=invalid&provider=tabby&result=success",
            "/fitness/checkout?package=8&package=32&provider=tabby&result=success",
        ):
            r = self.url_open(url)
            self.assertEqual(r.status_code, 200)
            self.assertIn('role="alert"', r.text)
            self.assertNotIn('role="status"', r.text)
