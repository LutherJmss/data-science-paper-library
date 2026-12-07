import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from candidate_validation import validate_candidate
from coverage_metrics import analyze_coverage, ceil_div, release_gates
from discovery_provenance import validate_provenance
from research_runtime import counters, reserve_call
from evaluate_discovery import ranking_metrics
import crossref as crossref_driver


class CoverageMetricsTests(unittest.TestCase):
    def setUp(self):
        self.target = {
            "directions": ["A", "B"],
            "recent_years": [2021, 2026],
            "min_recent_ratio": {"numerator": 1, "denominator": 2},
            "min_recent_absolute": 2,
        }

    def test_exact_threshold_and_gap_are_distinct_from_new_additions(self):
        papers = [{"id": f"a{i}", "direction": "A", "year": 2022} for i in range(12)]
        papers += [{"id": f"b{i}", "direction": "B", "year": 2020} for i in range(15)]
        papers += [{"id": "b-r1", "direction": "B", "year": 2021}]
        result = analyze_coverage(papers, self.target)
        b = result["directions"]["B"]
        # Current snapshot: need ceil(16/2)=8, so snapshot gap is 7.
        self.assertEqual(b["snapshot_gap"], 7)
        # Add x recent papers and denominator also grows: 1+x >= (16+x)/2 -> x>=14.
        self.assertEqual(b["recent_additions_needed_if_added_to_this_direction"], 14)

    def test_count_and_coverage_are_separate_release_gates(self):
        papers = ([{"id": f"a{i}", "direction": "A", "year": 2022} for i in range(20)] +
                  [{"id": f"b{i}", "direction": "B", "year": 2022} for i in range(20)])
        analysis = analyze_coverage(papers, self.target)
        target = {**self.target, "target_main_total": 1000}
        gates = release_gates(len(papers), target, analysis)
        self.assertTrue(gates["coverage_met"])
        self.assertFalse(gates["count_met"])
        self.assertFalse(gates["complete"])
        gates = release_gates(1000, target, analysis)
        self.assertTrue(gates["complete"])

    def test_unknown_direction_is_not_silently_ignored(self):
        papers = [
            {"id": "lo", "direction": "A", "year": 2021},
            {"id": "hi", "direction": "A", "year": 2026},
            {"id": "before", "direction": "A", "year": 2020},
            {"id": "after", "direction": "A", "year": 2027},
            {"id": "missing", "direction": "A", "year": None},
        ]
        result = analyze_coverage(papers, self.target)
        self.assertEqual(result["directions"]["A"]["recent"], 2)
        with self.assertRaisesRegex(ValueError, "unknown/missing directions"):
            analyze_coverage(papers + [{"id": "bad", "direction": "Typo", "year": 2024}], self.target)

    def test_integer_ceil_and_zero_boundary(self):
        self.assertEqual(ceil_div(0, 2), 0)
        self.assertEqual(ceil_div(1, 2), 1)
        self.assertEqual(ceil_div(31, 2), 16)
        self.assertEqual(ceil_div(-3, 2), -1)


class DiscoveryProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / ".research" / "raw").mkdir(parents=True)
        doi = "10.1234/topical"
        raw_rel = ".research/raw/q.json"
        raw = {"message": {"items": [{"DOI": "10.1234/other"}, {"DOI": doi}]}}
        (self.root / raw_rel).write_text(json.dumps(raw), encoding="utf-8")
        url = "https://api.crossref.org/works?query=topic&rows=10"
        call = {"kind": "discovery", "tool": "crossref_search", "intent": "q-old",
                "url": url, "status": "ok", "raw_file": raw_rel,
                "attributions": [{"query_id": "q1", "direction": "数据挖掘", "raw_file": raw_rel}]}
        (self.root / ".research" / "call_history.json").write_text(json.dumps({"calls": [call]}), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_declared_query_rank_must_match_source_response(self):
        item = {"doi": "10.1234/topical", "source_query_ids": ["q1"], "discovery_rank": 2}
        self.assertEqual(validate_provenance(item, self.root), [])
        item["discovery_rank"] = 1
        issues = validate_provenance(item, self.root)
        self.assertTrue(any("not found at declared rank" in x for x in issues))


class RequestIdentityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / ".research").mkdir()
        (self.root / ".research" / "state.json").write_text(json.dumps({
            "budget_caps": {"exa_search": 4, "discovery_total": 10, "verify_external": 20}
        }), encoding="utf-8")
        (self.root / ".research" / "call_history.json").write_text(json.dumps({"calls": []}), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_request_identity_includes_query_parameters(self):
        url40 = "https://api.crossref.org/works?query=stream+processing&rows=40"
        url100 = "https://api.crossref.org/works?query=stream+processing&rows=100"
        d1, id1, _ = reserve_call("discovery", "crossref_search", "q1", url40, url=url40,
                                  query="stream processing", metadata={"query_id": "q1"}, root=self.root)
        d2, id2, _ = reserve_call("discovery", "crossref_search", "q2", url100, url=url100,
                                  query="stream processing", metadata={"query_id": "q2"}, root=self.root)
        self.assertEqual(d1, "new")
        self.assertEqual(d2, "new")
        self.assertNotEqual(id1, id2)
        self.assertEqual(counters(root=self.root)["discovery_total"], 2)  # sent requests reserve budget immediately

    def test_exact_reuse_adds_query_attribution_without_budget_cost(self):
        url = "https://api.crossref.org/works?query=watermark&rows=40"
        decision, call_id, _ = reserve_call("discovery", "crossref_search", "q1", url, url=url,
                                            query="watermark", metadata={"query_id": "q1"}, root=self.root)
        calls = json.loads((self.root / ".research" / "call_history.json").read_text(encoding="utf-8"))["calls"]
        calls[0]["status"] = "ok"
        calls[0]["raw_file"] = ".research/raw/result.json"
        (self.root / ".research" / "raw").mkdir()
        (self.root / ".research" / "raw" / "result.json").write_text("{}", encoding="utf-8")
        (self.root / ".research" / "call_history.json").write_text(json.dumps({"calls": calls}), encoding="utf-8")
        again, same_id, _ = reserve_call("discovery", "crossref_search", "q2", url, url=url,
                                         query="watermark", metadata={"query_id": "q2"}, root=self.root)
        self.assertEqual(decision, "new")
        self.assertEqual(again, "reused")
        self.assertEqual(call_id, same_id)
        stored = json.loads((self.root / ".research" / "call_history.json").read_text(encoding="utf-8"))["calls"][0]
        self.assertEqual({x["query_id"] for x in stored["attributions"]}, {"q1", "q2"})
        self.assertEqual(counters(root=self.root)["discovery_total"], 1)

    def test_sent_requests_reserve_budget_and_cap_is_central(self):
        state_path = self.root / ".research" / "state.json"
        state_path.write_text(json.dumps({"budget_caps": {"exa_search": 4, "discovery_total": 1,
                                                            "verify_external": 20}}), encoding="utf-8")
        url1 = "https://api.crossref.org/works?query=one&rows=40"
        url2 = "https://api.crossref.org/works?query=two&rows=40"
        decision1, _, _ = reserve_call("discovery", "crossref_search", "q1", url1, url=url1, root=self.root)
        decision2, _, _ = reserve_call("discovery", "crossref_search", "q2", url2, url=url2, root=self.root)
        self.assertEqual(decision1, "new")
        self.assertEqual(decision2, "refused_budget")
        self.assertEqual(counters(root=self.root)["discovery_total"], 1)

    def test_stale_sent_is_marked_unknown_and_not_reissued(self):
        url = "https://api.crossref.org/works?query=stale&rows=40"
        reserve_call("discovery", "crossref_search", "q1", url, url=url, query="stale", root=self.root)
        decision, _, _ = reserve_call("discovery", "crossref_search", "q2", url, url=url, query="stale", root=self.root)
        self.assertEqual(decision, "refused_unclosed")
        calls = json.loads((self.root / ".research" / "call_history.json").read_text(encoding="utf-8"))["calls"]
        self.assertEqual(calls[0]["status"], "unknown")
        self.assertEqual(counters(root=self.root)["discovery_total"], 1)


class EligibilityAndRankingTests(unittest.TestCase):
    def test_reviewed_selector_ignores_citation_count(self):
        item = {"doi": "10.1234/relevant", "title": "Relevant stream processor", "year": 2024,
                "direction": "流处理与实时分析", "recent": True,
                "source_query_ids": ["q-test"], "discovery_rank": 1,
                "decision": "include", "relevance": 2,
                "reviewer_note": "Directly about stream-processing systems; metadata checked.",
                "cites": 0}
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "input.json"
            dst = Path(tmp) / "output.json"
            src.write_text(json.dumps({"items": [item]}), encoding="utf-8")
            result = subprocess.run([sys.executable, str(ROOT / "scripts" / "make_reviewed_batch.py"),
                                     str(src), str(dst)], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            emitted = json.loads(dst.read_text(encoding="utf-8"))["items"]
            self.assertEqual(len(emitted), 1)
            self.assertNotIn("cites", emitted[0])

    def test_reviewed_selector_rejects_partial_relevance(self):
        item = {"doi": "10.1234/partial", "title": "Adjacent", "year": 2024,
                "direction": "流处理与实时分析", "recent": True,
                "source_query_ids": ["q-test"], "discovery_rank": 2,
                "decision": "include", "relevance": 1, "reviewer_note": "Adjacent topic."}
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "input.json"
            dst = Path(tmp) / "output.json"
            src.write_text(json.dumps({"items": [item]}), encoding="utf-8")
            result = subprocess.run([sys.executable, str(ROOT / "scripts" / "make_reviewed_batch.py"),
                                     str(src), str(dst)], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 1)
            self.assertIn("direct relevance=2", result.stdout)

    def test_crossref_query_order_is_relevance_first_by_default(self):
        captured = {}
        old_do_call = crossref_driver.do_call
        crossref_driver.do_call = lambda *args, **kwargs: captured.update({"url": args[3], "raw": args[4]})
        try:
            crossref_driver.cmd_discovery("unit", "stream processing watermark", recent=True, rows=25,
                                          direction="流处理与实时分析", query_id="q-test")
        finally:
            crossref_driver.do_call = old_do_call
        from urllib.parse import parse_qs, urlsplit
        params = parse_qs(urlsplit(captured["url"]).query)
        self.assertNotIn("sort", params)
        self.assertEqual(params["rows"], ["25"])
        self.assertEqual(params["filter"], ["from-pub-date:2021-01-01"])

    def test_citation_sort_requires_explicit_opt_in(self):
        captured = {}
        old_do_call = crossref_driver.do_call
        crossref_driver.do_call = lambda *args, **kwargs: captured.update({"url": args[3]})
        try:
            crossref_driver.cmd_discovery("unit", "query optimizer", citesort=True)
        finally:
            crossref_driver.do_call = old_do_call
        from urllib.parse import parse_qs, urlsplit
        params = parse_qs(urlsplit(captured["url"]).query)
        self.assertEqual(params["sort"], ["is-referenced-by-count"])

    def test_unknown_type_missing_author_and_direction_fail_closed(self):
        msg = {"DOI": "10.1234/test", "title": ["Valid title"], "author": [], "type": "unknown-item",
               "issued": {"date-parts": [[2024]]}}
        result = validate_candidate("10.1234/test", {"title": "Valid title", "year": 2024,
                                "direction": "Typo"}, msg, [], allowed_directions={"数据挖掘"},
                                year_range=(2021, 2026), require_expected_title=True)
        self.assertIn("Crossref authors missing", result["issues"])
        self.assertTrue(any(x.startswith("unrecognized Crossref type") for x in result["issues"]))
        self.assertTrue(any(x.startswith("unknown direction") for x in result["issues"]))

    def test_dataset_type_is_rejected(self):
        msg = {"DOI": "10.1234/test", "title": ["Valid title"], "author": [{"family": "A", "given": "B"}],
               "type": "dataset", "issued": {"date-parts": [[2024]]}}
        result = validate_candidate("10.1234/test", {"title": "Valid title", "year": 2024,
                                "direction": "数据挖掘"}, msg, [], allowed_directions={"数据挖掘"},
                                year_range=(2021, 2026), require_expected_title=True)
        self.assertIn("Crossref type is dataset, not a paper", result["issues"])

    def test_precision_ndcg_judgment_metrics(self):
        result = ranking_metrics([2, 0, 1, 2], 4)
        self.assertEqual(result["judged_at_k"], 4)
        self.assertEqual(result["precision_at_k"], 0.75)
        self.assertGreater(result["ndcg_at_k"], 0)


if __name__ == "__main__":
    unittest.main()
