"""Bài tập chia theo nhóm; --inspect chỉ rà soát, --write lưu sau khi xác nhận."""

import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path

from src.data_loader import load_rules, filter_approved_rules
from src.validate_data import validate_data
from src.validate_questions import validate_questions, summarize_questions

ROOT = Path(__file__).resolve().parent
PLAN_PATH = ROOT / "data/evaluation/split_plan.json"
QUESTIONS_PATH = ROOT / "data/evaluation/questions_draft.json"
RULES_PATH = ROOT / "data/processed/rules.json"
HISTORY_PATH = ROOT / "data/evaluation/question_review_manifest.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def group_questions(questions: list[dict]) -> dict[str, list[dict]]:
    """Gom cả dict câu hỏi vào list ứng với group_id, giữ nguyên dữ liệu."""
    groups = {}
    for question in questions:
        group_id = question["group_id"]
        if group_id not in groups:
            groups[group_id] = []
        groups[group_id].append(question)
    return groups


def assign_groups(groups: dict[str, list[dict]], forced_dev_groups: set[str],
                  extra_dev_groups: set[str]) -> tuple[list[dict], list[dict]]:
    """Phân nguyên nhóm theo kế hoạch, sắp tên nhóm và ID để lặp lại được."""
    development = []
    test_final = []
    for group_id in sorted(groups):
        records = sorted(groups[group_id], key=lambda question: question["id"])
        if group_id in forced_dev_groups or group_id in extra_dev_groups:
            # extend thêm từng dict; append(records) sẽ tạo list lồng nhau.
            development.extend(records)
        else:
            test_final.extend(records)
    return development, test_final


def check_disjoint(development: list[dict], test_final: list[dict]) -> list[str]:
    """Báo riêng ID trùng và tình huống bị chia sang cả hai tập."""
    development_ids = {question["id"] for question in development}
    test_ids = {question["id"] for question in test_final}
    development_groups = {question["group_id"] for question in development}
    test_groups = {question["group_id"] for question in test_final}
    errors = []
    for question_id in sorted(development_ids & test_ids):
        errors.append(f"ID {question_id} xuất hiện ở cả hai tập.")
    for group_id in sorted(development_groups & test_groups):
        errors.append(f"group_id {group_id} xuất hiện ở cả hai tập.")
    return errors


def load_inputs() -> tuple[list[dict], list[dict], dict, set[str]]:
    plan = json.loads(PLAN_PATH.read_text(encoding="utf-8-sig"))
    for path, key in [(QUESTIONS_PATH, "questions_sha256"),
                      (RULES_PATH, "rules_sha256"), (HISTORY_PATH, "history_sha256")]:
        if sha256(path) != plan[key]:
            raise ValueError(f"{path.name} đã đổi; cần rà soát và cập nhật kế hoạch trước.")
    questions = load_rules(QUESTIONS_PATH)
    rules = load_rules(RULES_PATH)
    errors = validate_data(rules)
    if errors:
        raise ValueError("\n".join(errors))
    approved_rules = filter_approved_rules(rules)
    errors = validate_questions(questions, {rule["id"] for rule in approved_rules})
    if errors:
        raise ValueError("\n".join(errors))
    if any(q["review_status"] != "approved" for q in questions):
        raise ValueError("Chỉ chia các câu đã approved; cần rà lại kế hoạch nếu còn draft.")
    history = json.loads(HISTORY_PATH.read_text(encoding="utf-8-sig"))
    by_id = {item["id"]: item for item in history["current_questions"]}
    forced_groups = set()
    manual_ids = set(plan["additional_mandatory_development_ids"])
    if manual_ids - {q["id"] for q in questions}:
        raise ValueError("Kế hoạch có mã bắt buộc phát triển không tồn tại.")
    for question in questions:
        item = by_id[question["id"]]
        if (item.get("used_for_tuning") is True or item.get("previously_evaluated")
                or item.get("source_question_previously_evaluated")
                or item.get("development_candidate") or question["id"] in manual_ids):
            forced_groups.add(question["group_id"])
    if forced_groups != set(plan["forced_development_group_ids"]):
        raise ValueError("Nhóm bắt buộc phát triển khác kế hoạch đã rà soát.")
    return questions, approved_rules, plan, forced_groups


def audit_split(source: list[dict], development: list[dict], test_final: list[dict],
                rules: list[dict], plan: dict, forced_groups: set[str]) -> None:
    errors = check_disjoint(development, test_final)
    combined = development + test_final
    errors.extend(validate_questions(combined, {rule["id"] for rule in rules}))
    if Counter(q["id"] for q in combined) != Counter(q["id"] for q in source):
        errors.append("Có câu bị bỏ sót, xuất hiện nhiều lần hoặc thêm ngoài bộ gốc.")
    originals = {q["id"]: q for q in source}
    for question in combined:
        if question != originals.get(question["id"]):
            errors.append(f"Câu {question['id']} khác nội dung/trạng thái của bộ gốc.")
    if {q["group_id"] for q in test_final} & forced_groups:
        errors.append("Tập cuối kỳ chứa nhóm bắt buộc phát triển.")
    targets = plan["proposed_targets"]
    if len(development) != targets["development"] or len(test_final) != targets["test_final"]:
        errors.append("Số câu không khớp mục tiêu; cần sửa phương án, không cắt nhóm.")
    for name, records in [("development", development), ("test_final", test_final)]:
        summary = summarize_questions(records, rules)
        if set(summary["category"]) != set(plan["required_categories_each_set"]):
            errors.append(f"{name} chưa đủ năm loại câu theo phương án hiện tại.")
        if set(summary["laws_by_expected_ids"]) != {11, 12, 13, 14}:
            errors.append(f"{name} chưa có đủ bốn điều luật theo phương án hiện tại.")
    if errors:
        raise ValueError("\n".join(errors))


def require_user_confirmation(questions: list[dict], plan: dict) -> None:
    confirmation = plan["user_confirmation"]
    if set(confirmation["question_ids"]) != {q["id"] for q in questions}:
        raise ValueError("Còn câu chưa được người dùng xác nhận nhãn/ý đáp án trong buổi 3.4.")
    if set(confirmation["group_ids"]) != {q["group_id"] for q in questions}:
        raise ValueError("Cần người dùng xác nhận cách gom nhóm.")
    if confirmation["split_policy"] is not True:
        raise ValueError("Phương án chia còn là đề xuất, chưa được người dùng xác nhận.")


def write_bundle(output: Path, questions: list[dict], development: list[dict],
                 test_final: list[dict], rules: list[dict], plan: dict) -> None:
    require_user_confirmation(questions, plan)
    output.mkdir(parents=True, exist_ok=False)
    # Thư mục mới hoàn toàn; từ chối ghi đè lần chia trước.
    (output / "source_questions.json").write_bytes(QUESTIONS_PATH.read_bytes())
    for name, records in [("development.json", development), ("test_final.json", test_final)]:
        with (output / name).open("x", encoding="utf-8") as file:
            json.dump(records, file, ensure_ascii=False, indent=2)
            file.write("\n")
    manifest = {
        "created_at": datetime.now(timezone(timedelta(hours=7))).isoformat(),
        "method": "explicit_groups_sorted_by_group_id_and_question_id",
        "source_sha256": sha256(QUESTIONS_PATH), "rules_sha256": sha256(RULES_PATH),
        "plan_sha256": sha256(PLAN_PATH), "plan_snapshot": plan,
        "files": {name: sha256(output / name) for name in
                  ["source_questions.json", "development.json", "test_final.json"]},
        "summary": {"development": summarize_questions(development, rules),
                    "test_final": summarize_questions(test_final, rules)},
        "evaluation_policy": {"development_allowed_now": True,
                              "test_final_not_before": "week_7"},
        "limitations": plan["limitations"],
    }
    with (output / "split_manifest.json").open("x", encoding="utf-8") as file:
        json.dump(manifest, file, ensure_ascii=False, indent=2)
        file.write("\n")


def verify_bundle(output: Path, questions: list[dict], rules: list[dict],
                  plan: dict, forced_groups: set[str]) -> dict:
    """Đọc lại bộ tệp đã lưu; kiểm tra truy vết và chia nhóm, không tìm kiếm."""
    manifest = json.loads((output / "split_manifest.json").read_text(encoding="utf-8-sig"))
    for name in ["source_questions.json", "development.json", "test_final.json"]:
        if sha256(output / name) != manifest["files"][name]:
            raise ValueError(f"Mã băm không khớp: {name}.")
    if (output / "source_questions.json").read_bytes() != QUESTIONS_PATH.read_bytes():
        raise ValueError("Bản chụp bộ câu hỏi khác bộ gốc.")
    for path, key in [(QUESTIONS_PATH, "source_sha256"),
                      (RULES_PATH, "rules_sha256"), (PLAN_PATH, "plan_sha256")]:
        if sha256(path) != manifest[key]:
            raise ValueError(f"Nguồn hoặc kế hoạch đã đổi: {path.name}.")
    if manifest["plan_snapshot"] != plan:
        raise ValueError("Bản chụp kế hoạch không khớp kế hoạch đang dùng.")
    require_user_confirmation(questions, plan)
    if manifest["method"] != "explicit_groups_sorted_by_group_id_and_question_id":
        raise ValueError("Phương pháp chia trong manifest không khớp chương trình.")
    if manifest["evaluation_policy"] != {
        "development_allowed_now": True, "test_final_not_before": "week_7"
    }:
        raise ValueError("Chính sách đánh giá trong manifest không khớp.")
    if manifest["limitations"] != plan["limitations"]:
        raise ValueError("Các giới hạn trong manifest không khớp kế hoạch.")
    development = load_rules(output / "development.json")
    test_final = load_rules(output / "test_final.json")
    audit_split(questions, development, test_final, rules, plan, forced_groups)
    expected = assign_groups(group_questions(questions), forced_groups,
                             set(plan["proposed_extra_development_group_ids"]))
    if (development, test_final) != expected:
        raise ValueError("Danh sách hoặc thứ tự câu đã lưu khác thuật toán chia.")
    summary = {
        "development": summarize_questions(development, rules),
        "test_final": summarize_questions(test_final, rules),
    }
    # JSON lưu khóa số điều dưới dạng chuỗi, nên chuẩn hóa trước khi so sánh.
    if manifest["summary"] != json.loads(json.dumps(summary)):
        raise ValueError("Thống kê manifest khác dữ liệu trong hai tập.")
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inspect", action="store_true", help="Chỉ rà nguồn/kế hoạch, không gọi TODO")
    parser.add_argument("--write", action="store_true", help="Lưu sau khi code và xác nhận đã hoàn tất")
    parser.add_argument("--verify", action="store_true", help="Kiểm tra bộ tệp đã lưu, không tìm kiếm")
    parser.add_argument("--output", type=Path, default=ROOT / "data/evaluation/splits/session_3_4_v1")
    args = parser.parse_args()
    try:
        if sum([args.inspect, args.write, args.verify]) > 1:
            raise ValueError("Chỉ dùng một chế độ: --inspect, --write hoặc --verify.")
        questions, rules, plan, forced = load_inputs()
        forced_count = sum(q["group_id"] in forced for q in questions)
        print(f"Nguồn: {len(questions)} câu; {len(forced)} nhóm/{forced_count} câu bắt buộc phát triển.")
        print(f"Mục tiêu đang đề xuất: {plan['proposed_targets']}")
        print(f"Đã xác nhận nhãn buổi 3.4: {len(plan['user_confirmation']['question_ids'])} câu.")
        if args.verify:
            summary = verify_bundle(args.output, questions, rules, plan, forced)
            for name, counts in summary.items():
                print(name, counts)
            print("HỢP LỆ: bộ tệp đã lưu khớp nguồn và kế hoạch; chưa chạy tìm kiếm.")
            return 0
        if args.inspect:
            print("Chỉ rà soát; chưa chia dữ liệu hoặc chạy tìm kiếm.")
            return 0
        groups = group_questions(questions)
        if not isinstance(groups, dict):
            raise ValueError("TODO 1 phải trả dict các nhóm.")
        grouped = []
        for group_id, records in groups.items():
            if not isinstance(records, list) or any(q["group_id"] != group_id for q in records):
                raise ValueError("Một nhóm không phải list hoặc chứa câu có group_id khác.")
            grouped.extend(records)
        if Counter(q["id"] for q in grouped) != Counter(q["id"] for q in questions):
            raise ValueError("TODO 1 làm mất hoặc lặp câu.")
        extra = set(plan["proposed_extra_development_group_ids"])
        if extra - set(groups):
            raise ValueError("Nhóm bổ sung phát triển không tồn tại.")
        development, test_final = assign_groups(groups, forced, extra)
        audit_split(questions, development, test_final, rules, plan, forced)
        for name, records in [("development", development), ("test_final", test_final)]:
            print(name, summarize_questions(records, rules))
        if args.write:
            write_bundle(args.output, questions, development, test_final, rules, plan)
            print(f"Đã lưu bản chia mới: {args.output}")
        else:
            print("Bản chia thử trong bộ nhớ; chưa ghi hai tập hoặc chạy tìm kiếm.")
    except NotImplementedError as error:
        print(f"BÀI TẬP CHƯA HOÀN THÀNH: {error}")
        return 2
    except (OSError, UnicodeError, ValueError, KeyError, TypeError) as error:
        print(f"Không chia được dữ liệu: {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
