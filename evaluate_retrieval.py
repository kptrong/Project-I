"""Đánh giá Hit@3 theo mã mục, chỉ chấm nhãn expected_ids đã xác nhận."""

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re

from src.data_loader import load_rules, filter_approved_rules
from src.text_preparation import prepare_rules
from src.tfidf_search import build_search_index, search_rules

ROOT = Path(__file__).resolve().parent
DEFAULT_QUESTIONS = ROOT / "data/evaluation/retrieval_questions.json"


def load_questions(path: Path) -> list[dict]:
    """Đọc JSON mới hoặc bảng Markdown bốn cột cũ, giữ nhãn cũ là pending."""
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        if not isinstance(data, list):
            raise ValueError("Bộ câu hỏi JSON phải là một danh sách.")
    else:
        data = []
        for line_number, line in enumerate(
            path.read_text(encoding="utf-8-sig").splitlines(), start=1
        ):
            line = line.strip()
            if not line.startswith("|") or not line.endswith("|"):
                continue
            cells = [cell.strip() for cell in line.split("|")[1:-1]]
            if not cells or not re.fullmatch(r"Q\d{2}", cells[0]):
                continue
            if len(cells) != 4:
                raise ValueError(f"Dòng {line_number} cần đủ bốn cột của bảng cũ.")
            question_id, category, question, expected_section = cells
            data.append({
                "id": question_id,
                "category": category,
                "question": question,
                "expected_section": expected_section.strip("`"),
                "expected_ids": [],
                "label_status": "pending",
                "label_note": "Nhãn cũ chỉ có số khoản, cần đề xuất và xác nhận mã mục.",
            })

    questions = []
    seen_ids = set()
    for position, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"Câu hỏi ở vị trí {position} phải là một đối tượng.")
        question_id = item.get("id")
        if not isinstance(question_id, str) or not question_id.strip():
            raise ValueError(f"Câu hỏi ở vị trí {position} thiếu mã hợp lệ.")
        if question_id in seen_ids:
            raise ValueError(f"Mã câu hỏi bị trùng {question_id}.")
        question = item.get("question")
        if not isinstance(question, str) or not question.strip():
            raise ValueError(f"Câu hỏi {question_id} đang rỗng.")
        expected_ids = item.get("expected_ids")
        if not isinstance(expected_ids, list) or any(
            not isinstance(rule_id, str) or not rule_id.strip()
            for rule_id in expected_ids
        ):
            raise ValueError(f"expected_ids của {question_id} phải là danh sách mã.")
        if len(set(expected_ids)) != len(expected_ids):
            raise ValueError(f"expected_ids của {question_id} có mã lặp.")
        status = item.get("label_status", "pending")
        if not isinstance(status, str) or status not in {"pending", "confirmed"}:
            raise ValueError(f"label_status của {question_id} phải là pending hoặc confirmed.")
        if status == "confirmed" and not expected_ids:
            raise ValueError(f"Câu {question_id} đã confirmed nhưng expected_ids rỗng.")
        seen_ids.add(question_id)
        questions.append({
            **item,
            "question": question.strip(),
            "expected_ids": expected_ids,
            "label_status": status,
        })
    return questions


def has_expected_id(results: list[dict], expected_ids: list[str]) -> bool:
    """Đạt khi một trong tối đa ba ID đầu thuộc tập ID được chấp nhận."""
    accepted_ids = set(expected_ids)
    for result in results[:3]:
        if result.get("id") in accepted_ids:
            return True
    return False


def summarize_hits(rows: list[dict]) -> dict:
    """Chỉ đưa dòng có hit là bool vào mẫu số, dòng chờ duyệt có hit=None."""
    evaluated = 0
    hits = 0
    for row in rows:
        if isinstance(row.get("hit"), bool):
            evaluated += 1
            if row["hit"]:
                hits += 1
    return {
        "total": len(rows),
        "evaluated": evaluated,
        "skipped": len(rows) - evaluated,
        "hits": hits,
        "hit_at_3": hits / evaluated if evaluated else 0.0,
    }


def evaluate_questions(questions: list[dict], index: dict | None) -> list[dict]:
    """Chấm nhãn đã xác nhận, ghi rõ mã kỳ vọng chưa có trong chỉ mục approved."""
    rows = []
    sources = {rule["id"]: rule for rule in index["rules"]} if index else {}
    for question in questions:
        results = search_rules(question["question"], index) if index else []
        top3 = results[:3]
        for result in top3:
            if result["id"] not in sources:
                raise ValueError(f"Kết quả có mã ngoài chỉ mục {result['id']}.")
            source = sources[result["id"]]
            for field in ["section", "source_url", "edition"]:
                if result[field] != source[field]:
                    raise ValueError(f"Kết quả {result['id']} sai trường {field} so với nguồn.")
            if result["content"] != source["search_text"]:
                raise ValueError(f"Nội dung kết quả {result['id']} khác mục nguồn.")

        expected_ids = question.get("expected_ids", [])
        unavailable = [rule_id for rule_id in expected_ids if rule_id not in sources]
        skip_reason = ""
        if question.get("label_status", "pending") != "confirmed":
            skip_reason = "Chờ xác nhận nhãn expected_ids"
        elif not expected_ids:
            skip_reason = "Chưa có expected_ids"
        eligible = not skip_reason
        hit = has_expected_id(top3, expected_ids) if eligible else None
        rows.append({
            **question,
            "expected_ids": expected_ids,
            "eligible": eligible,
            "skip_reason": skip_reason,
            "unavailable_expected_ids": unavailable,
            "top1_id": top3[0]["id"] if top3 else "",
            "top1_section": top3[0]["section"] if top3 else "",
            "top3": top3,
            "hit": hit,
        })
    return rows


def render_report(rows: list[dict], summary: dict, run_at: datetime,
                  questions_path: Path, rules_path: Path) -> str:
    """Lưu nhãn, điều kiện được chấm, mã kết quả và nguồn của lần chạy."""
    question_hash = hashlib.sha256(questions_path.read_bytes()).hexdigest()
    rules_hash = hashlib.sha256(rules_path.read_bytes()).hexdigest()
    lines = [
        "# Kết quả Hit@3 theo mã mục luật",
        "",
        f"Thời điểm chạy {run_at.isoformat(timespec='seconds')}, múi giờ UTC+07:00.",
        f"Bộ câu hỏi `{questions_path.name}`, SHA-256 `{question_hash}`.",
        f"Dữ liệu `{rules_path.name}`, SHA-256 `{rules_hash}`.",
        "",
        f"Tổng {summary['total']} câu, đủ điều kiện chấm {summary['evaluated']} câu, "
        f"bỏ qua {summary['skipped']} câu.",
    ]
    if summary["evaluated"]:
        lines.append(
            f"Hit@3 theo ID = {summary['hits']}/{summary['evaluated']} "
            f"= {summary['hit_at_3']:.2%}."
        )
    else:
        lines.append("Chưa có câu đủ điều kiện chấm, chưa công bố tỷ lệ Hit@3.")
    lines += [
        "",
        "Mẫu số gồm nhãn confirmed có expected_ids hợp lệ. "
        "Câu đã đủ điều kiện nhưng tìm kiếm rỗng được tính chưa đạt.",
        "Mã kỳ vọng đang draft vẫn thuộc nhãn và mẫu số, dù bị lọc khỏi chỉ mục.",
        "Các dòng chờ xác nhận vẫn hiển thị kết quả tìm kiếm để đối chiếu.",
        "",
        "| ID | Câu hỏi | expected_ids | Nhãn | Mã đứng đầu | Top 3 theo thứ tự | Kết quả |",
        "|---|---|---|---|---|---|---|",
    ]
    for row in rows:
        ranked_items = []
        for result in row["top3"]:
            label = f"{result['id']} / {result['section']} ({result['score']:.6f})"
            ranked_items.append(f"[{label}]({result['source_url']})")
        top3_text = "<br>".join(ranked_items) or "—"
        expected = ", ".join(row["expected_ids"]) or "—"
        if row["hit"] is None:
            outcome = row["skip_reason"]
        else:
            outcome = "Đạt" if row["hit"] else "Chưa đạt"
        if row.get("unavailable_expected_ids"):
            outcome += " (mã chưa trong chỉ mục approved " + ", ".join(
                row["unavailable_expected_ids"]
            ) + ")"
        cells = [
            row["id"], row["question"], expected,
            row.get("label_status", "pending"), row["top1_id"] or "—",
            top3_text, outcome,
        ]
        cells = [str(cell).replace("|", "\\|").replace("\n", " ") for cell in cells]
        lines.append("| " + " | ".join(cells) + " |")
    lines.append("")
    for row in rows:
        if row.get("label_note"):
            note = row["label_note"].replace("\n", " ")
            lines.append(f"Nhãn {row['id']} — {note}")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Đánh giá Hit@3 theo expected_ids đã xác nhận.")
    parser.add_argument("--questions", type=Path, default=DEFAULT_QUESTIONS)
    parser.add_argument("--rules", type=Path, default=ROOT / "data/processed/rules.json")
    parser.add_argument("--output", type=Path, help="Tên tệp Markdown mới để lưu kết quả")
    args = parser.parse_args()

    try:
        questions = load_questions(args.questions)
        records = load_rules(args.rules)
        known_ids = {rule["id"] for rule in records}
        for question in questions:
            unknown = set(question["expected_ids"]) - known_ids
            if unknown:
                raise ValueError(
                    f"Câu {question['id']} tham chiếu mã không tồn tại "
                    + ", ".join(sorted(unknown))
                )
        approved = filter_approved_rules(records)
        prepared = prepare_rules(approved)
        index = build_search_index(prepared) if prepared and questions else None
        rows = evaluate_questions(questions, index)
        summary = summarize_hits(rows)
        run_at = datetime.now(timezone(timedelta(hours=7)))
        output = args.output
        if output is None:
            filename = "hit_at_3_ids_" + run_at.strftime("%Y%m%d_%H%M%S_%f") + ".md"
            output = ROOT / "docs/results/by_id" / filename
        report = render_report(rows, summary, run_at, args.questions, args.rules)
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("x", encoding="utf-8", newline="\n") as file:
            file.write(report)
    except (OSError, UnicodeError, ValueError, KeyError) as error:
        print(f"Không đánh giá được bộ câu hỏi. {error}")
        return 1

    print(
        f"Đủ điều kiện chấm {summary['evaluated']}/{summary['total']} câu, "
        f"bỏ qua {summary['skipped']} câu."
    )
    if summary["evaluated"]:
        print(f"Hit@3 theo ID = {summary['hits']}/{summary['evaluated']} = {summary['hit_at_3']:.2%}")
    else:
        print("Chưa có câu đủ điều kiện chấm, chưa công bố tỷ lệ Hit@3.")
    print(f"Đã lưu kết quả tại {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
