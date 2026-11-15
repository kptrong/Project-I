# Tuần 2, buổi 1 — Chuẩn bị văn bản cho TF-IDF

## 1. Luồng đọc và lọc hiện có

Trong `src/data_loader.py`:

- `load_rules(path)` mở JSON bằng UTF-8, gọi `json.load(file)` và trả về một `list` các `dict`. Hàm này giữ cả mục `draft` và `approved`.
- `filter_approved_rules(records)` tạo danh sách rỗng, dùng `for` lấy từng `record`, chỉ `.append(record)` nếu `record.get("review_status") == "approved"`, rồi trả về danh sách đó.

`record` là một từ điển chứa thông tin của một mục luật. `.get("review_status")` đọc giá trị trạng thái của mục; `.append(record)` thêm cả mục nên vẫn giữ được ID, số khoản, nguồn và nội dung.

`app.py` hiện đã gọi hai hàm và có phần liệt kê mã, tiêu đề, nguồn của mục đã duyệt. `abc.py` ban đầu có bài ghép chuỗi minh họa; người dùng đã chuyển sang mẫu thật `law11-003` và ghép thành công bằng `title + ". " + explanation`. Mã nguồn thực hành của người dùng được giữ nguyên khi góp ý.

## 2. Tự ghép một mục thật trước

Trong lần kiểm tra ngày 13/11/2026, dữ liệu có 4 mục và cả 4 đều là `approved`. Chọn mục `law11-003`, khoản 11.3, để thực hành. Đầu vào rút ra từ đúng mục này:

```json
{
  "id": "law11-003",
  "title": "Các trường hợp nhận bóng trực tiếp không bị phạt việt vị",
  "explanation_vi": "Không có lỗi việt vị nếu cầu thủ nhận bóng trực tiếp từ một trong ba tình huống:\n- Phát bóng từ cầu môn.\n- Ném biên.\n- Phạt góc.\n\nĐiều kiện 'nhận bóng trực tiếp' áp dụng cho cả ba trường hợp và phải được giữ khi giải thích ngoại lệ này."
}
```

Đây là dữ liệu thật đã có trong JSON, không phải một lời giải thích mới được thêm trong buổi này. Ký hiệu `\n` trong JSON biểu diễn xuống dòng trong chuỗi Python.

Bạn có thể tự bổ sung vào bài tập `abc.py` để lấy mục từ tệp thay vì nhập lại nội dung bằng tay. Phần lấy dữ liệu như sau; phần ghép để bạn tự viết:

```python
from src.data_loader import load_rules, filter_approved_rules

records = load_rules("data/processed/rules.json")
approved_rules = filter_approved_rules(records)

# Với thứ tự dữ liệu đã kiểm tra, phần tử thứ ba là law11-003.
rule = approved_rules[2]
print(rule["id"])  # Kiểm tra đúng law11-003 trước khi làm tiếp.

title = rule["title"]
explanation = rule["explanation_vi"]

# TODO: Ghép title, dấu chấm và khoảng trắng, rồi explanation thành search_text.
# TODO: In search_text để xem kết quả.
```

`approved_rules[2]` lấy phần tử thứ ba vì Python đánh số từ 0; không dùng chỉ số này làm mã định danh cố định cho chương trình sau này. Nếu thứ tự dữ liệu thay đổi, kiểm tra lại ID trước khi thực hành.

`rule["title"]` đọc chuỗi tiêu đề trong từ điển của mục luật. `rule["explanation_vi"]` đọc chuỗi diễn giải của chính mục đó. Việc ghép tạo chuỗi mới tên `search_text`, không thay thế hai trường trong JSON. Bài minh họa hiện có của bạn đã dùng toán tử `+` đúng; hãy áp dụng cho mục thật này.

Kết quả mong đợi khi in `search_text`:

```text
Các trường hợp nhận bóng trực tiếp không bị phạt việt vị. Không có lỗi việt vị nếu cầu thủ nhận bóng trực tiếp từ một trong ba tình huống:
- Phát bóng từ cầu môn.
- Ném biên.
- Phạt góc.

Điều kiện 'nhận bóng trực tiếp' áp dụng cho cả ba trường hợp và phải được giữ khi giải thích ngoại lệ này.
```

Giữ nguyên tiếng Việt có dấu, nội dung và các dòng trong phần diễn giải. Buổi này chỉ ghép hai trường, chưa chuẩn hóa từ hoặc xây dựng TF-IDF.

Chạy bài tập từ thư mục dự án:

```powershell
conda activate ml_env
python abc.py
```

Gửi đoạn code của bạn sau khi làm với một mục thật. Khi được góp ý và chạy đúng mới chuyển sang phần 3.

## 3. Bước tiếp theo sau khi ghép được một mục

Mục tiêu là dùng `for` lần lượt lấy mỗi `rule` trong `approved_rules`. Với mỗi mục: ghép văn bản của mục đó, tạo một `dict` kết quả giữ nguồn đi cùng văn bản, rồi thêm từ điển này vào danh sách kết quả.

Các trường cần giữ cùng nhau trong mỗi kết quả:

| Trường kết quả | Lấy từ đâu? |
|---|---|
| `id` | `rule["id"]` — nhận diện mục luật |
| `section` | `rule["section"]` — số khoản như `11.3` |
| `source_url` | `rule["source_url"]` — URL của chính khoản đó |
| `edition` | `rule["edition"]` — phiên bản luật |
| `search_text` | Chuỗi mới ghép từ tiêu đề và diễn giải của cùng `rule` |

Một `dict` gom các giá trị thuộc cùng mục vào một chỗ. Vòng `for` đổi `rule` sang mục kế tiếp ở mỗi lượt; cần tạo kết quả từ chính mục đang xét để tránh ghép văn bản của khoản này với nguồn của khoản khác. Nếu không có mục được duyệt, danh sách kết quả cần rỗng.

Người dùng đã gửi code ghép một mục thật và kết quả đã được kiểm tra đúng. Để mở rộng, giữ phần import, đọc và lọc đầu tệp `abc.py`, rồi thay phần bắt đầu từ `rule = approved_rules[2]` bằng đoạn hướng dẫn dưới đây. Đây là mẫu để người dùng tự áp dụng, chưa ghi đè vào `abc.py`.

```python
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

print("Số mục đã chuẩn bị:", len(prepared_rules))
```

`prepared_rules = []` tạo danh sách chứa kết quả của cả buổi. Mỗi lượt `for` lấy một mục đã duyệt, dùng hai trường văn bản của mục đó để tạo chuỗi mới, rồi tạo một `dict` tên `prepared_rule` giữ chuỗi đi cùng nguồn. `.append(prepared_rule)` lưu kết quả của lượt hiện tại vào danh sách. Phải tạo `prepared_rule` bên trong vòng lặp để các kết quả là các từ điển riêng.

Với dữ liệu hiện tại, số mục mong đợi là 4. Nếu không có mục đã duyệt, vòng lặp không chạy lượt nào và danh sách vẫn là `[]`.

Nếu dùng f-string trong bài sau, dấu `f` trước chuỗi cho phép chèn giá trị biểu thức đặt trong `{...}`. Ví dụ `print(f"Mã mẫu: {rule['id']}")` chỉ lấy ID của mục đang xét và đưa vào thông báo; nó không thay đổi dữ liệu của mục.

## 4. Cách đối chiếu kết quả với JSON

1. Mở `data/processed/rules.json`, tìm ID `law11-003`, xác nhận `review_status` là `approved`.
2. So phần đầu của kết quả với toàn bộ `title`. Ngay sau tiêu đề cần có dấu phân cách `". "` của bài tập.
3. Phần còn lại phải giữ nguyên toàn bộ `explanation_vi`, kể cả ba gạch đầu dòng, các dấu xuống dòng và câu nhắc điều kiện nhận bóng trực tiếp.
4. Khi làm danh sách ở phần 3, kiểm tra thêm `id`, `section`, `source_url` và `edition` lấy từ cùng đối tượng trong JSON. Không cần sửa tệp dữ liệu luật để thêm trường tạm `search_text` ở bước học này.

## Kết quả thực tế hiện tại

- Đã chạy mẫu minh họa ban đầu và sau đó chạy bản `abc.py` người dùng viết với mục thật `law11-003`: đều ghép đúng tiêu đề và phần diễn giải, mã thoát 0.
- Đã gọi `load_rules` và `filter_approved_rules` trong Conda `ml_env`: đọc 4 mục, lọc được 4 mục đã duyệt; dữ liệu đạt kiểm tra `validate_data`.
- Đã lấy mẫu thật `law11-003` và tạo kết quả tham chiếu cho bài tập; kiểm tra phần tiêu đề và toàn bộ phần diễn giải được giữ nguyên.
- Đã xác nhận `search_text` trong bản code một mục của người dùng khớp chính xác `title + ". " + explanation_vi` trong JSON, và đầu ra giữ đúng ID của mục 11.3. Bước ghép một mục đã hoàn thành.
- Đã bổ sung mẫu hướng dẫn vòng lặp cho toàn bộ mục. Chưa thay phần một mục trong `abc.py` của người dùng; bước tiếp theo là người dùng áp dụng và gửi lại kết quả. Không thay đổi `rules.json`, `app.py` hoặc triển khai TF-IDF.
- Đã chạy chính khối mẫu vòng lặp của tài liệu trên dữ liệu hiện có: 4 kết quả khớp văn bản, thứ tự và metadata của từng mục; đầu vào không đổi, mỗi kết quả là một dict riêng. Thử đầu vào approved rỗng cho kết quả `[]`. Đây là kiểm tra mẫu hướng dẫn, chưa phải bản vòng lặp do người dùng lưu trong `abc.py`.
