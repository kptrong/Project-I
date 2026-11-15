

def prepare_rules(approved_rules: list[dict]) -> list[dict]:
    """Nhận các mục đã lọc approved; giữ thứ tự và nguồn đi cùng văn bản."""
    prepared_rules = []
    for rule in approved_rules:
        title = rule["title"]
        explanation = rule["explanation_vi"]
        search_text = title + ". " + explanation
        prepared_rule = {
            "id": rule["id"],
            "section": rule["section"],
            "source_url": rule["source_url"],
            "edition": rule["edition"],
            "search_text": search_text,
        }
        prepared_rules.append(prepared_rule)
    return prepared_rules
