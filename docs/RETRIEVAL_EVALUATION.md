# Tuần 2, buổi 4 — Đánh giá tìm kiếm Điều 11

## Điền khoản kỳ vọng trước khi chạy

Bảng dưới là bộ 15 câu hỏi đề xuất, gồm 5 câu trực tiếp, 5 câu diễn đạt lại và 5 câu về ngoại lệ hoặc điều kiện đặc biệt. Các câu được soạn từ dữ liệu Điều 11 phiên bản 2026/27 đã duyệt trong `data/processed/rules.json`.

Theo yêu cầu điền giúp của người dùng, trợ lý đã đối chiếu nội dung các mục đã duyệt và điền **một khoản kỳ vọng** cho mỗi câu vào ngày 15/11/2026. Các nhãn dưới đây đang chờ người dùng xem lại và xác nhận. Đọc bản diễn giải và nguyên văn của các mục đã duyệt để đối chiếu; nếu câu hỏi còn mơ hồ, sửa câu trước khi xác nhận bộ câu hỏi.

Chương trình đọc trực tiếp bảng này. Giữ bốn cột và mã Q01–Q15; sửa nội dung câu hỏi và ô khoản kỳ vọng ngay trong bảng. Sau khi điền đủ và đối chiếu, lưu tệp rồi báo đã xác nhận bộ câu hỏi trước khi chạy đánh giá. Lưu lại các nhãn đã xác nhận khi phân tích kết quả để so sánh được các lần chạy.

| ID | Nhóm | Câu hỏi | Khoản kỳ vọng |
|---|---|---|---|
| Q01 | Trực tiếp | Những điều kiện nào xác định một cầu thủ đang ở vị trí việt vị? | 11.1 |
| Q02 | Trực tiếp | Thời điểm nào được dùng để xác định vị trí việt vị khi đồng đội chạm bóng? | 11.2 |
| Q03 | Trực tiếp | Chủ động chơi bóng được xác định dựa trên những dấu hiệu nào? | 11.2 |
| Q04 | Trực tiếp | Lỗi việt vị bị xử phạt bằng quả phạt nào và tại vị trí nào? | 11.4 |
| Q05 | Trực tiếp | Những trường hợp nhận bóng trực tiếp nào được miễn phạt việt vị? | 11.3 |
| Q06 | Diễn đạt lại | Nếu tôi ngang hàng với cầu thủ đối phương thứ hai tính từ cuối sân thì vị trí của tôi được xét ra sao? | 11.1 |
| Q07 | Diễn đạt lại | Chỉ có cánh tay nhô về phía khung thành thì phần đó có được tính để bắt việt vị không? | 11.1 |
| Q08 | Diễn đạt lại | Tôi đứng ở vị trí việt vị, không chạm bóng nhưng chắn tầm nhìn thủ môn thì có thể bị thổi phạt không? | 11.2 |
| Q09 | Diễn đạt lại | Đối phương đã kiểm soát bóng rồi chuyền hỏng cho tôi khi tôi đứng ở vị trí việt vị thì có bị phạt không? | 11.2 |
| Q10 | Diễn đạt lại | Một hậu vệ tự bước ra ngoài đường biên khi chưa được trọng tài cho phép thì còn được tính khi xét việt vị không? | 11.4 |
| Q11 | Ngoại lệ | Đang ở vị trí việt vị mà nhận bóng trực tiếp từ một quả ném biên thì có bị phạt không? | 11.3 |
| Q12 | Ngoại lệ | Nhận bóng trực tiếp từ quả phạt góc có bị xử phạt việt vị không? | 11.3 |
| Q13 | Ngoại lệ | Tôi nhận bóng trực tiếp từ quả phát bóng từ cầu môn khi đứng ở vị trí việt vị thì xử lý thế nào? | 11.3 |
| Q14 | Ngoại lệ | Thủ môn ném bóng cho đồng đội thì xét vị trí việt vị ở lần tiếp xúc đầu hay lần tiếp xúc cuối? | 11.2 |
| Q15 | Ngoại lệ | Cầu thủ tấn công đứng yên giữa hai cột dọc và trong cầu môn khi bóng vào lưới thì bàn thắng được xét thế nào? | 11.4 |

Căn cứ đối chiếu nhãn nằm trong các mục đã duyệt sau đây.

| Khoản | Các câu | Nội dung dùng để đối chiếu |
|---|---|---|
| 11.1 | Q01, Q06, Q07 | Điều kiện vị trí, ngang hàng và bộ phận cơ thể được xét |
| 11.2 | Q02, Q03, Q08, Q09, Q14 | Thời điểm xét, chủ động chơi bóng, can thiệp đối phương và mốc tiếp xúc khi thủ môn ném bóng |
| 11.3 | Q05, Q11, Q12, Q13 | Nhận bóng trực tiếp từ phát bóng cầu môn, ném biên hoặc phạt góc |
| 11.4 | Q04, Q10, Q15 | Xử phạt, cầu thủ phòng ngự ngoài sân và cầu thủ tấn công đứng trong cầu môn |

## Cách tính Hit@3

Mỗi câu đạt khi khoản kỳ vọng xuất hiện trong tối đa ba kết quả đầu. Mỗi câu đóng góp nhiều nhất một lần tìm thấy.

```text
Hit@3 = số câu tìm thấy khoản kỳ vọng trong top 3 / tổng số câu đánh giá
```

Ví dụ minh họa có 12 câu đạt trong 15 câu thì Hit@3 bằng 0.8, tức 80%. Chương trình sẽ tính tỷ lệ từ kết quả chạy thực tế sau khi bạn hoàn thành bài tập và xác nhận các nhãn.

Bộ dữ liệu hiện có 4 khoản. Cột khoản đứng đầu và thứ tự trong top 3 giúp bạn quan sát độ chính xác của thứ hạng bên cạnh Hit@3.

## Hai phần tự viết trong evaluate_retrieval.py

- `has_expected_section(results, expected_section)` kiểm tra khoản kỳ vọng trong tối đa ba dict kết quả. Đầu ra là `True` hoặc `False`.
- `summarize_hits(rows)` đếm các dòng có `hit` bằng `True`, tính tỷ lệ và trả dict gồm `total`, `hits`, `hit_at_3`. Tỷ lệ dùng thang 0–1; phần xuất báo cáo sẽ định dạng thành phần trăm.

Mỗi TODO có đầu vào, đầu ra và gợi ý trong mã. Khi tự viết xong, bỏ dòng `raise NotImplementedError(...)` tương ứng và gửi code để được góp ý.

## Ba trường hợp sẽ kiểm tra sau khi bạn báo hoàn thành

Các danh sách dưới đây chỉ mô phỏng trường `section` để kiểm tra cách tính.

| Trường hợp | Khoản kỳ vọng | Kết quả trả về theo thứ tự | Mong đợi |
|---|---|---|---|
| Khoản đúng đứng đầu | 11.3 | 11.3, 11.1, 11.2 | True |
| Khoản đúng đứng thứ hai | 11.3 | 11.1, 11.3, 11.4 | True |
| Danh sách rỗng | 11.3 | [] | False |

Nếu chỉ đánh giá ba trường hợp mô phỏng này, số câu đạt mong đợi là 2 trong 3. Đây là kỳ vọng để kiểm tra cách viết code với ba đầu vào mô phỏng.

## Chạy sau khi xác nhận bộ câu hỏi và hoàn thành TODO

Tại thư mục gốc dự án, kích hoạt `ml_env` và chạy chương trình đánh giá.

```powershell
conda activate ml_env
python evaluate_retrieval.py
```

Nếu bảng còn ô khoản kỳ vọng trống, chương trình sẽ liệt kê các mã cần điền và dừng trước khi gọi tìm kiếm. Nếu TODO còn nguyên, chương trình báo bài tập chưa hoàn thành.

Khi hoàn thành, chương trình tạo báo cáo Markdown theo thời gian chạy trong `docs/results/`. Mỗi dòng có mã/câu hỏi, khoản kỳ vọng, khoản đứng đầu, top 3 kèm mã/điểm/URL và kết quả đạt hoặc chưa đạt. Báo cáo cũng lưu tỷ lệ tổng hợp và mã băm của dữ liệu/câu hỏi để truy lại lần chạy.

Tùy chọn `--output` nhận đường dẫn của tệp kết quả mới.

```powershell
python evaluate_retrieval.py --output docs/results/law11_run_01.md
```

Sau khi có kết quả thật, chọn một câu chưa đạt hoặc có khoản kỳ vọng đứng sau vị trí đầu. Cùng đối chiếu từ ngữ trong câu hỏi, `search_text` của khoản kỳ vọng và đoạn được xếp trên nó, rồi ghi nhận hướng cải thiện. Bộ câu hỏi và bảng kết quả của lần chạy được giữ làm mốc so sánh cho lần sau.
