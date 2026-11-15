"""Chạy bài tập tìm kiếm sau khi hoàn thành các TODO trong src/tfidf_search.py."""

import argparse

from src.data_loader import load_rules, filter_approved_rules
from src.text_preparation import prepare_rules
from src.tfidf_search import build_search_index, search_rules


def main() -> int:
    parser = argparse.ArgumentParser(description="Bài tập tìm kiếm TF-IDF trên mục luật đã duyệt.")
    parser.add_argument("question", help="Câu hỏi, đặt trong dấu ngoặc kép")
    parser.add_argument("--data", default="data/processed/rules.json", help="Đường dẫn JSON")
    args = parser.parse_args()

    try:
        records = load_rules(args.data)
        approved_rules = filter_approved_rules(records)
        prepared_rules = prepare_rules(approved_rules)
        if not prepared_rules:
            print("Chưa có mục đã duyệt để tạo bộ tìm kiếm.")
            return 0

        index = build_search_index(prepared_rules)
        results = search_rules(args.question, index)
    except NotImplementedError as error:
        print(f"BÀI TẬP CHƯA HOÀN THÀNH: {error}")
        return 2
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Không xử lý được dữ liệu hoặc câu hỏi: {error}")
        return 1

    if not results:
        print("Không có mục luật nào có điểm tương đồng dương với câu hỏi.")
    for result in results:
        print(f"\nMã: {result['id']} | Khoản: {result['section']} | Điểm: {result['score']:.4f}")
        print(f"Nội dung: {result['content']}")
        print(f"Nguồn: {result['source_url']} | Phiên bản: {result['edition']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
