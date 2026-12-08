import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_pages import render_all


class FrontendNavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = render_all()
        cls.js = (ROOT / "js" / "app.js").read_text(encoding="utf-8")

    def test_homepage_links_directly_to_abstract_analysis(self):
        home = self.pages["index.html"]
        self.assertRegex(home, r'<a class="entry-card" href="analyses\.html">')
        self.assertIn("摘要级逐篇分析", home)

    def test_library_and_analysis_expose_return_context_and_paper_state(self):
        for page in ("library.html", "analyses.html", "deep-reads.html"):
            with self.subTest(page=page):
                self.assertIn('id="return-context"', self.pages[page])
        self.assertIn('params.set("paper"', self.js)
        self.assertIn('params.get("paper")', self.js)
        self.assertIn('get("return")', self.js)
        self.assertIn('window.addEventListener("popstate"', self.js)

    def test_all_library_and_analysis_filters_round_trip_in_url(self):
        for key in ("q", "direction", "year", "language", "type", "sort", "strength", "flag", "paper", "open"):
            with self.subTest(key=key):
                self.assertIn(f'params.get("{key}")', self.js)
        self.assertIn('setParam(params, "open", openYears, "")', self.js)
        self.assertIn('"none"', self.js)

    def test_analysis_search_includes_paper_title_and_indexes_papers_by_id(self):
        self.assertIn("paperById[record.paper_id]", self.js)
        self.assertRegex(self.js, r'var hay = \[meta\.title, meta\.venue, meta\.doi, record\.paper_id')

    def test_global_sorts_do_not_get_reordered_by_year_groups(self):
        self.assertIn('var globalSort = state.sort === "title" || state.sort === "cites"', self.js)
        self.assertIn('if (globalSort)', self.js)
        self.assertIn('className = "cards library-global-cards"', self.js)
        self.assertIn('yearActions.hidden = globalSort', self.js)

    def test_filtered_analysis_opens_first_visible_group_and_lazy_renders(self):
        self.assertIn("var firstVisibleGroup = true", self.js)
        self.assertIn("if (details.open) renderGroup()", self.js)
        self.assertGreaterEqual(self.js.count("details.appendChild(summary);"), 3)
        self.assertIn("function renderGroup()", self.js)

    def test_loader_uses_page_specific_dependencies_and_shared_error_region(self):
        self.assertIn('data.papers = value.papers || []', self.js)
        self.assertIn('data.directions = value.directions || []', self.js)
        self.assertIn('function pageDataPaths()', self.js)
        self.assertIn('id="app-error"', self.pages["index.html"])
        self.assertIn('id="app-retry"', self.pages["index.html"])
        self.assertNotIn("cardsBox.parentNode.insertBefore", self.js)
        self.assertIn('if (analysesBox) paths.push("data/paper-analyses.json")', self.js)
        self.assertIn('if (deepReadBox) paths.push("data/deep-reads.json")', self.js)

    def test_clear_returns_focus_to_search_and_skip_link_is_first_focus_target(self):
        self.assertIn("searchInput.focus()", self.js)
        self.assertIn("function restoreHashTarget()", self.js)
        self.assertIn("window.addEventListener(\"hashchange\", restoreHashTarget)", self.js)
        self.assertIn("target.focus({ preventScroll: true })", self.js)
        self.assertIn("target.scrollIntoView({ block: \"start\" })", self.js)
        for page in self.pages.values():
            self.assertIn('class="skip-link" href="#main-content"', page)
            self.assertIn('id="main-content" tabindex="-1"', page)

    def test_cross_links_use_stable_ids_not_title_queries(self):
        self.assertIn('makePaperLink("library.html", paper.id', self.js)
        self.assertNotIn('library.html?q=" + encodeURIComponent(meta.title)', self.js)
        self.assertNotIn('library.html?q=" + encodeURIComponent(paper.title)', self.js)


if __name__ == "__main__":
    unittest.main()
