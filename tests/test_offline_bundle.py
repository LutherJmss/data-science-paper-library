"""Guards for the offline (file://) data bundle.

The site must work when index.html is opened directly, which means the data has
to arrive through a classic <script> instead of fetch(). These tests keep the
generated bundle, the page's script order and the loader's preference aligned.
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_offline_bundle import SOURCES

MARKER = "window.__LIBRARY_DATA__ = "


def parse_bundle():
    text = (ROOT / "data" / "offline-data.js").read_text(encoding="utf-8")
    if MARKER not in text:
        raise AssertionError("offline bundle has no window.__LIBRARY_DATA__ assignment")
    body = text.split(MARKER, 1)[1].rstrip()
    if not body.endswith(";"):
        raise AssertionError("offline bundle assignment must end with ';'")
    return json.loads(body[:-1])


class OfflineBundleTests(unittest.TestCase):
    def test_bundle_matches_every_source_json(self):
        bundle = parse_bundle()
        self.assertEqual(set(bundle), {key for key, _ in SOURCES})
        for key, rel in SOURCES:
            with self.subTest(source=rel):
                self.assertEqual(bundle[key], json.loads((ROOT / rel).read_text(encoding="utf-8")))

    def test_bundle_carries_full_main_library(self):
        bundle = parse_bundle()
        self.assertEqual(len(bundle["papers"]["papers"]), 1000)
        self.assertEqual(len(bundle["math_modeling_papers"]["papers"]), 142)
        self.assertEqual(len(bundle["cybersecurity_papers"]["papers"]), 254)

    def test_index_loads_bundle_before_app(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('src="data/offline-data.js?v=', html)
        self.assertIn('src="js/app.js?v=', html)
        self.assertLess(html.index('src="data/offline-data.js?v='),
                        html.index('src="js/app.js?v='))

    def test_loader_consults_bundle_before_fetch(self):
        js = (ROOT / "js" / "app.js").read_text(encoding="utf-8")
        # The bundle must be captured before the loader is defined, and inside
        # loadJSON the bundle check must precede the fetch fallback.
        self.assertLess(js.index("__LIBRARY_DATA__"), js.index("function loadJSON"))
        loader = js.index("function loadJSON")
        self.assertLess(js.index("OFFLINE &&", loader), js.index("fetch(", loader))

    def test_no_bare_data_fetch_remains(self):
        js = (ROOT / "js" / "app.js").read_text(encoding="utf-8")
        for _, rel in SOURCES:
            with self.subTest(source=rel):
                self.assertNotIn(f'fetch("{rel}"', js,
                                 f"{rel} must be loaded through loadJSON()")


if __name__ == "__main__":
    unittest.main()