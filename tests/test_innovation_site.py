import json
import re
import subprocess
import sys
import unittest
from pathlib import Path
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[1]
INNOVATION = ROOT / "innovation"
sys.path.insert(0, str(ROOT / "scripts"))
from paper_analysis import evidence_for, normalize_abstract, normalize_quote
sys.path.insert(0, str(INNOVATION))
from build_data import build as build_innovation_data


class IsolatedInnovationSiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((INNOVATION / "data" / "innovation-data.json").read_text(encoding="utf-8"))
        cls.analyses = json.loads((ROOT / "data" / "paper-analyses.json").read_text(encoding="utf-8"))["analyses"]
        cls.analysis_by_id = {record["paper_id"]: record for record in cls.analyses}
        cls.abstract_index = json.loads((ROOT / ".research" / "abstract_index.json").read_text(encoding="utf-8"))
        cls.analyses_by_id = set(cls.analysis_by_id)
        cls.papers = json.loads((ROOT / "data" / "papers.json").read_text(encoding="utf-8"))["papers"]

    def test_generated_bundle_is_current(self):
        self.assertEqual(build_innovation_data(check=True), 0)
        bundle = (INNOVATION / "data" / "innovation-data.js").read_text(encoding="utf-8")
        marker = "window.__INNOVATION_DATA__ = "
        self.assertIn(marker, bundle)
        self.assertEqual(json.loads(bundle.split(marker, 1)[1].rstrip()[:-1]), self.data)

    def test_filter_and_view_query_parameters_round_trip(self):
        script = (
            "const s=require(process.argv[1]);"
            "const state={view:'records',q:'TabPFN',direction:'统计学习与机器学习',year:'2025',"
            "strength:'high',flag:'',paper:'ML-157',page:2};"
            "const query=s.serialize(state);"
            "process.stdout.write(JSON.stringify({query,restored:s.parse('?'+query)}));"
        )
        result = subprocess.run(["node", "-e", script, str(INNOVATION / "assets" / "url-state.js")],
                                check=True, capture_output=True, text=True, encoding="utf-8")
        output = json.loads(result.stdout)
        self.assertEqual(output["restored"], {
            "view": "records", "q": "TabPFN", "direction": "统计学习与机器学习", "year": "2025",
            "strength": "high", "flag": "", "paper": "ML-157", "page": 2,
        })

    def test_filter_controls_restore_from_query_state(self):
        source = (INNOVATION / "assets" / "site.js").read_text(encoding="utf-8")
        start = source.index('populateFilters(); readUrl();')
        self.assertLess(start, source.index('setView(state.view, false); renderRecords(false);', start))

    def test_only_non_template_abstract_analyses_are_published(self):
        template_text = {
            "摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。",
            "摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。",
        }
        expected = {record["paper_id"] for record in self.analyses
                    if not any(value in template_text for value in record.get("innovation", []))}
        actual = {record["paper_id"] for record in self.data["records"]}
        self.assertEqual(self.data["meta"]["records_count"], 735)
        self.assertEqual(actual, expected)
        self.assertTrue(actual.issubset(self.analyses_by_id))
        self.assertEqual(self.data["meta"]["template_excluded"], 162)
        self.assertTrue(all(record["evidence_status"].startswith("摘要级分析") for record in self.data["records"]))

    def test_record_content_is_transcribed_from_existing_analysis(self):
        source = {record["paper_id"]: record for record in self.analyses}
        papers = {record["id"]: record for record in self.papers}
        self.assertEqual(sum(bool(record["direction_note"]) for record in self.data["records"]), 31)
        for record in self.data["records"]:
            original = source[record["paper_id"]]
            paper = papers[record["paper_id"]]
            self.assertEqual(record["title"], paper["title"])
            self.assertEqual(record["innovation"], original["innovation"])
            self.assertEqual(record["quote"], original["quote"])
            self.assertEqual(record["limitations"], original["limitations"])
        self.assertIn("不等于分析推论充分", self.data["meta"]["evidence_boundary"])

    def test_each_published_quote_is_traceable_to_stored_abstract(self):
        papers = {paper["id"]: paper for paper in self.papers}
        for record in self.data["records"]:
            with self.subTest(paper=record["paper_id"]):
                source_record = self.analysis_by_id[record["paper_id"]]
                evidence = evidence_for(papers[record["paper_id"]], self.abstract_index)
                self.assertIsNotNone(evidence)
                self.assertIn(normalize_quote(record["quote"]), normalize_abstract(evidence["abstract"]))
                self.assertEqual(record["quote"], source_record["quote"])

        brief = (ROOT / "INNOVATION_BRIEF.md").read_text(encoding="utf-8")
        numbers = [int(value) for value in re.findall(r"^## 机会 (\d+)｜", brief, flags=re.M)]
        self.assertEqual(numbers, list(range(1, 13)))
        self.assertEqual(len(self.data["opportunities"]), 12)
        for item in self.data["opportunities"]:
            self.assertTrue(item["status"].startswith("摘要级候选"))
            for field in ("命题", "证据与缺口", "最小实验", "证伪条件", "当前摘要依据"):
                self.assertTrue(item["fields"][field])
            self.assertTrue(item["references"])
        self.assertTrue(any("待全文及库外相关工作核查" in item["status"] for item in self.data["opportunities"]))

    def test_lqo_trial_is_separate_and_carries_its_validity_limits(self):
        pilot = self.data["pilot"]
        self.assertIn("小规模试点", pilot["status"])
        self.assertEqual(pilot["source"], "research/lqo-gate/README.md")
        self.assertTrue(any("22 条测试查询" in line for line in pilot["results"]))
        self.assertTrue(any("0.387×" in line and "0/22" in line for line in pilot["results"]))
        self.assertTrue(any("统计功效有限" in line for line in pilot["limitations"]))
        self.assertTrue(any("并发与冷缓存" in line for line in pilot["limitations"]))

    def test_view_navigation_does_not_carry_a_paper_selection_into_other_sections(self):
        js = (INNOVATION / "assets" / "site.js").read_text(encoding="utf-8")
        url_state = (INNOVATION / "assets" / "url-state.js").read_text(encoding="utf-8")
        self.assertIn('state.view === "records" ? state.paper : ""', url_state)
        site_js = (INNOVATION / "assets" / "site.js").read_text(encoding="utf-8")
        self.assertIn("var chosen = state.paper ? recordsById[state.paper] : null", site_js)

    def test_site_is_self_contained_and_not_registered_in_paper_site(self):
        html = (INNOVATION / "index.html").read_text(encoding="utf-8")
        js = (INNOVATION / "assets" / "site.js").read_text(encoding="utf-8")
        css = (INNOVATION / "assets" / "site.css").read_text(encoding="utf-8")
        self.assertIn('src="data/innovation-data.js"', html)
        self.assertIn('href="assets/site.css"', html)
        self.assertNotIn("offline-data.js", html + js)
        self.assertNotIn("js/app.js", html + js)
        self.assertNotIn("../site/base.html", html + js)
        self.assertNotRegex(css, r"url\(/")
        self.assertNotRegex(html, r"(?:href|src)=\"/(?!/)")
        build_pages = (ROOT / "scripts" / "build_pages.py").read_text(encoding="utf-8")
        package_script = (ROOT / "scripts" / "package_delivery.py").read_text(encoding="utf-8")
        self.assertEqual(build_pages.count('"file": "'), 11)
        self.assertNotIn('"innovation/', package_script)

    def test_relative_site_resources_remain_under_github_pages_project_prefix(self):
        html = (INNOVATION / "index.html").read_text(encoding="utf-8")
        refs = re.findall(r"(?:href|src)=\"([^\"]+)\"", html)
        base = "https://example.github.io/data-science-paper-library/innovation/"
        for ref in refs:
            if ref.startswith(("https://", "http://", "mailto:", "#")):
                continue
            resolved = urljoin(base, ref)
            with self.subTest(reference=ref):
                self.assertTrue(urlsplit(resolved).path.startswith("/data-science-paper-library/innovation/"))

    def test_interactions_are_native_local_and_evidence_labeled(self):
        html = (INNOVATION / "index.html").read_text(encoding="utf-8")
        js = (INNOVATION / "assets" / "site.js").read_text(encoding="utf-8")
        self.assertIn('role="status" aria-live="polite"', html)
        self.assertIn('type="search"', html)
        self.assertIn('data-view="records"', html)
        self.assertIn('data-view="opportunities"', html)
        self.assertIn('data-view="pilot"', html)
        self.assertIn("摘要级", js)
        self.assertIn("摘要级候选", html)
        self.assertNotRegex(html + js, r"https?://(?:unpkg|cdn\.|cdnjs)")


if __name__ == "__main__":
    unittest.main()
