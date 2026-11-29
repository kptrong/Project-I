"""Kiểm tra Hit@3 theo ID, nhãn chờ xác nhận và đường chạy CLI."""

from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from evaluate_retrieval import (
    evaluate_questions, has_expected_id, load_questions, render_report, summarize_hits,
)

ROOT = Path(__file__).resolve().parents[1]


class HitByIdTests(unittest.TestCase):
    def test_correct_id_first(self):
        self.assertTrue(has_expected_id([{"id": "right"}, {"id": "other"}], ["right"]))

    def test_correct_id_second(self):
        self.assertTrue(has_expected_id([{"id": "other"}, {"id": "right"}], ["right"]))

    def test_empty_results(self):
        self.assertFalse(has_expected_id([], ["right"]))

    def test_wrong_id_with_same_section_does_not_count(self):
        self.assertFalse(has_expected_id(
            [{"id": "law12-018", "section": "12.4"}], ["law12-017"],
        ))

    def test_fourth_result_is_outside_top_three(self):
        results = [{"id": rule_id} for rule_id in ["a", "b", "c", "right"]]
        self.assertFalse(has_expected_id(results, ["right"]))

    def test_any_accepted_id_counts_once(self):
        self.assertTrue(has_expected_id(
            [{"id": "b"}, {"id": "a"}], ["a", "b"],
        ))

    def test_summary_excludes_pending_but_counts_empty_search_as_miss(self):
        summary = summarize_hits([{"hit": True}, {"hit": False}, {"hit": None}])
        self.assertEqual(summary, {
            "total": 3, "evaluated": 2, "skipped": 1, "hits": 1, "hit_at_3": 0.5,
        })

    def test_empty_summary(self):
        self.assertEqual(summarize_hits([]), {
            "total": 0, "evaluated": 0, "skipped": 0, "hits": 0, "hit_at_3": 0.0,
        })


class EvaluationRowsTests(unittest.TestCase):
    def setUp(self):
        self.source = {
            "id": "law12-017", "section": "12.4", "source_url": "https://example.invalid/source",
            "edition": "TEST", "search_text": "Nội dung kiểm tra",
        }
        self.index = {"rules": [self.source]}
        self.result = {
            "id": self.source["id"], "section": self.source["section"],
            "source_url": self.source["source_url"], "edition": self.source["edition"],
            "content": self.source["search_text"], "score": 0.7,
        }
        self.question = {
            "id": "T01", "question": "Câu hỏi kiểm tra", "expected_ids": ["law12-017"],
            "label_status": "confirmed",
        }

    def test_pending_label_is_not_scored_even_when_id_matches(self):
        self.question["label_status"] = "pending"
        with patch("evaluate_retrieval.search_rules", return_value=[self.result]):
            row = evaluate_questions([self.question], self.index)[0]
        self.assertIsNone(row["hit"])
        self.assertFalse(row["eligible"])

    def test_confirmed_empty_results_is_scored_false(self):
        with patch("evaluate_retrieval.search_rules", return_value=[]):
            row = evaluate_questions([self.question], self.index)[0]
        self.assertIs(row["hit"], False)
        self.assertTrue(row["eligible"])

    def test_unapproved_expected_rule_counts_as_miss(self):
        self.question["expected_ids"] = ["not-in-approved-index"]
        with patch("evaluate_retrieval.search_rules", return_value=[]):
            row = evaluate_questions([self.question], self.index)[0]
        self.assertIs(row["hit"], False)
        self.assertTrue(row["eligible"])
        self.assertEqual(row["unavailable_expected_ids"], ["not-in-approved-index"])

    def test_result_source_mismatch_is_rejected(self):
        self.result["section"] = "wrong"
        with patch("evaluate_retrieval.search_rules", return_value=[self.result]):
            with self.assertRaisesRegex(ValueError, "section"):
                evaluate_questions([self.question], self.index)


class QuestionFileAndCliTests(unittest.TestCase):
    def test_legacy_section_label_requires_new_id_confirmation(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "legacy.md"
            path.write_text("| Q01 | nhóm | Câu hỏi? | 12.4 |\n", encoding="utf-8")
            question = load_questions(path)[0]
        self.assertEqual(question["expected_ids"], [])
        self.assertEqual(question["label_status"], "pending")

    def test_json_rejects_invalid_ids_status_or_duplicate_question(self):
        valid = {
            "id": "Q01", "question": "Câu hỏi", "expected_ids": ["law11-001"],
            "label_status": "confirmed",
        }
        cases = [
            [dict(valid, expected_ids="law11-001")],
            [dict(valid, expected_ids=["law11-001", "law11-001"])],
            [dict(valid, label_status="approved")],
            [dict(valid, expected_ids=[])],
            [valid, valid],
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "questions.json"
            for data in cases:
                with self.subTest(data=data):
                    path.write_text(json.dumps(data), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        load_questions(path)

    def test_cli_empty_questions_saves_report_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            questions = Path(directory) / "empty.json"
            report = Path(directory) / "report.md"
            questions.write_text("[]", encoding="utf-8")
            command = [
                sys.executable, str(ROOT / "evaluate_retrieval.py"),
                "--questions", str(questions), "--output", str(report),
            ]
            result = subprocess.run(command, cwd=ROOT, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode(errors="replace"))
            saved = report.read_bytes()
            self.assertIn("chưa công bố tỷ lệ", saved.decode("utf-8"))
            repeated = subprocess.run(command, cwd=ROOT, capture_output=True)
            self.assertEqual(repeated.returncode, 1)
            self.assertEqual(report.read_bytes(), saved)

    def test_cli_rejects_unknown_rule_id(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "questions.json"
            path.write_text(json.dumps([{
                "id": "Q01", "question": "Câu hỏi",
                "expected_ids": ["missing-rule"], "label_status": "confirmed",
            }]), encoding="utf-8")
            result = subprocess.run([
                sys.executable, str(ROOT / "evaluate_retrieval.py"),
                "--questions", str(path), "--output", str(Path(directory) / "report.md"),
            ], cwd=ROOT, capture_output=True)
            self.assertEqual(result.returncode, 1)
            self.assertFalse((Path(directory) / "report.md").exists())

    def test_report_keeps_pending_rows_in_a_single_table(self):
        questions_path = ROOT / "data/evaluation/retrieval_questions.json"
        rules_path = ROOT / "data/processed/rules.json"
        questions = [
            {**question, "label_status": "pending"}
            for question in load_questions(questions_path)[:2]
        ]
        rows = evaluate_questions(questions, None)
        report = render_report(
            rows, summarize_hits(rows), datetime.now(timezone.utc), questions_path, rules_path,
        )
        table_lines = [line for line in report.splitlines() if line.startswith("| Q")]
        self.assertEqual(len(table_lines), 2)
        self.assertIn("\n".join(table_lines), report)
        self.assertIn("đủ điều kiện chấm 0 câu", report)
        self.assertNotIn("= 0.00%", report)


if __name__ == "__main__":
    unittest.main()

