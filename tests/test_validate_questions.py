"""Kiểm tra hợp đồng dữ liệu câu hỏi, không đánh giá nội dung luật."""

from copy import deepcopy
from pathlib import Path
import unittest

from src.data_loader import load_rules, filter_approved_rules
from src.validate_questions import validate_questions

ROOT = Path(__file__).resolve().parents[1]


def make_question(question_id="EV_TEST", **changes):
    question = {
        "id": question_id,
        "question": "Câu minh họa để kiểm tra cấu trúc, không dùng làm dữ liệu đánh giá.",
        "category": "knowledge",
        "expected_behavior": "answer",
        "expected_ids": ["law11-003"],
        "expected_points": ["Ý minh họa để kiểm tra, không phải đáp án luật."],
        "group_id": "test_only",
        "review_status": "draft",
    }
    question.update(changes)
    return question


class ValidateQuestionsTests(unittest.TestCase):
    def test_current_draft_is_valid_and_is_not_modified_or_approved(self):
        questions = load_rules(ROOT / "data/evaluation/questions_draft.json")
        before = deepcopy(questions)
        approved = filter_approved_rules(load_rules(ROOT / "data/processed/rules.json"))
        self.assertEqual(validate_questions(questions, {r["id"] for r in approved}), [])
        self.assertEqual(questions, before)

    def test_duplicate_ids_keep_first_position_for_later_duplicates(self):
        questions = [make_question("REPEAT"), make_question("OTHER"),
                     make_question("REPEAT"), make_question("REPEAT")]
        errors = validate_questions(questions, {"law11-003"})
        self.assertEqual(len(errors), 2)
        self.assertIn("Câu 3", errors[0])
        self.assertIn("Câu 4", errors[1])
        for error in errors:
            self.assertIn("REPEAT", error)
            self.assertIn("câu 1", error)

    def test_every_unknown_rule_id_is_reported_with_question_id(self):
        question = make_question(expected_ids=["law11-003", "missing-a", "missing-b"])
        errors = validate_questions([question], {"law11-003"})
        self.assertEqual(len(errors), 2)
        for rule_id in ("missing-a", "missing-b"):
            self.assertTrue(any(rule_id in e and "EV_TEST" in e for e in errors))

    def test_answer_requires_each_list_and_reports_both_if_missing(self):
        for ids, points, count in [([], ["Ý"], 1), (["law11-003"], [], 1), ([], [], 2)]:
            with self.subTest(ids=ids, points=points):
                question = make_question(expected_ids=ids, expected_points=points)
                errors = validate_questions([question], {"law11-003"})
                self.assertEqual(len(errors), count)
                if not ids:
                    self.assertTrue(any("expected_ids" in e for e in errors))
                if not points:
                    self.assertTrue(any("expected_points" in e for e in errors))

    def test_clarify_and_out_of_scope_allow_empty_rule_ids(self):
        questions = [
            make_question("CLARIFY", category="insufficient_information",
                          expected_behavior="clarify", expected_ids=[],
                          expected_points=["Hỏi dữ kiện còn thiếu trước khi kết luận."]),
            make_question("OUTSIDE", category="out_of_scope",
                          expected_behavior="out_of_scope", expected_ids=[],
                          expected_points=["Nêu giới hạn phạm vi hỗ trợ."]),
        ]
        self.assertEqual(validate_questions(questions, set()), [])

    def test_clarify_and_out_of_scope_still_need_response_points(self):
        for category, behavior in [("insufficient_information", "clarify"),
                                   ("out_of_scope", "out_of_scope")]:
            with self.subTest(behavior=behavior):
                question = make_question(category=category, expected_behavior=behavior,
                                         expected_ids=[], expected_points=[])
                errors = validate_questions([question], set())
                self.assertTrue(any("expected_points" in e for e in errors))

    def test_draft_law_is_excluded_from_accepted_references(self):
        laws = [{"id": "law11-003", "review_status": "draft"}]
        known_ids = {r["id"] for r in filter_approved_rules(laws)}
        errors = validate_questions([make_question()], known_ids)
        self.assertTrue(any("law11-003" in e and "đã duyệt" in e for e in errors))

    def test_reports_independent_errors_together(self):
        questions = [make_question("SAME"),
                     make_question("SAME", expected_ids=["missing"]),
                     make_question("EMPTY", expected_ids=[], expected_points=[])]
        errors = validate_questions(questions, {"law11-003"})
        self.assertEqual(len(errors), 4)
        for text in ("trùng", "missing", "expected_ids", "expected_points"):
            self.assertTrue(any(text in e for e in errors))

    def test_malformed_fields_are_reported_before_reference_checks(self):
        questions = [make_question(expected_ids=None, expected_behavior=[])]
        errors = validate_questions(questions, set())
        self.assertTrue(any("expected_ids" in e for e in errors))
        self.assertTrue(any("expected_behavior" in e for e in errors))

    def test_empty_question_set_has_no_records_to_validate(self):
        self.assertEqual(validate_questions([], set()), [])


if __name__ == "__main__":
    unittest.main()
