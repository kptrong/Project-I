# Buổi 3.4 — Chốt bước 1: phương án chia

Ngày chọn: 30/11/2026. Người dùng yêu cầu trợ lý giúp hoàn thành bước 1; trợ lý chọn phương án dưới đây trong phạm vi được giao. Đây không phải ghi nhận người dùng đã tự xác nhận từng nhãn hoặc đã tự khai lịch sử điều chỉnh.

## Phương án đã chọn

- Giữ nguyên **80 câu** và toàn bộ ID, nội dung, nhãn, trạng thái hiện có.
- Mục tiêu **40 phát triển / 40 kiểm tra cuối kỳ**, bảo toàn group_id.
- Đưa **35 câu thuộc 33 nhóm có lịch sử đã biết** vào phát triển. Bao gồm câu từng chạy/xem, câu sửa từ nguồn đã chạy và biến thể; các nhóm thực sự dùng điều chỉnh được xác định thêm sau này cũng phải vào phát triển.
- Thêm năm nhóm tương ứng EV020, EV038, EV041, EV057, EV073 vào phát triển để có thêm câu thiếu thông tin, ngoài phạm vi và kiến thức Điều 13–14.
- Giữ các nhóm còn lại cho kiểm tra cuối kỳ theo phương án. **Chưa tạo hai tập**, chưa điền ba TODO, chưa chạy tìm kiếm.

30 phát triển/50 kiểm tra không chứa đủ 35 câu bắt buộc theo chính sách lịch sử đã chọn. Phương án 40/40 không phải cắt năm câu khỏi nhóm đã dùng để ép đạt 30.

## Dự báo theo phương án, chưa phải kết quả chia

| Nhóm | Phát triển dự kiến | Kiểm tra dự kiến |
|---|---:|---:|
| knowledge | 15 | 5 |
| application | 12 | 13 |
| exception | 10 | 5 |
| insufficient_information | 2 | 10 |
| out_of_scope | 1 | 7 |
| **Tổng** | **40** | **40** |

| Phạm vi theo mã căn cứ | Phát triển dự kiến | Kiểm tra dự kiến |
|---|---:|---:|
| Điều 11 | 17 | 1 |
| Điều 12 | 16 | 4 |
| Điều 13 | 3 | 14 |
| Điều 14 | 3 | 14 |
| Ngoài phạm vi | 1 | 7 |

Dự báo chỉ kiểm tra tính khả thi của quy tắc đã ghi trong kế hoạch. Sau khi người dùng viết code, phải chạy các kiểm tra mất/lặp câu, trùng nhóm và thống kê bản chia thật; không lấy bảng trên thay cho kết quả kiểm tra code.

## Giới hạn đã ghi nhận

Tập kiểm tra theo phương án này chỉ có một câu clarify về Điều 11, **không có answer Điều 11 mới**. Vì vậy kết quả Hit@3 của các câu answer cuối kỳ chưa thể đại diện cho tìm kiếm Điều 11 trên tình huống mới. Không đổi tên câu cũ hoặc chỉ diễn đạt lại để gọi là câu kiểm tra mới. Nếu muốn bổ sung tình huống độc lập Điều 11 về sau, phải duyệt và tính lại kế hoạch trước khi lưu hai tập.

Lịch sử used_for_tuning vẫn chưa xác minh; giữ null trong hồ sơ gốc. Cách xử lý hiện tại là đưa tất cả nhóm đã từng chạy/xem theo ghi chép vào phát triển, không cần tự suy câu nào chắc chắn chưa dùng điều chỉnh. Nếu người dùng chỉ ra nhóm khác từng dùng, bổ sung và rà lại số lượng trước khi lưu.

## Thay đổi trong kế hoạch

- `policy_selection` ghi phương án được trợ lý chọn theo yêu cầu giúp hoàn thành bước 1; có ghi rõ người dùng chưa nói trực tiếp con số 40/40.
- `user_confirmation.split_policy = true` ghi nhận quyền chốt phương án đã giao; căn cứ và phương thức chọn được lưu cạnh đó.
- Tại thời điểm chốt bước 1, `user_confirmation.question_ids` và `group_ids` còn rỗng. Cập nhật sau đó: [bước 2 đã chốt theo yêu cầu người dùng giao trợ lý thực hiện](SESSION_3_4_LABEL_REVIEW.md), ghi đủ 80 ID và 77 nhóm kèm nguồn ủy quyền; ba hàm bước 3 sau đó đã được trợ lý hoàn thiện và vượt 13 kiểm tra, bước 4 sau đó đã lưu và kiểm tra bộ tệp v1.
- Trường `proposed_targets` được giữ tên để tương thích với khung bài tập, nhưng trạng thái quyết định hiện là `policy_selection.status = selected`.

[Kế hoạch máy đọc được](../data/evaluation/split_plan.json) · [Báo cáo bước 1](results/session_3_4_policy_20261130.json).

## Việc tiếp theo

Bước 2 đã hoàn thành theo ủy quyền; xem [bảng nhãn và ý đáp án](SESSION_3_4_REVIEW.md). Bước 3 đã hoàn thiện ba hàm trong split_questions_exercise.py và chạy kiểm tra. Bước 4 đã lưu/kiểm tra bản chia; bước 5 đã chạy riêng phát triển với kết quả trong [bản chốt buổi 3.4](SESSION_3_4_COMPLETION.md); tập kiểm tra cuối kỳ dành cho tuần 7.
