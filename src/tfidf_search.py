"""Khung bài tập TF-IDF: các thuật toán chính chờ người dùng triển khai."""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def build_search_index(prepared_rules: list[dict]) -> dict:
    """Tạo bộ tìm kiếm từ danh sách mục đã duyệt có search_text.

    Quy ước đầu ra:
    {"rules": rules, "vectorizer": vectorizer, "matrix": document_matrix}
    Hàng i của document_matrix phải ứng với rules[i].
    """
    rules = list(prepared_rules)
    if not rules:
        raise ValueError("Cần ít nhất một mục đã duyệt để tạo bộ tìm kiếm.")

    vectorizer = TfidfVectorizer()

    # TODO 1 — Tạo ma trận TF-IDF và trả về bộ tìm kiếm.
    texts = [] # lưu search_text của từng mục theo đúng thứ tự rules.
    for rule in rules:
        texts.append(rule["search_text"])

    document_matrix = vectorizer.fit_transform(texts)

    return {
        "rules": rules,
        "vectorizer": vectorizer,
        "matrix": document_matrix,
    }

def search_rules(question: str, index: dict) -> list[dict]:
    """Nhận câu hỏi và trả tối đa 3 kết quả có điểm dương.

    index phải là kết quả của build_search_index().
    Định dạng kết quả được mô tả trong rank_results().
    """
    # TODO 2A — Xử lý câu hỏi rỗng.
    question = question.strip()
    if not question:
        return []
    # TODO 2B — Đưa câu hỏi vào cùng không gian vector với tập luật.
    query_vector = index["vectorizer"].transform([question])
    # TODO 2C — Tính điểm rồi gọi rank_results().
    matrix = index["matrix"]
    scores = cosine_similarity(query_vector, matrix).flatten()
    return rank_results(index["rules"], scores)
    

def rank_results(rules: list[dict], scores) -> list[dict]:
    """Lọc và xếp hạng, không thay đổi rules hoặc scores.

    Mỗi kết quả phải là dict có:
    id, section, content, source_url, edition, score.
    content lấy từ search_text của mục; score là float.
    Khi đồng điểm, giữ thứ tự ban đầu để kết quả ổn định.
    """
    if len(rules) != len(scores):
        raise ValueError("Số điểm phải bằng số mục luật.")

    # TODO 3A — Lọc điểm dương và giữ vị trí gốc.
    candidates = []
    for i, score in enumerate(scores):
        if score > 0:
            candidates.append((i, float(score)))
    # TODO 3B — Sắp xếp và lấy tối đa ba cặp.
    candidates.sort(key=lambda x: x[1], reverse=True)
    # TODO 3C — Lấy đúng mục nguồn và trả danh sách kết quả.
    results = []
    for i, score in candidates[:3]:
        rule = rules[i]
        results.append({
            "id": rule["id"],
            "section": rule["section"],
            "content": rule["search_text"],
            "source_url": rule["source_url"],
            "edition": rule["edition"],
            "score": score
        })
    return results