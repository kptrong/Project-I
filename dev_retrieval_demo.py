"""Chạy thử TF-IDF trên development.json; không có chế độ chạy tập cuối kỳ."""

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path

from evaluate_retrieval import evaluate_questions, summarize_hits
from src.data_loader import load_rules, filter_approved_rules
from src.text_preparation import prepare_rules
from src.tfidf_search import build_search_index
from src.validate_questions import validate_questions

ROOT = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--split-dir", type=Path,
                        default=ROOT / "data/evaluation/splits/session_3_4_v1")
    args = parser.parse_args()
    try:
        manifest = json.loads((args.split_dir / "split_manifest.json").read_text(encoding="utf-8-sig"))
        if manifest["evaluation_policy"]["development_allowed_now"] is not True:
            raise ValueError("Bản chia chưa cho phép chạy tập phát triển.")
        confirmation = manifest["plan_snapshot"]["user_confirmation"]
        if confirmation["split_policy"] is not True:
            raise ValueError("Bản chia chưa ghi xác nhận phương án của người dùng.")
        dev_path = args.split_dir / "development.json"
        rules_path = ROOT / "data/processed/rules.json"
        if digest(dev_path) != manifest["files"]["development.json"]:
            raise ValueError("Tập phát triển đã đổi so với bản chia đã ghi.")
        if digest(rules_path) != manifest["rules_sha256"]:
            raise ValueError("Dữ liệu luật đã đổi; cần ghi rõ phiên bản chạy mới trước khi đo.")
        questions = load_rules(dev_path)
        if any(q["review_status"] != "approved" for q in questions):
            raise ValueError("Tập phát triển có câu chưa approved.")
        if not {q["id"] for q in questions} <= set(confirmation["question_ids"]):
            raise ValueError("Có câu phát triển chưa được người dùng xác nhận nhãn.")
        rules = filter_approved_rules(load_rules(rules_path))
        errors = validate_questions(questions, {rule["id"] for rule in rules})
        if errors:
            raise ValueError("\n".join(errors))
        # Chỉ chấm câu answer. Hiện chưa có cơ chế đánh giá hỏi lại/ngoài phạm vi.
        answer_questions = []
        skipped = []
        for question in questions:
            if question["expected_behavior"] == "answer":
                answer_questions.append({**question, "label_status": "confirmed"})
            else:
                skipped.append({"id": question["id"], "behavior": question["expected_behavior"],
                                "reason": "Không chấm hành vi này bằng Hit@3 của bộ tìm kiếm."})
        prepared = prepare_rules(rules)
        index = build_search_index(prepared) if answer_questions else None
        rows = evaluate_questions(answer_questions, index)
        summary = summarize_hits(rows)
        report = {
            "run_at": datetime.now(timezone(timedelta(hours=7))).isoformat(),
            "dataset_role": "development", "development_sha256": digest(dev_path),
            "split_manifest_sha256": digest(args.split_dir / "split_manifest.json"),
            "rules_sha256": digest(rules_path), "summary_answer_only": summary,
            "skipped_behavior_cases": skipped, "rows": rows,
            "test_final_queried": False,
            "limitation": "Chạy thử tập phát triển, không phải kết quả cuối kỳ hoặc chất lượng mọi hành vi.",
        }
        output_dir = ROOT / "docs/results/development"
        output_dir.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(timezone(timedelta(hours=7))).strftime("%Y%m%d_%H%M%S_%f")
        output = output_dir / f"session_3_4_dev_{stamp}.json"
        with output.open("x", encoding="utf-8") as file:
            json.dump(report, file, ensure_ascii=False, indent=2)
            file.write("\n")
    except (OSError, UnicodeError, ValueError, KeyError, TypeError) as error:
        print(f"Chưa chạy được tập phát triển: {error}")
        return 1
    print(f"Phát triển: {len(questions)} câu; {len(answer_questions)} answer được chấm.")
    if summary["evaluated"]:
        print(f"Hit@3 phát triển (answer): {summary['hits']}/{summary['evaluated']}")
    else:
        print("Không có câu answer để chấm; chưa công bố tỷ lệ.")
    print(f"Các hành vi không chấm: {len(skipped)} câu. Đã lưu: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
