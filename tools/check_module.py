import ast
import itertools
import re
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from preview import ROOT, PUBLIC_ASSETS, catalog, render_page

class ModuleChecks(unittest.TestCase):
    def test_manifest_and_python(self):
        manifest = ast.literal_eval((ROOT / "__manifest__.py").read_text())
        self.assertEqual(manifest["depends"], ["website"])
        self.assertTrue(manifest["installable"])
        self.assertTrue(manifest["version"].startswith("19.0."))
        for path in manifest["data"]:
            ET.parse(ROOT / path)
        for asset in manifest["assets"]["web.assets_frontend"]:
            self.assertTrue((ROOT.parent / asset).is_file())
        for path, (asset, content_type) in PUBLIC_ASSETS.items():
            self.assertTrue((ROOT / asset).is_file(), path)
            self.assertGreater((ROOT / asset).stat().st_size, 1000)
        for source in ROOT.rglob("*.py"):
            ast.parse(source.read_text(), filename=str(source))
        controller = (ROOT / "controllers/main.py").read_text()
        self.assertNotIn(".sudo(", controller)
        self.assertNotIn("request.env", controller)
        self.assertEqual(controller.count('auth="public"'), 3)

    def test_home_and_navigation(self):
        home = render_page("/fitness")
        self.assertIn('dir="rtl"', home)
        for anchor in ("services", "portfolio", "trainers", "packages", "contact"):
            self.assertIn(f'id="{anchor}"', home)
        for p in catalog.PACKAGES:
            self.assertIn(f'/fitness/checkout?package={p["id"]}', home)
        self.assertIn("السعر: غير محدد", home)
        self.assertIn("السياسات", render_page("/fitness/policies"))

    def test_all_mock_outcomes(self):
        for p, provider, outcome in itertools.product(catalog.PACKAGES, catalog.PROVIDERS, catalog.OUTCOMES):
            q = {"package": [p["id"]], "provider": [provider["id"]], "result": [outcome["id"]]}
            state = catalog.demo_context(q)
            self.assertFalse(state["invalid"])
            self.assertEqual(state["selected_outcome"], outcome)
            markup = render_page("/fitness/checkout", q)
            self.assertIn('role="status"', markup)
            self.assertIn(outcome["message"], markup)
            self.assertEqual(len(re.findall(' checked="checked"', markup)), 1)

    def test_invalid_and_repeat(self):
        for q in (
            {"package": ["<script>"], "provider": ["tabby"], "result": ["success"]},
            {"package": ["8", "32"], "provider": ["tabby"], "result": ["success"]},
            {"package": ["8"], "provider": ["fake"], "result": ["success"]},
            {"result": ["success"]},
        ):
            self.assertTrue(catalog.demo_context(q)["invalid"])
            markup = render_page("/fitness/checkout", q)
            self.assertIn('role="alert"', markup)
            self.assertNotIn('role="status"', markup)
            self.assertNotIn("<script>", markup)
        self.assertIsNone(catalog.demo_context({})["selected_outcome"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
