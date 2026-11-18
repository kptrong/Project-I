"""Bài tập ánh xạ một nhóm Điều 12 sang cấu trúc dữ liệu luật hiện có."""

import json
from pathlib import Path

from src.data_loader import load_rules, filter_approved_rules
from src.validate_data import validate_data

ROOT = Path(__file__).resolve().parent
INPUT_PATH = ROOT / "data/drafts/law12_starter_input.json"
RULES_PATH = ROOT / "data/processed/rules.json"
PREVIEW_PATH = ROOT / "data/drafts/rules_law12_preview.json"


def to_rule_record(source_item: dict) -> dict:
    # TODO — Ánh xạ một mục Điều 12 sang dict dữ liệu luật.
    record = {
        "id": source_item["proposed_id"],
        "law_number": source_item["law"],
        "section": source_item["clause"],
        "title": source_item["heading_vi"],
        "original_text": source_item["english_text"],
        "explanation_vi": source_item["draft_vi"],
        "source_url": source_item["reference"]["url"],
        "edition": source_item["reference"]["edition"],
        "review_status": "draft",
    }
    return record


def main() -> int:
    try:
        source_item = json.loads(INPUT_PATH.read_text(encoding="utf-8-sig"))
        record = to_rule_record(source_item)
        existing = load_rules(RULES_PATH)

        # Khi bài tập đã được duyệt và tích hợp, chạy lại vẫn nhận ra đúng mục.
        approved_record = dict(record)
        approved_record["review_status"] = "approved"
        if approved_record in existing:
            errors = validate_data(existing)
            if errors:
                raise ValueError("\n".join(errors))
            print(f"Mục {record['id']} đã được duyệt và có trong dữ liệu chính thức.")
            return 0

        combined = existing + [record]

        errors = validate_data(combined)
        if errors:
            for error in errors:
                print(error)
            return 1
        if record["review_status"] != "draft":
            raise ValueError("Mục mới của bài tập cần có review_status bằng draft.")

        approved = filter_approved_rules(combined)
        if any(rule["id"] == record["id"] for rule in approved):
            raise ValueError("Mục draft vẫn xuất hiện trong danh sách đã lọc approved.")

        PREVIEW_PATH.write_text(
            json.dumps(combined, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    except NotImplementedError as error:
        print(f"Bài tập cần hoàn thành. {error}")
        return 2
    except (OSError, UnicodeError, ValueError, KeyError) as error:
        print(f"Không chuẩn bị được bản ghép thử. {error}")
        return 1

    print(f"Bản ghép thử có {len(combined)} mục và đạt kiểm tra cấu trúc.")
    print(f"Đã lưu tại {PREVIEW_PATH}")
    print(f"Các mã đã duyệt sau khi lọc: {[rule['id'] for rule in approved]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
