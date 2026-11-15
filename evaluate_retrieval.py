"""Khung đánh giá Hit@3 trên bảng câu hỏi do người dùng gán khoản kỳ vọng."""

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
from pathlib import Path
import re

from src.data_loader import load_rules, filter_approved_rules
from src.text_preparation import prepare_rules
from src.tfidf_search import build_search_index, search_rules

ROOT = Path(__file__).resolve().parent


def load_questions(path: Path) -> list[dict]:
    """Đọc bốn cột của các dòng Qxx trong bảng Markdown của bài tập."""
    questions = []
    seen_ids = set()
    for line_number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), start=1):
        line = line.strip()
        if not line.startswith("|") or not line.endswith("|"):
            continue
        cells = [cell.strip() for cell in line.split("|")[1:-1]]
        if not cells or not re.fullmatch(r"Q\d{2}", cells[0]):
            continue
        if len(cells) != 4:
            raise ValueError(f"Dòng {line_number} của bảng câu hỏi cần đủ bốn cột.")
        question_id, category, question, expected_section = cells
        if question_id in seen_ids:
            raise ValueError(f"Mã câu hỏi bị trùng {question_id}.")
        if not question:
            raise ValueError(f"Câu hỏi {question_id} đang rỗng.")
        seen_ids.add(question_id)
        questions.append({
            "id": question_id,
            "category": category,
            "question": question,
            "expected_section": expected_section.strip("`"),
        })
    if not questions:
        raise ValueError("Chưa tìm thấy dòng Qxx trong bảng câu hỏi.")
    return questions


def has_expected_section(results: list[dict], expected_section: str) -> bool:
    """Một câu đạt khi khoản kỳ vọng có mặt trong tối đa ba kết quả đầu."""
    # TODO 1 — Lấy khoản từ top 3 và kiểm tra khoản kỳ vọng.
    if not results:
        return False

    for result in results[:3]:
        if result["section"] == expected_section:
            return True
    return False


def summarize_hits(rows: list[dict]) -> dict:
    """Tổng hợp các dòng đánh giá có trường hit là True hoặc False."""
    # TODO 2 — Đếm số câu tìm thấy và tính Hit@3.
    # Đầu vào rows là list[dict], mỗi dòng có hit là bool của TODO 1.
    # Đầu ra là {"total": số câu, "hits": số câu đạt, "hit_at_3": tỷ lệ 0–1}.
    # Gợi ý dùng len(rows), for để đếm hit bằng True, rồi chia hits cho total.
    # Tất cả câu đã đánh giá đều thuộc mẫu số, kể cả câu không có kết quả.
    # Với rows rỗng, quy ước total = 0, hits = 0 và hit_at_3 = 0.0.

    total = len(rows)
    hits = 0
    for row in rows:
        if row["hit"]:
            hits += 1
    hit_at_3 = hits / total if total > 0 else 0.0
    return {"total": total, "hits": hits, "hit_at_3": hit_at_3}


def evaluate_questions(questions: list[dict], index: dict) -> list[dict]:
    """Dùng lại bộ tìm kiếm hiện có và giữ thứ tự kết quả của từng câu."""
    rows = []
    sources = {rule["id"]: rule for rule in index["rules"]}
    for question in questions:
        results = search_rules(question["question"], index)
        top3 = results[:3]
        for result in top3:
            source = sources[result["id"]]
            for field in ["section", "source_url", "edition"]:
                if result[field] != source[field]:
                    raise ValueError(f"Kết quả {result['id']} sai trường {field} so với nguồn.")
            if result["content"] != source["search_text"]:
                raise ValueError(f"Nội dung kết quả {result['id']} khác mục nguồn.")
        hit = has_expected_section(results, question["expected_section"])
        top1_section = ""
        if top3:
            top1_section = top3[0]["section"]
        rows.append({
            **question,
            "top1_section": top1_section,
            "top3": top3,
            "hit": hit,
        })
    return rows


def render_report(rows: list[dict], summary: dict, run_at: datetime,
                  questions_path: Path, rules_path: Path) -> str:
    """Lưu các khoản, điểm và nguồn thực tế bên cạnh nhãn người dùng đã điền."""
    question_hash = hashlib.sha256(questions_path.read_bytes()).hexdigest()
    rules_hash = hashlib.sha256(rules_path.read_bytes()).hexdigest()
    lines = [
        "# Kết quả đánh giá tìm kiếm Điều 11",
        "",
        f"Thời điểm chạy {run_at.isoformat(timespec='seconds')}, múi giờ UTC+07:00.",
        f"Bộ câu hỏi `{questions_path.name}`, SHA-256 `{question_hash}`.",
        f"Dữ liệu `{rules_path.name}`, SHA-256 `{rules_hash}`.",
        "",
        f"Số câu đạt {summary['hits']}/{summary['total']}. Hit@3 bằng {summary['hit_at_3']:.2%}.",
        "",
        "| ID | Câu hỏi | Khoản kỳ vọng | Khoản đứng đầu | Top 3 theo thứ tự | Kết quả |",
        "|---|---|---|---|---|---|",
    ]
    for row in rows:
        ranked_items = []
        for result in row["top3"]:
            label = f"{result['section']} ({result['id']}, {result['score']:.6f})"
            ranked_items.append(f"[{label}]({result['source_url']})")
        top3_text = "<br>".join(ranked_items) or "—"
        top1_text = row["top1_section"] or "—"
        outcome = "Đạt" if row["hit"] else "Chưa đạt"
        lines.append(
            f"| {row['id']} | {row['question']} | {row['expected_section']} | "
            f"{top1_text} | {top3_text} | {outcome} |"
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Đánh giá Hit@3 sau khi gán khoản kỳ vọng.")
    parser.add_argument("--questions", type=Path, default=ROOT / "docs/RETRIEVAL_EVALUATION.md")
    parser.add_argument("--rules", type=Path, default=ROOT / "data/processed/rules.json")
    parser.add_argument("--output", type=Path, help="Tên tệp Markdown mới để lưu kết quả")
    args = parser.parse_args()

    try:
        questions = load_questions(args.questions)
        missing = [question["id"] for question in questions if not question["expected_section"]]
        if missing:
            print("Hãy điền và xác nhận khoản kỳ vọng trước khi chạy cho các câu " + ", ".join(missing))
            return 2

        approved = filter_approved_rules(load_rules(args.rules))
        prepared = prepare_rules(approved)
        available_sections = {rule["section"] for rule in prepared}
        for question in questions:
            if question["expected_section"] not in available_sections:
                raise ValueError(f"Khoản kỳ vọng của {question['id']} chưa có trong dữ liệu đã duyệt.")

        index = build_search_index(prepared)
        rows = evaluate_questions(questions, index)
        summary = summarize_hits(rows)
        run_at = datetime.now(timezone(timedelta(hours=7)))
        output = args.output
        if output is None:
            filename = "law11_hit_at_3_" + run_at.strftime("%Y%m%d_%H%M%S_%f") + ".md"
            output = ROOT / "docs/results" / filename
        report = render_report(rows, summary, run_at, args.questions, args.rules)
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("x", encoding="utf-8", newline="\n") as file:
            file.write(report)
    except NotImplementedError as error:
        print(f"Bài tập cần hoàn thành {error}")
        return 2
    except (OSError, UnicodeError, ValueError, KeyError) as error:
        print(f"Không đánh giá được bộ câu hỏi. {error}")
        return 1

    print(f"Hit@3 = {summary['hits']}/{summary['total']} = {summary['hit_at_3']:.2%}")
    print(f"Đã lưu kết quả tại {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
