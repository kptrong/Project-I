# Checklist cuối buổi 3.3 theo tiêu chí người dùng

Ngày kiểm tra: 30/11/2026.

Tiêu chí hoàn thành: **có bản nháp đầy đủ và công cụ kiểm tra chạy được**. Câu còn draft có thể tiếp tục đối chiếu/duyệt ở buổi 3.4. Không yêu cầu mọi câu phải approved mới hoàn thành buổi 3.3. Bộ hiện tại đã được duyệt theo các yêu cầu trước, nên giữ nguyên 80 approved; không đổi trạng thái trong lượt kiểm tra này.

- [x] Có khoảng 80 câu, bao phủ Điều 11–14 và đủ năm nhóm: hiện có 80 câu; 20 kiến thức, 25 áp dụng, 15 ngoại lệ, 12 thiếu thông tin, 8 ngoài phạm vi. Phạm vi 18/20/17/17 câu Điều 11/12/13/14 và 8 ngoài phạm vi.
- [x] Các câu trả lời được có expected_ids và ý đáp án: đủ 60 câu answer có cả hai danh sách, mã luật thuộc dữ liệu đã duyệt.
- [x] Câu thiếu thông tin ghi dữ kiện cần hỏi: đủ 12 clarify có các ý hỏi thêm theo nhánh; không tự chốt kết quả khi dữ kiện còn thiếu.
- [x] Các câu diễn đạt lại cùng tình huống được gom group_id: EV001/EV019, EV002/EV050, EV003/EV037. Tổng 77 nhóm.
- [x] Các câu tuần 2 được đánh dấu để cân nhắc tập phát triển: đủ Q01–Q15 được ánh xạ sang EV và có development_candidate=true; chưa chia tập. Cờ này không tự khẳng định đã dùng để tinh chỉnh.
- [x] Công cụ phát hiện ID câu trùng và ID luật không tồn tại: đã thử trực tiếp bản sao dữ liệu có hai lỗi này, báo đúng ID và vị trí cần tìm.
- [ ] Người học tự giải thích được cách chọn mã cho ít nhất ba câu: **chưa đánh giá trực tiếp** vì chưa có phần người dùng tự trình bày. Ba ví dụ dưới giúp tự kiểm tra; kết quả chạy chương trình không chứng minh người học đã hiểu.

Theo tiêu chí về đầu ra dữ liệu/công cụ ở trên, buổi 3.3 đã hoàn thành. Ô tự giải thích là phần kiểm tra việc học, cần người dùng tự đối chiếu khả năng của mình.

## Ba ví dụ chọn căn cứ để tự giải thích lại

| Câu | Mã chọn | Vì sao chọn |
|---|---|---|
| EV002 | law13-003, khoản 13.1 | Mục có ba nhánh bóng vào cầu môn. Câu hỏi khớp đúng nhánh phạt gián tiếp đi thẳng vào cầu môn đối phương: không công nhận bàn, cho phát bóng cầu môn. |
| EV003 | law12-002, khoản 12.1 | Mục quy định lỗi có tiếp xúc và ba mức độ. Dữ kiện bóng trong cuộc, xoạc trúng chân, liều lĩnh khớp phạt trực tiếp và thẻ vàng; giữa sân loại nhánh phạt đền. |
| EV004 | law14-021, khoản 14.3, có ngữ cảnh 14.2 | Mục giữ nhánh vô tình/cố ý hai chạm, kết quả có bàn/không bàn, ngoại lệ thủ môn cùng vi phạm và lỗi dùng tay. Vì câu hỏi chưa phân biệt các nhánh, cần hỏi thêm thay vì chọn ngay đá lại hoặc phạt gián tiếp. |

Cách tự kiểm tra: với mỗi câu, nói lại dữ kiện quyết định, tìm câu/nhánh tương ứng trong original_text của rules.json, rồi giải thích vì sao các mục có cùng số khoản nhưng khác nội dung không tự được chấp nhận.

## Kết quả thử dữ liệu lỗi

```text
Câu 2 (id='EV001'): mã câu hỏi trùng; đã xuất hiện ở câu 1.
Câu 'EV001': expected_ids chứa mã luật 'law99-999' không có trong tập luật đã duyệt.
```

Hai lỗi được tạo trên bản sao trong bộ nhớ; bộ 80 câu thật giữ nguyên và chạy kiểm tra đầy đủ thành công, mã thoát 0. [Bằng chứng kiểm tra](results/session_3_3_user_checklist_20261130.json).

```powershell
conda activate ml_env
python -m src.validate_questions data/evaluation/questions_draft.json
```

Chưa chia tập hoặc chạy đánh giá chất lượng tìm kiếm. Lịch sử used_for_tuning chưa xác minh được giữ để bàn ở buổi 3.4, không phải yêu cầu bổ sung để kết thúc buổi 3.3 theo tiêu chí người dùng vừa chốt.
