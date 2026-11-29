# Buổi 3.2 — Dữ liệu Điều 13 và Điều 14

Ngày chuẩn bị: 24/11/2026. Phiên bản: **IFAB 2026/27**.

Đã chuẩn bị 36 mục mới trong `data/processed/rules.json`: `law13-001`–`011` và `law14-001`–`025`, ban đầu tất cả `draft`. **Cập nhật 29/11/2026:** hai TODO đã hoàn thành và kiểm tra với đủ 10 hàng; trợ lý đã đối chiếu và duyệt 35 mục còn lại theo yêu cầu người dùng (law13-009 đã duyệt ngày 24/11). Dữ liệu chính hiện có **71 approved, 0 draft**. **Buổi 3.2 đã hoàn thành:** người dùng báo xong bước 2; trợ lý đã tạo chỉ mục mới, chạy năm câu qua hàm tìm kiếm và app.py, lưu kết quả 5/5 Hit@3, 4/5 đúng ở vị trí đầu. Câu về vị trí chân thủ môn đúng ở hạng 3, còn hạn chế xếp hạng. Các hướng dẫn viết TODO và báo cáo trước duyệt phía dưới được giữ làm tài liệu học/lịch sử, không phải trạng thái hiện tại.

## 1. Theo dấu dữ liệu trong dự án

1. HTML và ảnh chính thức trong `data/raw/` giữ căn cứ nguồn, kể cả định dạng thêm/xóa. [Thông tin nguồn](../data/raw/IFAB_LAW13_14_SOURCE.md) ghi URL, phiên bản, ngày tải, mã băm.
2. Hai bản trích `ifab_law13_extracted_2026-11-24.json`, `ifab_law14_extracted_2026-11-24.json` đánh số đoạn Pxxx. Bản chép bảng `ifab_law14_table_2026-11-24.json` giữ riêng tình huống và hai cột kết quả; có thêm ngữ cảnh và diễn giải dự thảo phục vụ bài tập. Đây là bản xử lý để học, không thay thế HTML/ảnh gốc.
3. `data/drafts/law13_14_record_map.json` nối ID với các đoạn/hàng nguồn. [Bảng đối chiếu](LAW13_14_REVIEW.md) trình bày quan hệ này để bạn duyệt.
4. `rules.json` là dữ liệu ứng dụng đọc: `original_text` giữ nguyên chữ nguồn, `explanation_vi` là diễn giải đang chờ bạn duyệt.
5. `load_rules()` trong `src/data_loader.py` đọc toàn bộ JSON. `filter_approved_rules()` dùng vòng `for`, chỉ thêm `record` có `review_status == "approved"` vào danh sách kết quả.
6. `prepare_rules()` trong `src/text_preparation.py` ghép `title + ". " + explanation_vi`, giữ ID, số khoản, URL và phiên bản đi cùng văn bản. `build_search_index()` tạo TF-IDF một lần trước vòng lặp menu ở `app.py`.

Không cần sửa bộ đọc hay thuật toán TF-IDF để nhận số điều mới: các hàm hiện có xử lý từng mục theo cùng cấu trúc.

## 2. Ví dụ chia mục Điều 13

`law13-009` lấy nguyên đoạn P022 của 13.3 và giữ ba nhánh cùng nhau:

- Đối phương không đủ khoảng cách: đá lại, trừ khi có thể áp dụng lợi thế.
- Người đá chủ động đá nhanh, đối phương ở gần chặn được bóng: cho tiếp tục.
- Đối phương cố tình ngăn thực hiện nhanh quả phạt: thẻ vàng vì trì hoãn.

Nếu tách riêng câu đầu, kết quả tìm kiếm có thể khiến người đọc tưởng mọi lần chặn bóng khi đứng gần đều phải đá lại. Vì vậy điểm chia ở cuối cả đoạn, sau khi đủ quy tắc, ngoại lệ và chế tài. Mục khoảng cách 9,15 m chung được giữ riêng ở `law13-006` để dễ tìm theo câu hỏi về vị trí.

## 3. Ví dụ chuyển hàng bảng Điều 14

Mở ảnh [bảng chính thức](../data/raw/ifab_law14_summary_2026-11-24.png), tìm hàng **Double touch by kicker** (R06). Mục tương ứng là `law14-021`, khoản 14.3.

| Loại hai chạm | Bóng vào trực tiếp từ cú sút | Bóng không vào |
|---|---|---|
| Vô tình ngay khi sút, theo định nghĩa 14.2 | Đá lại | Phạt gián tiếp; đá lại nếu thủ môn cũng vi phạm |
| Cố ý chạm lại trước cầu thủ khác | Phạt gián tiếp | Phạt gián tiếp |

Đoạn ngữ cảnh 14.2 phải đi kèm: vô tình là đá bằng hai chân đồng thời hoặc bóng chạm chân/cẳng chân không sút ngay sau cú đá; với lỗi dùng tay trong nhánh cố ý, nguyên văn 14.2 quy định phạt trực tiếp.

Đầu vào bài tập là `row`, một `dict`. `row["condition_en"]` lấy tên tình huống của đúng hàng. `row["goal_scored_en"]` và `row["no_goal_en"]` lấy hai ô khác nhau. Chúng là chuỗi, có thể chứa nhiều nhánh và xuống dòng; không được chỉ giữ một kết quả chung cho cả hàng.

Kết quả mong đợi của TODO 1 là một chuỗi theo thứ tự:

```text
Outcome of the penalty kick
Double touch by kicker
Goal scored from the kick
[nguyên văn ô có bàn, gồm cả vô tình và cố ý]
No goal scored from the kick
[nguyên văn ô không có bàn, gồm ngoại lệ thủ môn]
[các đoạn nguyên văn ngữ cảnh từ 14.2]
```

Dấu ngoặc vuông trên chỉ giải thích bố cục, không được chép vào dữ liệu thật. Các ô đã có nguyên văn trong đầu vào; bạn không cần tự dịch ngược sang tiếng Anh.

## 4. Viết từng TODO

Mở `law13_14_draft_exercise.py`.

**Làm TODO 1 trước:** hàm `row_to_original_text(row, headers)` ghép tình huống, tên cột, các ô và ngữ cảnh. Gợi ý dùng một `list` để giữ đúng thứ tự, rồi `"\n".join(...)`. Mỗi phần tử trong list là một phần của chính hàng luật đang xử lý. Giữ ngữ cảnh nếu không rỗng.

**Sau khi TODO 1 đúng, làm TODO 2:** hàm `to_rule_record(...)` tạo `dict` chín trường của dự án. Gán khóa đầu ra với giá trị lấy từ `row`, `reference` hoặc `original_text`; số điều là 14, khoản là `"14.3"`, trạng thái luôn `"draft"`. Cách ánh xạ giống bài tập Điều 12; khác ở chỗ nguyên văn lần này được dựng từ các ô có quan hệ với nhau.

Trong phần chạy đã chuẩn bị, vòng `for rule in existing` duyệt từng mục trong dữ liệu. Với đúng ID của bài tập, bản ghép thử dùng `record` bạn vừa tạo; các mục khác giữ nguyên. Cách này tránh nối thêm một đối tượng có ID đã tồn tại.

F-string ở thông báo cuối như `f"Đã đối chiếu {record['id']}"` chỉ chèn mã của mục đang xử lý vào thông báo, không sửa nội dung luật.

Chương trình chỉ ghi **bản ghép thử** trong `data/drafts/`, không sửa `rules.json` và không chuyển mục sang `approved`. Nó từ chối ghi đè tệp đầu ra đã tồn tại; dùng `--output` với tên mới nếu muốn chạy lại. Bản dữ liệu chính đã được chuẩn bị sẵn để bạn đối chiếu độc lập với việc học code.

Hai TODO đã được người dùng hoàn thành và kiểm tra với đủ 10 hàng. Khi chỉnh dữ liệu đầu vào bài tập, cần đối chiếu lại hai hàm; ngày 29/11 đã kiểm tra lại 10/10 hàng sau khi đồng bộ diễn giải của R06.

## 5. Lệnh chạy trên Windows

Mở Anaconda PowerShell Prompt hoặc terminal đã hỗ trợ Conda:

```powershell
cd D:\football-rules-chatbot
conda activate ml_env
python src/validate_data.py data/processed/rules.json
python -c "from collections import Counter; from src.data_loader import load_rules, filter_approved_rules; r=load_rules('data/processed/rules.json'); print(Counter(x['review_status'] for x in r)); print('approved:', len(filter_approved_rules(r)))"
```

Sau đợt đối chiếu 29/11/2026: 71 mục hợp lệ về cấu trúc; **71 `approved`, 0 `draft`**. Bộ lọc lấy đủ 71 mục để tạo TF-IDF khi khởi động lại ứng dụng. Preview cũ giữ trạng thái tại lúc tạo, không cần đổi trạng thái trong preview.

Sau khi bạn viết xong hai TODO:

```powershell
python law13_14_draft_exercise.py
python src/validate_data.py data/drafts/rules_law14_table_preview.json
```

Trước khi viết, lệnh bài tập báo còn TODO và trả mã thoát 2; chưa sinh tệp preview, nên chưa chạy lệnh kiểm tra preview. Chạy lại với tên mới nếu preview cũ đã tồn tại:

```powershell
python law13_14_draft_exercise.py --row R06 --output data/drafts/rules_law14_table_preview_02.json
```

Kiểm tra hồi quy hiện có và chạy ứng dụng:

```powershell
python -m unittest discover -s tests -v
python app.py
```

## 6. Duyệt dữ liệu và tạo lại TF-IDF

Đối chiếu từng ID theo [LAW13_14_REVIEW.md](LAW13_14_REVIEW.md). Kiểm tra nguyên văn, diễn giải, mọi điều kiện/ngoại lệ và đúng cột kết quả trước khi đổi **đúng mục đó** sang `approved`. Các mục chưa kiểm tra giữ `draft`. Chạy lại validator sau khi lưu.

Khi đã duyệt các mục cần dùng, thoát `app.py` rồi chạy lại `python app.py`. Lúc khởi động, ứng dụng đọc lại JSON, lọc lại trạng thái và gọi `fit_transform()` trên tập đã duyệt mới. Nếu giữ cửa sổ chương trình cũ đang chạy, chỉ mục trong bộ nhớ vẫn là tập cũ. Mỗi lần chạy `tfidf_demo.py` cũng tạo chỉ mục mới từ dữ liệu trên đĩa.

## 7. Năm câu chạy sau khi duyệt

Đã chạy ngày **29/11/2026** trên chỉ mục mới gồm 71 mục đã duyệt, ma trận (71, 618), dùng đúng năm câu bên dưới. Hit@3 = **5/5**, đúng ở vị trí đầu = **4/5**. Q11 lấy nguyên câu từ bộ 15 câu Điều 11 của tuần 2. [Báo cáo thực tế](results/session_3_2_after_approval_20261129_153247_533044.md) lưu đủ top 3, điểm, khoản, nội dung, URL và bản ghi chạy app.py.

| Câu | ID kỳ vọng để đối chiếu | Trạng thái |
|---|---|---|
| Đá phạt gián tiếp đi thẳng vào cầu môn đối phương thì xử lý thế nào? | law13-003 | Đạt, đúng hạng 1 |
| Đối phương cố tình ngăn đá phạt nhanh có bị thẻ vàng không? | law13-009 | Đạt, đúng hạng 1 |
| Phạt đền vô tình chạm bóng hai lần rồi bóng vào cầu môn thì xử lý thế nào? | law14-008 hoặc law14-021 | Đạt, hai mã ở hạng 1 và 2 |
| Đá phạt đền, khi bóng được đá thì chân thủ môn phải ở đâu? | law14-003 | Đạt top 3, đúng hạng 3; chưa đúng hạng 1 |
| Đang ở vị trí việt vị mà nhận bóng trực tiếp từ một quả ném biên thì có bị phạt không? | law11-003 | Đạt, đúng hạng 1 |

Lệnh tra cứu từng câu sau khi các mục kỳ vọng đã được duyệt:

```powershell
python tfidf_demo.py "Đá phạt gián tiếp đi thẳng vào cầu môn đối phương thì xử lý thế nào?"
python tfidf_demo.py "Đối phương cố tình ngăn đá phạt nhanh có bị thẻ vàng không?"
python tfidf_demo.py "Phạt đền vô tình chạm bóng hai lần rồi bóng vào cầu môn thì xử lý thế nào?"
python tfidf_demo.py "Đá phạt đền, khi bóng được đá thì chân thủ môn phải ở đâu?"
python tfidf_demo.py "Đang ở vị trí việt vị mà nhận bóng trực tiếp từ một quả ném biên thì có bị phạt không?"
```

Cả năm câu đã được kiểm tra lại qua app.py thật: mã thoát 0, hiển thị đúng thứ tự, nội dung, khoản và nguồn. Câu thứ tư cần cải thiện xếp hạng: law14-012 và law14-021 đứng trước law14-003 vì dùng nhiều từ chung về thủ môn, đá phạt và chân; TF-IDF từ đơn chưa hiểu trọng tâm vị trí chân. Chưa chỉnh thuật toán trong lượt đo này. Bộ 30 câu đánh giá cũ vẫn chạy bằng `python evaluate_retrieval.py`; việc đó chưa thay thế kiểm tra Điều 13–14.

## 8. Kiểm tra đã thực hiện trước duyệt

- Validator: 71 mục hợp lệ, không mã trùng/thiếu trường/sai trạng thái/khác phiên bản.
- Đối chiếu lại bản trích nguồn: phủ đủ 27 đoạn Điều 13, 52 đoạn Điều 14 và 10 hàng bảng; các đoạn được ánh xạ xuất hiện nguyên văn trong đúng mục JSON. Không đưa câu gạch bỏ về tự động cảnh cáo trở lại.
- 35 mục cũ giữ nguyên; tái dựng JSON của chúng cho SHA-256 `ba2544d9f898dfe42c2553c129e93589c7c8d469d2d1809965ef68a908183ee3`, khớp trước sửa.
- Lọc duyệt còn đúng 35 mục; 36 ID mới không nằm trong chỉ mục. Ma trận TF-IDF `(35, 558)`.
- 31 kiểm tra hồi quy hiện có đều đạt. Biên dịch cú pháp hai tệp Python đã thay đổi thành công.
- Chạy `app.py`, hiển thị đúng 35 mục đã duyệt, không hiển thị ID draft, nhập `0` thoát thành công; dữ liệu không bị sửa.
- Chạy một câu hồi quy riêng về nhận bóng từ ném biên: `law11-003` đứng đầu, điểm khoảng 0,6145; khoản và URL các kết quả khớp dữ liệu. Đây chưa phải bộ năm câu sau duyệt.
- Bài tập dừng đúng tại TODO 1, mã thoát 2. Chưa kiểm tra thuật toán bạn sẽ tự viết.

Chi tiết phép kiểm tra nguồn/dữ liệu/chỉ mục và kết quả việt vị: [báo cáo trước duyệt](results/session_3_2_preapproval_20261124.json). Đây là báo cáo lịch sử trước duyệt. Đến 29/11, các mục đã được đối chiếu và duyệt theo yêu cầu người dùng; kết quả sau duyệt nằm ở mục 7. Bảng phủ và kiểm tra cấu trúc riêng không tự xác nhận bản diễn giải chính xác.
