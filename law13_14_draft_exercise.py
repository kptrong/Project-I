"""Bài tập chuyển một hàng bảng 14.3 sang dữ liệu; chỉ ghi bản ghép thử."""

import argparse
import json
from pathlib import Path

from src.data_loader import load_rules, filter_approved_rules
from src.validate_data import validate_data

ROOT = Path(__file__).resolve().parent
TABLE_PATH = ROOT / "data/raw/ifab_law14_table_2026-11-24.json"
RULES_PATH = ROOT / "data/processed/rules.json"


def row_to_original_text(row: dict, headers: list[str]) -> str:
    # TODO 1 — Giữ quan hệ tình huống và hai cột kết quả trong nguyên văn.
    # Đầu vào: row có condition_en, goal_scored_en, no_goal_en, context_en;
    # headers gồm tên bảng, tiêu đề cột có bàn, tiêu đề cột không có bàn.
    # Đầu ra: một chuỗi theo thứ tự: tên bảng, tình huống, tiêu đề có bàn,
    # ô có bàn, tiêu đề không có bàn, ô không có bàn, ngữ cảnh (nếu có).
    # Gợi ý: lập list các chuỗi, thêm context_en khi không rỗng, ghép bằng "\n".
    # Không đổi chữ, không bỏ nhánh vô tình/cố ý hoặc thủ môn cũng vi phạm.
    parts = [
        headers[0],# tên bảng
        row["condition_en"], # tình huống
        headers[1],
        row["goal_scored_en"], # ô có bàn
        headers[2],
        row["no_goal_en"], # ô không có bàn
    ]

    if row["context_en"].strip(): # thêm ngữ cảnh nếu không rỗng
        parts.append(row["context_en"])

    return "\n".join(parts) # ghép các phần thanh một chuỗi, giữ nguyên thứ tự và xuống dòng

def to_rule_record(row: dict, reference: dict, original_text: str) -> dict:
    # TODO 2 — Ánh xạ sang chín trường JSON đang dùng trong dự án.
    # Đầu vào: row, reference có source_url và edition, chuỗi original_text.
    # Đầu ra: dict gồm id, law_number, section, title, original_text,
    # explanation_vi, source_url, edition, review_status.
    # Gợi ý: id lấy proposed_id; title lấy title_vi; explanation_vi lấy trường
    # cùng tên; law_number = 14, section = "14.3", review_status = "draft".
    # URL và phiên bản lấy từ reference, không tự đoán phiên bản mới.
    return {
        "id": row["proposed_id"],
        "law_number": 14,
        "section": "14.3",
        "title": row["title_vi"],
        "original_text": original_text,
        "explanation_vi": row["explanation_vi"],
        "source_url": reference["source_url"],
        "edition": reference["edition"],
        "review_status": "draft",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", default="R06", help="Hàng R01–R10; bắt đầu bằng R06")
    parser.add_argument(
        "--output", type=Path,
        default=ROOT / "data/drafts/rules_law14_table_preview.json",
        help="Tệp ghép thử mới, không ghi đè tệp đã tồn tại",
    )
    args = parser.parse_args()
    try:
        table = json.loads(TABLE_PATH.read_text(encoding="utf-8-sig"))
        matches = [row for row in table["rows"] if row["row_id"] == args.row]
        if len(matches) != 1:
            raise ValueError(f"Không có đúng một hàng {args.row} trong bảng nguồn.")
        row = matches[0]
        original_text = row_to_original_text(row, table["headers_en"])
        record = to_rule_record(row, table, original_text)
        errors = validate_data([record])
        if errors:
            raise ValueError("\n".join(errors))
        if record["review_status"] != "draft":
            raise ValueError("Mục của bài tập phải giữ trạng thái draft.")

        existing = load_rules(RULES_PATH)
        targets = [rule for rule in existing if rule["id"] == row["proposed_id"]]
        if len(targets) != 1:
            raise ValueError("Không tìm được đúng một mục đã chuẩn bị để đối chiếu.")
        expected = dict(targets[0])
        expected["review_status"] = "draft"
        differences = []
        for field, value in expected.items():
            actual = record.get(field)
            # Chấp nhận khác cách xuống dòng, giữ nguyên từ và thứ tự nội dung.
            if isinstance(value, str) and isinstance(actual, str):
                value, actual = " ".join(value.split()), " ".join(actual.split())
            if value != actual:
                differences.append(field)
        if differences:
            raise ValueError("Các trường chưa khớp bản đã chuẩn bị: " + ", ".join(differences))

        # Thay đúng mục cùng mã trong bản ghép thử, tránh nối thêm làm trùng ID.
        combined = []
        for rule in existing:
            combined.append(record if rule["id"] == record["id"] else rule)
        errors = validate_data(combined)
        if errors:
            raise ValueError("\n".join(errors))
        approved = filter_approved_rules(combined)
        if any(rule["id"] == record["id"] for rule in approved):
            raise ValueError("Mục draft vẫn xuất hiện sau bước lọc approved.")
        with args.output.open("x", encoding="utf-8") as file:
            json.dump(combined, file, ensure_ascii=False, indent=2)
            file.write("\n")
    except NotImplementedError as error:
        print(f"Bài tập đang chờ bạn viết code. {error}")
        return 2
    except (OSError, UnicodeError, ValueError, KeyError, TypeError) as error:
        print(f"Không tạo được bản ghép thử: {error}")
        return 1

    print(f"Đã đối chiếu {record['id']}, ghép thử {len(combined)} mục hợp lệ.")
    print(f"Lọc còn {len(approved)} mục approved; mục bài tập vẫn draft.")
    print(f"Đã lưu bản ghép thử: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
