"""Kiểm tra bộ câu hỏi buổi 3.3; chạy bằng python -m src.validate_questions."""

import argparse
from collections import Counter
from pathlib import Path

from src.data_loader import load_rules, filter_approved_rules
from src.validate_data import validate_data

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FIELDS = (
    "id", "question", "category", "expected_behavior", "expected_ids",
    "expected_points", "group_id", "review_status",
)
CATEGORIES = {
    "knowledge", "application", "exception",
    "insufficient_information", "out_of_scope",
}
BEHAVIORS = {"answer", "clarify", "out_of_scope"}
STATUSES = {"draft", "approved"}


def check_structure(questions: list[dict]) -> list[str]:
    """Kiểm tra dạng trường trước khi chuyển dữ liệu cho các hàm bài tập."""
    errors = []
    for position, question in enumerate(questions, start=1):
        label = f"Câu {position} (id={question.get('id', '<thiếu>')!r})"
        for field in REQUIRED_FIELDS:
            if field not in question:
                errors.append(f"{label}: thiếu trường {field}.")
                continue
            value = question[field]
            if field in {"expected_ids", "expected_points"}:
                if not isinstance(value, list) or any(
                    not isinstance(item, str) or not item.strip() for item in value
                ):
                    errors.append(f"{label}: {field} phải là list các chuỗi không rỗng.")
            elif not isinstance(value, str) or not value.strip():
                errors.append(f"{label}: {field} phải là chuỗi không rỗng.")
        for field, allowed in (
            ("category", CATEGORIES), ("expected_behavior", BEHAVIORS),
            ("review_status", STATUSES),
        ):
            value = question.get(field)
            if isinstance(value, str) and value not in allowed:
                errors.append(f"{label}: {field} không hợp lệ: {value!r}.")
        category = question.get("category")
        behavior = question.get("expected_behavior")
        expected = {
            "knowledge": "answer", "application": "answer", "exception": "answer",
            "insufficient_information": "clarify", "out_of_scope": "out_of_scope",
        }.get(category) if isinstance(category, str) else None
        if expected and behavior != expected:
            errors.append(f"{label}: nhóm {category} cần expected_behavior={expected!r}.")
        if isinstance(behavior, str) and behavior in {"clarify", "out_of_scope"} and question.get("expected_points") == []:
            errors.append(f"{label}: cần ghi dữ kiện hỏi thêm hoặc cách phản hồi trong expected_points.")
    return errors


def check_duplicate_ids(questions: list[dict]) -> list[str]:
    # Bước 1 — Phát hiện mã câu hỏi trùng.
    # Đầu vào: questions đã qua check_structure; mỗi dict có id không rỗng.
    # Đầu ra: list thông báo lỗi, mỗi lỗi ghi ID và hai vị trí (bắt đầu từ 1).
    # Gợi ý: for + enumerate; dict seen_ids lưu ID -> vị trí xuất hiện đầu.
    # Đừng ghi đè vị trí đầu khi gặp mã đã có. Không trùng thì trả [].
    errors = []
    seen_ids = {}
    for position, question in enumerate(questions, start=1):
        question_id = question["id"]
        if question_id in seen_ids:
            errors.append(
                f"Câu {position} (id={question_id!r}): mã câu hỏi trùng; "
                f"đã xuất hiện ở câu {seen_ids[question_id]}."
            )
        else:
            seen_ids[question_id] = position
    return errors


def check_expected_ids(questions: list[dict], known_ids: set[str]) -> list[str]:
    # Bước 2 — Đối chiếu mã căn cứ với dữ liệu luật đã duyệt.
    # Đầu vào: questions đã qua check_structure; known_ids chứa ID của các
    # mục approved trong rules.json, không phải ID của câu hỏi.
    # Đầu ra: list lỗi ghi mã câu hỏi và từng mã luật không thuộc known_ids.
    # Gợi ý: hai vòng for, duyệt question rồi question["expected_ids"], dùng not in.
    # Danh sách rỗng không tự gây lỗi ở đây; bước 3 xét riêng hành vi answer.
    errors = []
    for question in questions:
        for rule_id in question["expected_ids"]:
            if rule_id not in known_ids:
                errors.append(
                    f"Câu {question['id']!r}: expected_ids chứa mã luật "
                    f"{rule_id!r} không có trong tập luật đã duyệt."
                )
    return errors


def check_answer_requirements(questions: list[dict]) -> list[str]:
    # Bước 3 — Câu cần trả lời phải có căn cứ và ý đáp án.
    # Đầu vào: questions đã qua check_structure; hai trường expected_* là list.
    # Đầu ra: list lỗi ghi mã câu có expected_behavior == "answer" nhưng
    # expected_ids rỗng và/hoặc expected_points rỗng. Báo được cả hai lỗi.
    # Gợi ý: for; if hành vi là answer thì dùng hai if độc lập kiểm tra list rỗng.
    # clarify/out_of_scope không bắt buộc có ID luật ở hàm này.
    errors = []
    for question in questions:
        if question["expected_behavior"] == "answer":
            if not question["expected_ids"]:
                errors.append(
                    f"Câu {question['id']!r}: hành vi answer cần "
                    "expected_ids có ít nhất một mã luật làm căn cứ."
                )
            if not question["expected_points"]:
                errors.append(
                    f"Câu {question['id']!r}: hành vi answer cần "
                    "expected_points có ít nhất một ý đáp án."
                )
    return errors


def validate_questions(questions: list[dict], known_ids: set[str]) -> list[str]:
    errors = check_structure(questions)
    if errors:
        return errors
    errors.extend(check_duplicate_ids(questions))
    errors.extend(check_expected_ids(questions, known_ids))
    errors.extend(check_answer_requirements(questions))
    return errors


def summarize_questions(questions: list[dict], rules: list[dict]) -> dict:
    """Đếm phạm vi theo ID căn cứ; câu nhiều điều được tính ở từng điều liên quan."""
    by_id = {rule["id"]: rule for rule in rules}
    law_counts = Counter()
    no_reference = 0
    for question in questions:
        laws = set()
        for rule_id in question["expected_ids"]:
            if rule_id in by_id:
                laws.add(by_id[rule_id]["law_number"])
        if not laws:
            no_reference += 1
        for law in laws:
            law_counts[law] += 1
    return {
        "total": len(questions),
        "review_status": dict(Counter(q["review_status"] for q in questions)),
        "category": dict(Counter(q["category"] for q in questions)),
        "expected_behavior": dict(Counter(q["expected_behavior"] for q in questions)),
        "laws_by_expected_ids": dict(sorted(law_counts.items())),
        "no_resolved_law_reference": no_reference,
        "group_count": len({q["group_id"] for q in questions}),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="Bộ câu hỏi JSON theo cấu trúc buổi 3.3")
    parser.add_argument("--rules", type=Path, default=ROOT / "data/processed/rules.json")
    parser.add_argument("--summary-only", action="store_true", help="Chỉ đếm; không kiểm tra đầy đủ")
    args = parser.parse_args()
    try:
        # Dùng lại bộ đọc UTF-8-sig và dạng list[dict] của dự án.
        questions = load_rules(args.path)
        rules = load_rules(args.rules)
        errors = validate_data(rules)
        if errors:
            raise ValueError("Dữ liệu luật không hợp lệ:\n" + "\n".join(errors))
        errors = check_structure(questions)
        if errors:
            for error in errors:
                print(error)
            return 1
        approved_rules = filter_approved_rules(rules)
        summary = summarize_questions(questions, approved_rules)
        print(f"Tổng số câu: {summary['total']}")
        print(f"Trạng thái duyệt: {summary['review_status']}")
        print(f"Theo nhóm: {summary['category']}")
        print(f"Theo hành vi: {summary['expected_behavior']}")
        print(f"Theo điều luật từ ID căn cứ: {summary['laws_by_expected_ids']}")
        print(f"Không xác định được điều từ ID: {summary['no_resolved_law_reference']}")
        print(f"Số nhóm tình huống: {summary['group_count']}")
        if args.summary_only:
            print("CHỈ THỐNG KÊ: chưa kiểm tra mã trùng, mã căn cứ và yêu cầu answer; chưa kết luận bộ câu hỏi hợp lệ.")
            return 0
        known_ids = {rule["id"] for rule in approved_rules}
        errors = validate_questions(questions, known_ids)
        if errors:
            for error in errors:
                print(error)
            return 1
    except NotImplementedError as error:
        print(f"BÀI TẬP CHƯA HOÀN THÀNH: {error}")
        return 2
    except (OSError, UnicodeError, ValueError, KeyError, TypeError) as error:
        print(f"Không kiểm tra được bộ câu hỏi: {error}")
        return 1
    print("Hợp lệ theo kiểm tra cấu trúc và tham chiếu; chưa xác nhận nội dung hoặc tự duyệt câu hỏi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
