"""Điểm chạy dòng lệnh của dự án chatbot giải thích luật bóng đá."""

EXIT_COMMANDS = {"0", "thoat", "thoát", "exit", "quit", "q"}

from dbm import error

from src.data_loader import load_rules, filter_approved_rules
from src.text_preparation import prepare_rules
from src.tfidf_search import build_search_index, search_rules


def lookup_law(index: dict) -> None:
    """Nhánh Tra cứu luật dùng bộ tìm kiếm đã khởi tạo trong main()."""
    while True:
        # TODO 1 — Nhập và xử lý câu hỏi trong vòng lặp tra cứu.
        question = input("\nNhập câu hỏi (0 để về menu): ").strip()
        if question == "0":
            return
        
        if not question:
            print("Bạn hãy nhập một câu hỏi.")
            continue

        results = search_rules(question, index)
        display_search_results(results)

def display_search_results(results: list[dict]) -> None:
    """Hiển thị các kết quả search_rules trả về theo thứ tự xếp hạng."""
    # TODO 2 — Hiển thị kết quả tra cứu.
    if not results:
        print("Chưa tìm thấy khoản luật phù hợp. Bạn hãy thử câu hỏi khác.")
        return

    for result in results[:3]:
        print(f"\nKhoản {result['section']}")
        print(result["content"])
        print(f"Nguồn: {result['source_url']}")

def main() -> None:
    """Khởi tạo bộ tìm kiếm một lần, sau đó chạy vòng lặp menu."""
    print("CHATBOT GIẢI THÍCH LUẬT BÓNG ĐÁ BẰNG TIẾNG VIỆT")
    print("Project 1 cá nhân tại HUST — thời gian dự kiến: 8 tuần.")
    print(
        "Phạm vi dự kiến: giải thích các luật cơ bản của bóng đá sân 11 người "
        "bằng tiếng Việt, dựa trên tài liệu có nguồn và phiên bản rõ ràng."
    )
    print("Trạng thái: khung Tra cứu luật đang chờ hoàn thành TODO nhập và hiển thị.")
    print("Ở menu, nhập 0, thoat, thoát, exit, quit hoặc q để thoát; hoặc nhấn Ctrl+C.")

    # Đọc, lọc, chuẩn bị và fit một lần trước vòng lặp menu.
    try:
        records = load_rules("data/processed/rules.json")
        approved_rules = filter_approved_rules(records)
        prepared_rules = prepare_rules(approved_rules)
        index = None
        if prepared_rules:
            index = build_search_index(prepared_rules)
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Không khởi tạo được dữ liệu tra cứu: {error}")
        return

    if not approved_rules:
        print("Chưa có mục nào được duyệt.")

    for rule in approved_rules:
        print(f"\nMã: {rule['id']}")
        print(f"Tiêu đề: {rule['title']}")
        print(f"Nguồn: {rule['source_url']}")
    
    while True:
        try:
            print("\n1. Tra cứu luật")
            print("0. Thoát")
            user_input = input("Lựa chọn của bạn: ").strip()

            if user_input.casefold() in EXIT_COMMANDS:
                print("Đã thoát chương trình.")
                break
            if not user_input:
                continue

            if user_input == "1":
                if index is None:
                    print("Chưa có mục đã duyệt để tra cứu.")
                else:
                    try:
                        lookup_law(index)
                    except NotImplementedError as error:
                        print(f"Bài tập cần hoàn thành: {error}")
            else:
                print("Vui lòng chọn 1 để tra cứu hoặc 0 để thoát.")
        except (EOFError, KeyboardInterrupt):
            print("\nĐã thoát chương trình.")
            break


if __name__ == "__main__":
    main()
