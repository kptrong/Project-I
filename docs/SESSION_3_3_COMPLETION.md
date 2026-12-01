# Chốt buổi 3.3 — Bộ câu hỏi đánh giá Điều 11–14

Ngày hoàn thành: **30/11/2026**. Căn cứ dữ liệu luật: **IFAB 2026/27**.

Theo checklist người dùng chốt sau đó, điều kiện hoàn thành là **bản nháp đầy đủ và công cụ kiểm tra chạy được**; câu còn draft có thể duyệt tiếp ở 3.4. Không cần mọi câu approved mới kết thúc buổi. Bộ hiện tại đã approved theo các yêu cầu trước và được giữ nguyên. [Checklist kiểm tra trực tiếp](SESSION_3_3_CHECKLIST.md) tách rõ sáu tiêu chí kỹ thuật đã đạt với khả năng người học tự giải thích chưa được đánh giá trực tiếp.

Buổi 3.3 đã hoàn thành các đầu ra soạn câu hỏi, kiểm tra cấu trúc/tham chiếu, đối chiếu nội dung, lưu nhóm tình huống, ghi lịch sử có thể xác minh và thống kê. Chưa chia tập hoặc đánh giá chất lượng tìm kiếm.

## Các đầu ra đã có

| Đầu ra | Kết quả |
|---|---|
| Bộ câu hỏi tám trường | 80 câu trong questions_draft.json |
| Trạng thái nội dung | 80 approved, 0 draft; trợ lý đối chiếu theo yêu cầu người dùng |
| Ba câu đầu ngoài ví dụ | EV002–EV004 đã soạn và đối chiếu |
| Căn cứ | Mã luật thuộc tập approved bản 2026/27; ngoài phạm vi không gắn mã luật |
| Dữ kiện thiếu | 12 câu clarify ghi dữ kiện cần hỏi theo nhánh |
| Ngoài phạm vi | 8 câu ghi cách phản hồi giới hạn hỗ trợ |
| Nhóm tình huống | 77 group_id; ba cặp diễn đạt lại giữ chung nhóm |
| Câu dùng lại | Truy được đủ 30 câu cũ và các câu từ buổi 3.2 |
| Code kiểm tra | Ba hàm phát hiện ID trùng, mã luật không hợp lệ, answer thiếu căn cứ/ý đáp án |
| Kiểm tra | Lệnh kiểm tra đầy đủ chạy lại thành công, mã thoát 0; có bằng chứng 10 kiểm tra tự động đạt trên mã validator giữ nguyên |
| Đối chiếu nội dung | Báo cáo từng câu, bảy câu sửa trước duyệt và các trường trước/sau đã lưu |

## Thống kê cuối buổi

| Nhóm | Số câu |
|---|---:|
| knowledge | 20 |
| application | 25 |
| exception | 15 |
| insufficient_information | 12 |
| out_of_scope | 8 |
| **Tổng** | **80** |

| Phạm vi theo ID căn cứ | Số câu |
|---|---:|
| Điều 11 | 18 |
| Điều 12 | 20 |
| Điều 13 | 17 |
| Điều 14 | 17 |
| Ngoài phạm vi, không gắn ID | 8 |

Có 60 answer, 12 clarify, 8 out_of_scope. Các hành vi kỳ vọng này là nhãn đánh giá; không có nghĩa ứng dụng TF-IDF hiện đã hỏi lại hoặc xử lý ngoài phạm vi. Độ phủ chưa có câu riêng cho mọi mục luật; danh sách khoảng trống được giữ trong bảng theo dõi.

## Chốt cách ghi lịch sử, giữ phần chưa biết

Đã rà soát nhật ký, các báo cáo và Git:

- `git diff 2b7cac9 -- src/tfidf_search.py src/text_preparation.py` không có khác biệt so với mốc kết thúc tuần 2. Bằng chứng này chỉ giới hạn ở hai tệp đó.
- Báo cáo năm câu buổi 3.2 ghi rõ không chỉnh thuật toán, câu hỏi hoặc nhãn trong lượt đo.
- Có **32 câu nguyên dạng hiện tại** đã từng được đánh giá. EV061 sửa từ câu S03 đã chạy nên chỉ đánh dấu nguồn đã chạy; không ghi câu đã sửa là nguyên dạng đã được đánh giá.
- Giữ **35 development_candidate**, tính cả nguồn đã xem và các biến thể cùng nhóm. Đây là cờ để xem xét ở buổi sau, chưa phải gán tập.
- `used_for_tuning` vẫn `null`: chưa có bằng chứng đủ xác nhận từng câu/nhóm đã dùng điều chỉnh hệ thống hay chưa. Không tự chuyển thành `false` vì không thấy ghi chép.

Việc theo dõi lịch sử của buổi 3.3 đã được thực hiện với trạng thái chưa biết được ghi rõ. **Thông tin chưa xác minh được ghi rõ và bàn tiếp ở buổi 3.4.** Trước khi tuyên bố một tập là kiểm thử chưa từng xem, cần xác nhận lịch sử và xem lại cả nhóm liên quan.

## Tệp bàn giao

- [Bộ 80 câu](../data/evaluation/questions_draft.json). Giữ tên tệp để ổn định đường dẫn; trạng thái nằm trong từng review_status.
- [Hồ sơ nguồn gốc, nhóm và lịch sử](../data/evaluation/question_review_manifest.json).
- [Bộ kiểm tra](../src/validate_questions.py) và [10 kiểm tra tự động](../tests/test_validate_questions.py).
- [Bảng theo dõi 80 câu và khoảng trống độ phủ](QUESTION_SET_REVIEW.md).
- [Báo cáo đối chiếu nội dung](results/session_3_3_content_review_20261130.md).
- [Bản chốt và kết quả kiểm tra cuối](results/session_3_3_completion_20261130.json).

## Lệnh tự chạy trên Windows

```powershell
cd D:\football-rules-chatbot
conda activate ml_env
python -m src.validate_questions data/evaluation/questions_draft.json
python -m src.validate_questions data/evaluation/questions_draft.json --summary-only
python -m unittest discover -s tests -p test_validate_questions.py -v
```

Lệnh đầu kiểm tra đầy đủ cấu trúc/tham chiếu; lệnh thứ hai chỉ thống kê. Công cụ không tự duyệt nội dung hoặc chấm chất lượng đáp án. Tập câu hỏi rỗng có thể không có lỗi cấu trúc nhưng không đáp ứng đầu ra 80 câu của buổi học.

Buổi tiếp theo là **3.4**: xem lại lịch sử sử dụng và nhóm tình huống để chuẩn bị chia tập. Không chạy evaluate_retrieval.py trên định dạng mới trước khi làm rõ cách chuyển nhãn và hành vi cần chấm.
