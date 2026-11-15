# Tuần 2, buổi 2 — Tìm kiếm TF-IDF

## Mã và dữ liệu được dùng lại

- `src/data_loader.py`: đọc JSON rồi lọc các mục `approved`.
- `src/text_preparation.py`: đưa vòng lặp người dùng đã viết trong `abc.py` vào hàm `prepare_rules()` để dùng lại, không đổi cách ghép hoặc thứ tự.
- `src/tfidf_search.py`: khung bài tập gồm ba hàm, các phần chính là TODO để người dùng tự viết.
- `tfidf_demo.py`: đọc/lọc/chuẩn bị dữ liệu và gọi hai hàm tìm kiếm; `app.py` và `abc.py` được giữ nguyên.

Đầu vào của bộ tìm kiếm là `prepared_rules`: mỗi dict có `id`, `section`, `source_url`, `edition`, `search_text`. Không lấy nội dung từ tệp minh họa hoặc bổ sung mục chưa duyệt.

## Chuẩn bị môi trường

Trong PowerShell, tại thư mục gốc dự án:

```powershell
conda activate ml_env
python -m pip install -r requirements.txt
python -c "import sklearn; print(sklearn.__version__)"
```

Tên gói cài là `scikit-learn`, tên module import là `sklearn`. Không tạo môi trường mới. Ban đầu kiểm tra trong buổi này cho thấy `ml_env` chưa có gói này; kết quả cài/kiểm tra thực tế được ghi trong `docs/PROGRESS.md`.

## TODO 1 — Học từ tập luật

Làm trong `build_search_index(prepared_rules)`. Hàm đã tạo `rules` theo thứ tự đầu vào và một `TfidfVectorizer`. Bạn tự lấy các chuỗi, dùng `fit_transform()`, rồi trả dict gồm `rules`, `vectorizer`, `matrix`.

`fit_transform()` vừa học bộ từ vựng và trọng số IDF từ tập luật, vừa tạo ma trận vector. Với n mục và v đặc trưng, ma trận có dạng `(n, v)`. Hàng 0 là mục `rules[0]`, hàng 1 là `rules[1]`, v.v. Dùng `for` để lấy văn bản theo thứ tự đó; không đổi thứ tự một bên mà bỏ quên bên còn lại.

Có thể kiểm tra riêng sau khi viết TODO 1:

```python
from src.data_loader import load_rules, filter_approved_rules
from src.text_preparation import prepare_rules
from src.tfidf_search import build_search_index

records = load_rules("data/processed/rules.json")
prepared_rules = prepare_rules(filter_approved_rules(records))
index = build_search_index(prepared_rules)
print(index["matrix"].shape)
print(index["rules"][0]["id"])
```

Số hàng phải bằng số mục đã duyệt, hiện là 4; số cột là số đặc trưng học được, không gán một số đoán trước.

## TODO 2 — Đưa câu hỏi vào cùng hệ tọa độ

Trong `search_rules(question, index)`:

- Câu rỗng hoặc chỉ có khoảng trắng: trả `[]`.
- Dùng `transform()` của **chính vectorizer đã fit** cho một danh sách chứa câu hỏi; vector câu hỏi có dạng `(1, v)`.
- `cosine_similarity` so vector câu hỏi với từng hàng của ma trận luật, cho ma trận điểm `(1, n)`. Lấy hàng duy nhất thành dãy n điểm rồi gọi `rank_results()`.

Vì sao không fit lại cho câu hỏi? `transform()` dùng lại từ vựng và trọng số đã học, nên cột i vẫn có cùng ý nghĩa ở câu hỏi và tập luật. Fit lại có thể đổi từ vựng, trọng số và số cột; không còn là phép so sánh trong cùng không gian. Các từ chỉ xuất hiện ở câu hỏi, ngoài từ vựng đã học, không tạo cột mới. Khi toàn bộ từ của câu hỏi đều ngoài từ vựng, vector câu hỏi là 0 và không có điểm dương.

Tài liệu chính thức: [TfidfVectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html), [cosine_similarity](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html).

Điểm cosine thể hiện sự tương đồng giữa các vector văn bản; không phải xác suất nội dung luật là đúng và chưa đủ để coi kết quả là câu trả lời hoàn chỉnh. Buổi này chỉ tìm và trả lại đoạn luật có nguồn, chưa sinh câu trả lời.

## TODO 3 — Bài tập A, B, C, D

Ví dụ dưới là điểm minh họa do đề bài cho, không phải điểm đo trên dữ liệu luật:

| Vị trí gốc | Mã | Điểm |
|---|---|---|
| 0 | A | 0.18 |
| 1 | B | 0.00 |
| 2 | C | 0.72 |
| 3 | D | 0.34 |

Bạn tự làm ba việc: bỏ điểm không dương, xếp giảm dần theo điểm và lấy tối đa ba mục. Thứ tự mong đợi để đối chiếu sau khi tự làm: **C → D → A**, vị trí gốc **2 → 3 → 0**. B bị loại vì điểm 0.00.

Đầu vào nhỏ để thử riêng `rank_results()` sau khi viết TODO 3, không cần hoàn thành TF-IDF trước:

```python
from src.tfidf_search import rank_results

rules = [
    {"id": "A", "section": "DEMO-A", "search_text": "MINH HỌA A", "source_url": "https://example.invalid/A", "edition": "DEMO"},
    {"id": "B", "section": "DEMO-B", "search_text": "MINH HỌA B", "source_url": "https://example.invalid/B", "edition": "DEMO"},
    {"id": "C", "section": "DEMO-C", "search_text": "MINH HỌA C", "source_url": "https://example.invalid/C", "edition": "DEMO"},
    {"id": "D", "section": "DEMO-D", "search_text": "MINH HỌA D", "source_url": "https://example.invalid/D", "edition": "DEMO"},
]
scores = [0.18, 0.00, 0.72, 0.34]
results = rank_results(rules, scores)
print(results)
```

Gợi ý cho `for`: mỗi lượt cần nhớ cả vị trí lẫn điểm. Sau khi xếp hạng, dùng **vị trí gốc** để lấy lại dict trong `rules`, không dùng thứ hạng mới làm chỉ số của nguồn. Khi đồng điểm, giữ thứ tự gốc. Không thêm kết quả điểm 0 để đủ ba mục.

Mỗi kết quả phải có:

| Trường | Giá trị |
|---|---|
| `id` | Mã của mục luật gốc |
| `section` | Số khoản của cùng mục |
| `content` | `search_text` của cùng mục, gồm tiêu đề và diễn giải |
| `source_url` | URL của cùng mục |
| `edition` | Phiên bản của cùng mục |
| `score` | Điểm tương đồng dưới dạng `float` |

## Chạy sau khi bạn báo hoàn thành

Lưu tệp, báo đã hoàn thành từng TODO hoặc toàn bộ để được đọc và góp ý. Khi có lỗi, chỉ ra dòng lỗi và nguyên nhân để bạn tự sửa trước; không tự thay phần bài tập của bạn.

Lệnh dự kiến sau khi hoàn thành:

```powershell
conda activate ml_env
python tfidf_demo.py "Nhận bóng trực tiếp từ ném biên có bị việt vị không?"
python tfidf_demo.py "   "
python tfidf_demo.py "zzzxqvplm qqqjkvbn"
```

Dùng câu chỉ có khoảng trắng để kiểm tra nhánh câu rỗng ổn định trên PowerShell. Khi kiểm tra sẽ gọi thêm `search_rules("", index)` trực tiếp. Chuỗi lạ trên là ứng viên ngoài bộ từ vựng, cần xác nhận bằng vector thực tế thay vì đoán.

Các tiêu chí sẽ kiểm tra sau khi người dùng viết:

1. Câu hỏi về việt vị: kết quả tối đa ba mục, mọi điểm > 0, điểm giảm dần; mã/khoản/nội dung/URL/phiên bản khớp cùng mục gốc. Chưa ấn định ID hay điểm đoán trước.
2. Câu rỗng: `[]`, không lỗi.
3. Toàn từ ngoài từ vựng: xác nhận vector câu hỏi không có phần tử khác 0; kết quả `[]`.
4. Ví dụ A–D: đúng C, D, A và nguồn của C vẫn là C, nguồn của D vẫn là D, v.v.

Khi TODO còn nguyên, lệnh demo báo bài tập chưa hoàn thành và mã thoát `2`; đây không phải kiểm tra tìm kiếm đã đạt. Kết quả chạy thật được ghi riêng vào nhật ký tiến độ, không thay bằng điểm minh họa.
