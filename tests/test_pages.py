"""The site is now one page per board; these tests keep the split consistent.

Chrome, nav and data-derived counts live in site/ and scripts/build_pages.py.
Editing a generated page by hand, or adding a board without a page, must fail
here instead of shipping a site whose nav points at nothing.
"""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_pages import PAGES, render_all

NAV_EXPECTED = {page["file"] for page in PAGES if page["nav"]}


class SitePageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rendered = render_all()

    def test_generated_pages_match_disk(self):
        for name, expected in self.rendered.items():
            with self.subTest(page=name):
                path = ROOT / name
                self.assertTrue(path.is_file(), f"missing {name}")
                self.assertEqual(path.read_text(encoding="utf-8"), expected,
                                 f"{name} is stale; rerun scripts/build_pages.py")

    def test_every_page_has_one_h1_and_shared_chrome(self):
        for name, html in self.rendered.items():
            with self.subTest(page=name):
                self.assertEqual(html.count("<h1"), 1)
                self.assertRegex(html, r'href="css/style\.css\?v=[a-f0-9]{12}"')
                self.assertRegex(html, r'src="data/offline-data\.js\?v=[a-f0-9]{12}"')
                self.assertRegex(html, r'src="js/app\.js\?v=[a-f0-9]{12}"')
                self.assertLess(html.index('src="data/offline-data.js?v='),
                                html.index('src="js/app.js?v='))
                self.assertIn('aria-label="页面导航"', html)

    def test_nav_links_resolve_and_mark_current_page(self):
        for name, html in self.rendered.items():
            with self.subTest(page=name):
                hrefs = set(re.findall(r'<a href="([^"]+\.html)"', html))
                self.assertTrue(NAV_EXPECTED.issubset(hrefs),
                                f"{name} nav missing: {NAV_EXPECTED - hrefs}")
                self.assertEqual(html.count('aria-current="page"'),
                                 0 if name == "index.html" else 1)

    def test_no_same_page_anchors_remain(self):
        for name, html in self.rendered.items():
            with self.subTest(page=name):
                anchors = re.findall(r'href="#([^"]*)"', html)
                self.assertEqual([anchor for anchor in anchors if anchor != "main-content"], [])
                self.assertIn('class="skip-link" href="#main-content"', html)


    def test_boards_are_split_by_container(self):
        expectations = {
            "library.html": 'id="cards"',
            "analyses.html": 'id="analyses-content"',
            "featured.html": 'id="featured-grid"',
            "deep-reads.html": 'id="deep-read-list"',
            "career-topic.html": 'id="career-topic-content"',
            "ai-supplement.html": 'id="ai-supplement-content"',
            "math-supplement.html": 'id="math-supplement-content"',
            "math-modeling.html": 'id="math-modeling-content"',
            "cybersecurity.html": 'id="cybersecurity-content"',
        }
        for name, marker in expectations.items():
            with self.subTest(page=name):
                self.assertIn(marker, self.rendered[name])
        # library controls must not leak onto the landing page
        self.assertNotIn('id="search-input"', self.rendered["index.html"])

    def test_legacy_section_bookmarks_redirect_to_pages(self):
        js = (ROOT / "js" / "app.js").read_text(encoding="utf-8")
        expected = {
            "featured": "featured.html",
            "deep-reads": "deep-reads.html",
            "career-topic": "career-topic.html",
            "ai-supplement": "ai-supplement.html",
            "math-supplement": "math-supplement.html",
            "math-modeling": "math-modeling.html",
            "cybersecurity": "cybersecurity.html",
            "library": "library.html",
            "about": "about.html",
        }
        for fragment, page in expected.items():
            with self.subTest(fragment=fragment):
                key = f'"{fragment}"' if "-" in fragment else fragment
                self.assertIn(f'{key}: "{page}"', js)
        self.assertIn("window.location.replace(legacyPageByHash[legacyHash]", js)

    def test_cross_page_links_use_stable_paper_ids(self):
        js = (ROOT / "js" / "app.js").read_text(encoding="utf-8")
        self.assertNotIn('"#library"', js)
        self.assertIn('makePaperLink("library.html", record.paper_id', js)
        self.assertIn('makePaperLink("library.html", paper.id', js)
        self.assertNotIn('library.html?q=" + encodeURIComponent(meta.title)', js)
        self.assertIn('params.set("paper", paperId)', js)


if __name__ == "__main__":
    unittest.main()