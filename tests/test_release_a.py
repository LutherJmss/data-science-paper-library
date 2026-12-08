import csv
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from build_innovation_insights import validate_brief_template_references
from build_pages import load_tokens, render_all
from csv_export import CSV_COLUMNS, csv_row
from paper_analysis import is_template_record


class ReleaseATests(unittest.TestCase):
    def test_brief_does_not_rely_on_template_records(self):
        analyses = json.loads((ROOT / "data/paper-analyses.json").read_text(encoding="utf-8"))["analyses"]
        brief = (ROOT / "INNOVATION_BRIEF.md").read_text(encoding="utf-8")
        self.assertEqual(validate_brief_template_references(brief, analyses), [])

    def test_template_gate_checks_all_innovation_entries(self):
        self.assertTrue(is_template_record({"innovation": ["specific claim", "摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。"]}))
        self.assertFalse(is_template_record({"innovation": ["specific claim"]}))

    def test_direction_notes_survive_csv_export(self):
        papers = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]
        corrections = json.loads((ROOT / "data/direction-corrections.json").read_text(encoding="utf-8"))["records"]
        with (ROOT / "data/papers.csv").open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            rows = {row["id"]: row for row in reader}
            self.assertTrue(set(CSV_COLUMNS).issubset(reader.fieldnames or []))
        noted = [paper for paper in papers if paper.get("direction_note")]
        self.assertEqual(len(noted), 31)
        for paper in noted:
            row = rows[paper["id"]]
            self.assertEqual(row["direction_note"], paper["direction_note"])
            self.assertEqual(row["effective_domain"], corrections[paper["id"]]["effective_domain"])

    def test_csv_row_uses_effective_domain_and_preserves_original_direction(self):
        paper = {"id": "X-001", "direction": "A", "direction_note": "misclassified"}
        corrections = {"X-001": {"effective_domain": "B"}}
        row = dict(zip(CSV_COLUMNS, csv_row(paper, corrections)))
        self.assertEqual(row["direction"], "A")
        self.assertEqual(row["direction_note"], "misclassified")
        self.assertEqual(row["effective_domain"], "B")

    def test_two_29_record_sets_are_distinct(self):
        analyses = json.loads((ROOT / "data/paper-analyses.json").read_text(encoding="utf-8"))["analyses"]
        queue = json.loads((ROOT / ".research/analysis_queue.json").read_text(encoding="utf-8"))
        title_only_ids = {entry["paper_id"] for entry in queue["entries"] if entry["tier"] == "title_only"}
        low_flag_ids = {record["paper_id"] for record in analyses
                        if any(flag.startswith(("textbook_chapter", "no_evaluation"))
                               for flag in record.get("flags", []))}
        self.assertEqual(len(title_only_ids), 29)
        self.assertEqual(len(low_flag_ids), 29)
        self.assertFalse(title_only_ids & low_flag_ids)

    def test_analysis_page_explains_abstract_information_denominators(self):
        tokens = load_tokens()
        self.assertEqual(tokens["ANALYSIS_USABLE_COUNT"], 735)
        self.assertEqual(tokens["ANALYSIS_TEMPLATE_COUNT"], 162)
        self.assertEqual(tokens["ANALYSIS_ALL_STRENGTH_COUNTS"], "高 438 / 中 350 / 低 109")
        self.assertEqual(tokens["ANALYSIS_USABLE_STRENGTH_COUNTS"], "高 438 / 中 221 / 低 76")
        rendered = render_all()["analyses.html"]
        self.assertIn("摘要信息充分度", (ROOT / "js/app.js").read_text(encoding="utf-8"))
        self.assertNotIn("证据强度：高", (ROOT / "js/app.js").read_text(encoding="utf-8"))
        self.assertIn("897 条全量", rendered)
        self.assertIn("735 条非模板", rendered)
        self.assertIn("含模板 162 条", rendered)
        self.assertIn("模板条目保留作分析记录，不作为创新证据", rendered)
        self.assertIn("不是论文质量", rendered)

    def test_innovation_insights_labels_keyword_counts_as_abstract_boundaries(self):
        source = (ROOT / "scripts/build_innovation_insights.py").read_text(encoding="utf-8")
        self.assertIn("摘要局限关键词命中", source)
        self.assertIn("不是研究缺口计数", source)

    def test_brief_does_not_promote_abstract_absence_to_field_wide_absence(self):
        brief = (ROOT / "INNOVATION_BRIEF.md").read_text(encoding="utf-8")
        for phrase in ("库内没有一篇用真实交易图验证", "跨引擎可移植性是真空", "边界模型是明显空白", "没有统一代价模型"):
            with self.subTest(phrase=phrase):
                self.assertNotIn(phrase, brief)
        self.assertIn("全文待核查", brief)
        self.assertIn("不代表论文全文未做", brief)

    def test_brief_qualifies_dc083_as_existing_real_data_evidence(self):
        brief = (ROOT / "INNOVATION_BRIEF.md").read_text(encoding="utf-8")
        self.assertIn("DC-083", brief)
        self.assertIn("使用真实 Ethereum 交易数据开展实验", brief)
        self.assertNotRegex(brief, r"库内没有一篇用真实交易图验证")
        self.assertIn("端到端总成本", brief)

    def test_readme_checksum_command_uses_manifest_directory(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("(cd dist && sha256sum -c SHA256SUMS)", readme)
        self.assertNotIn("在仓库根目录运行 `sha256sum -c dist/SHA256SUMS`", readme)


if __name__ == "__main__":
    unittest.main()
