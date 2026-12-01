"""Kiểm tra giữ nhóm, ngăn rò tình huống và bảo toàn bộ câu hỏi khi chia."""

from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import split_questions_exercise as split


class GroupOperationsTests(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(split.group_questions([]), {})
        self.assertEqual(split.assign_groups({}, set(), set()), ([], []))
        self.assertEqual(split.check_disjoint([], []), [])

    def test_grouping_preserves_records_and_input(self):
        questions = [
            {"id": "B", "group_id": "shared", "question": "Cách diễn đạt hai"},
            {"id": "C", "group_id": "other", "question": "Tình huống khác"},
            {"id": "A", "group_id": "shared", "question": "Cách diễn đạt một"},
        ]
        before = deepcopy(questions)
        groups = split.group_questions(questions)
        self.assertEqual(groups["shared"], [questions[0], questions[2]])
        self.assertEqual(groups["other"], [questions[1]])
        self.assertEqual(questions, before)

    def test_forced_and_extra_groups_stay_whole_and_order_is_repeatable(self):
        questions = [
            {"id": "B", "group_id": "used"},
            {"id": "C", "group_id": "unseen"},
            {"id": "A", "group_id": "used"},
            {"id": "D", "group_id": "extra"},
        ]
        groups = split.group_questions(questions)
        original_groups = deepcopy(groups)
        development, test_final = split.assign_groups(groups, {"used"}, {"extra"})
        self.assertEqual([q["id"] for q in development], ["D", "A", "B"])
        self.assertEqual([q["id"] for q in test_final], ["C"])
        reversed_groups = split.group_questions(list(reversed(questions)))
        self.assertEqual(
            split.assign_groups(reversed_groups, {"used"}, {"extra"}),
            (development, test_final),
        )
        self.assertEqual(groups, original_groups)

    def test_reports_same_id_even_with_different_groups(self):
        errors = split.check_disjoint(
            [{"id": "A", "group_id": "first"}],
            [{"id": "A", "group_id": "second"}],
        )
        self.assertEqual(errors, ["ID A xuất hiện ở cả hai tập."])

    def test_reports_same_group_even_with_different_ids(self):
        errors = split.check_disjoint(
            [{"id": "A", "group_id": "shared"}],
            [{"id": "B", "group_id": "shared"}],
        )
        self.assertEqual(errors, ["group_id shared xuất hiện ở cả hai tập."])

    def test_reports_both_id_and_group_overlap(self):
        record = {"id": "A", "group_id": "shared"}
        errors = split.check_disjoint([record], [record])
        self.assertEqual(len(errors), 2)
        self.assertIn("ID A", errors[0])
        self.assertIn("group_id shared", errors[1])


class CurrentDatasetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.questions, cls.rules, cls.plan, cls.forced = split.load_inputs()
        cls.extra = set(cls.plan["proposed_extra_development_group_ids"])

    def setUp(self):
        self.development, self.test_final = split.assign_groups(
            split.group_questions(self.questions), self.forced, self.extra
        )

    def audit(self, development, test_final):
        split.audit_split(
            self.questions, development, test_final,
            self.rules, self.plan, self.forced,
        )

    def test_current_dataset_integrity_and_reproducibility(self):
        before = deepcopy(self.questions)
        self.audit(self.development, self.test_final)
        split.require_user_confirmation(self.questions, self.plan)
        self.assertEqual(len(self.development), 40)
        self.assertEqual(len(self.test_final), 40)
        self.assertEqual(
            Counter(q["id"] for q in self.development + self.test_final),
            Counter(q["id"] for q in self.questions),
        )
        self.assertEqual(split.check_disjoint(self.development, self.test_final), [])
        self.assertTrue(self.forced <= {q["group_id"] for q in self.development})
        self.assertEqual(self.questions, before)
        repeat = split.assign_groups(
            split.group_questions(list(reversed(self.questions))),
            self.forced, self.extra,
        )
        self.assertEqual(repeat, (self.development, self.test_final))

    def test_missing_question_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "bỏ sót"):
            self.audit(self.development[1:], self.test_final)

    def test_duplicate_within_one_set_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "trùng|nhiều lần"):
            self.audit(self.development + [self.development[0]], self.test_final)

    def test_previously_used_group_in_test_is_rejected(self):
        group_id = sorted(self.forced)[0]
        moved = [q for q in self.development if q["group_id"] == group_id]
        remaining = [q for q in self.development if q["group_id"] != group_id]
        with self.assertRaisesRegex(ValueError, "nhóm bắt buộc phát triển"):
            self.audit(remaining, self.test_final + moved)

    def test_modified_question_is_rejected(self):
        changed = deepcopy(self.development)
        changed[0]["question"] += " (đã sửa)"
        with self.assertRaisesRegex(ValueError, "khác nội dung/trạng thái"):
            self.audit(changed, self.test_final)

    def test_draft_question_is_rejected_before_splitting(self):
        changed = deepcopy(self.questions)
        changed[0]["review_status"] = "draft"
        with patch.object(split, "load_rules", side_effect=[changed, self.rules]):
            with self.assertRaisesRegex(ValueError, "Chỉ chia các câu đã approved"):
                split.load_inputs()

    def test_unknown_law_id_is_rejected_before_splitting(self):
        changed = deepcopy(self.questions)
        answer = next(q for q in changed if q["expected_behavior"] == "answer")
        answer["expected_ids"] = ["law99-999"]
        with patch.object(split, "load_rules", side_effect=[changed, self.rules]):
            with self.assertRaisesRegex(ValueError, "law99-999"):
                split.load_inputs()


class SavedBundleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.questions, cls.rules, cls.plan, cls.forced = split.load_inputs()

    def setUp(self):
        self.development, self.test_final = split.assign_groups(
            split.group_questions(self.questions), self.forced,
            set(self.plan["proposed_extra_development_group_ids"]),
        )

    def test_saved_bundle_round_trip(self):
        with TemporaryDirectory() as temp:
            output = Path(temp) / "split"
            split.write_bundle(output, self.questions, self.development,
                               self.test_final, self.rules, self.plan)
            summary = split.verify_bundle(output, self.questions, self.rules,
                                          self.plan, self.forced)
            self.assertEqual(summary["development"]["total"], 40)
            self.assertEqual(summary["test_final"]["total"], 40)
            self.assertEqual((output / "source_questions.json").read_bytes(),
                             split.QUESTIONS_PATH.read_bytes())

    def test_existing_bundle_cannot_be_overwritten(self):
        with TemporaryDirectory() as temp:
            output = Path(temp) / "split"
            split.write_bundle(output, self.questions, self.development,
                               self.test_final, self.rules, self.plan)
            before = {p.name: p.read_bytes() for p in output.iterdir()}
            with self.assertRaises(FileExistsError):
                split.write_bundle(output, self.questions, self.development,
                                   self.test_final, self.rules, self.plan)
            self.assertEqual(before, {p.name: p.read_bytes() for p in output.iterdir()})

    def test_changed_saved_data_is_rejected(self):
        with TemporaryDirectory() as temp:
            output = Path(temp) / "split"
            split.write_bundle(output, self.questions, self.development,
                               self.test_final, self.rules, self.plan)
            with (output / "development.json").open("a", encoding="utf-8") as file:
                file.write(" ")
            with self.assertRaisesRegex(ValueError, "Mã băm.*development.json"):
                split.verify_bundle(output, self.questions, self.rules,
                                    self.plan, self.forced)

    def test_wrong_manifest_summary_is_rejected(self):
        with TemporaryDirectory() as temp:
            output = Path(temp) / "split"
            split.write_bundle(output, self.questions, self.development,
                               self.test_final, self.rules, self.plan)
            path = output / "split_manifest.json"
            manifest = json.loads(path.read_text(encoding="utf-8"))
            manifest["summary"]["development"]["total"] = 999
            path.write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Thống kê manifest"):
                split.verify_bundle(output, self.questions, self.rules,
                                    self.plan, self.forced)


if __name__ == "__main__":
    unittest.main()
