"""Integrity checks for the per-paper deep analysis.

The point of these tests is not formatting: they make a fabricated summary fail.
Every record must quote its stored abstract verbatim, and the rendered document
must match the records.
"""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_analysis_doc import render
from paper_analysis import evidence_for, normalize_abstract, normalize_quote, validate


def load():
    doc = json.loads((ROOT / "data/paper-analyses.json").read_text(encoding="utf-8"))
    papers = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]
    index = json.loads((ROOT / ".research/abstract_index.json").read_text(encoding="utf-8"))
    return doc, papers, index


class AnalysisIntegrityTests(unittest.TestCase):
    def test_records_validate_against_corpus_and_abstracts(self):
        doc, papers, index = load()
        self.assertEqual(validate(doc, papers, index), [])
        self.assertGreaterEqual(len(doc["analyses"]), 40)

    def test_every_record_has_verbatim_evidence(self):
        doc, papers, index = load()
        by_id = {p["id"]: p for p in papers}
        for record in doc["analyses"]:
            with self.subTest(paper=record["paper_id"]):
                abstract = evidence_for(by_id[record["paper_id"]], index)["abstract"]
                # Same normalization as the validator: strip JATS tags, fold
                # Unicode dashes/spaces, collapse whitespace.
                self.assertIn(normalize_quote(record["quote"]), normalize_abstract(abstract))

    def test_no_doi_paper_id_evidence_is_supported(self):
        doc, papers, index = load()
        paper = next(p for p in papers if p["id"] == "ML-040")
        self.assertIsNone(paper["doi"])
        evidence = evidence_for(paper, index)
        self.assertIsNotNone(evidence)
        self.assertIn("175 billion parameters", evidence["abstract"])

    def test_missing_evidence_is_rejected(self):
        doc, papers, index = load()
        broken = copy.deepcopy(doc)
        broken["analyses"][0]["paper_id"] = "ML-040"
        broken["analyses"][0]["doi"] = None
        problems = validate(broken, papers, {})
        self.assertTrue(any("ML-040: no stored abstract evidence" in p for p in problems), problems)

    def test_invented_quote_is_rejected(self):
        doc, papers, index = load()
        broken = copy.deepcopy(doc)
        broken["analyses"][0]["quote"] = "this sentence does not appear in any stored abstract"
        problems = validate(broken, papers, index)
        self.assertTrue(any("not found in stored abstract" in p for p in problems), problems)

    def test_duplicate_and_unknown_ids_are_rejected(self):
        doc, papers, index = load()
        broken = copy.deepcopy(doc)
        broken["analyses"].append(copy.deepcopy(broken["analyses"][0]))
        broken["analyses"].append({**copy.deepcopy(broken["analyses"][0]), "paper_id": "XX-999"})
        problems = validate(broken, papers, index)
        self.assertTrue(any("duplicate analysis record" in p for p in problems), problems)
        self.assertTrue(any("XX-999" in p for p in problems), problems)

    def test_analysis_doc_matches_records(self):
        self.assertTrue((ROOT / "PAPER_ANALYSES.md").is_file())
        self.assertEqual((ROOT / "PAPER_ANALYSES.md").read_text(encoding="utf-8"), render())

    def test_mismatches_are_annotated_without_recount(self):
        doc, papers, _ = load()
        by_id = {p["id"]: p for p in papers}
        mismatch = {r["paper_id"] for r in doc["analyses"]
                    for f in r.get("flags", []) if str(f).startswith("direction_mismatch")}
        self.assertTrue(mismatch)
        for pid in mismatch:
            with self.subTest(paper=pid):
                note = by_id[pid].get("direction_note")
                self.assertTrue(note, f"{pid} missing direction_note")
                self.assertIn(by_id[pid]["direction"], note)
        noted = {p["id"] for p in papers if p.get("direction_note")}
        self.assertEqual(noted, mismatch)

    def test_low_evidence_records_are_not_called_strong(self):
        doc, _, _ = load()
        for record in doc["analyses"]:
            if any(flag.startswith(("textbook_chapter", "no_evaluation")) for flag in record.get("flags", [])):
                with self.subTest(paper=record["paper_id"]):
                    self.assertEqual(record["evidence_strength"], "low")


if __name__ == "__main__":
    unittest.main()