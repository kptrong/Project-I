# Kiểm tra checklist kết thúc buổi 3.4

Ngày: 30/11/2026. Kiểm tra trực tiếp bằng Conda ml_env trên bộ tệp session_3_4_v1. Không chạy lại tìm kiếm trong lượt này.

| Mục | Kết quả | Bằng chứng |
|---|---|---|
| Hai tập riêng, nhãn/đáp án đã đối chiếu | Đạt | development.json và test_final.json; đủ 80 câu được trợ lý đối chiếu và chốt theo yêu cầu người dùng. Không ghi như người dùng đã tự đọc từng câu. |
| Mỗi câu vào đúng một tập; ghi số chờ duyệt | Đạt | Đủ 80 ID đúng một lần; phát triển 40 approved/0 draft, kiểm tra 40 approved/0 draft. |
| Không trùng ID hoặc group_id | Đạt | Giao hai loại mã đều rỗng; có 38 nhóm phát triển và 39 nhóm kiểm tra. |
| Câu đã dùng và biến thể cùng nhóm vào phát triển | Đạt theo hồ sơ đã biết; lịch sử cá nhân chưa xác minh hết | Đủ 33 nhóm/35 câu đã biết ở phát triển, không có nhóm bắt buộc trong kiểm tra. used_for_tuning còn null ở 80 dòng metadata, không tự đổi thành false. |
| Có thống kê loại và Điều 11–14 | Đạt | Bảng bên dưới khớp manifest và các tệp đã lưu. |
| Thử nhóm ở cả hai tập, công cụ phát hiện | Đạt | Chuyển EV019 sang bản sao tập kiểm tra, EV001 vẫn phát triển. Không trùng ID nhưng check_disjoint báo đúng nhóm; audit_split cũng từ chối. |
| Người học tự giải thích được cách chia và giữ tập cuối kỳ | Chưa đánh giá trực tiếp | Có giải thích và ví dụ bên dưới; chưa có phần trình bày của người học để đánh dấu đã hiểu. |

## Thống kê từ bản lưu

| Loại câu | Phát triển | Kiểm tra |
|---|---:|---:|
| knowledge | 15 | 5 |
| application | 12 | 13 |
| exception | 10 | 5 |
| insufficient_information | 2 | 10 |
| out_of_scope | 1 | 7 |
| Tổng | 40 | 40 |

| Phạm vi theo mã căn cứ | Phát triển | Kiểm tra |
|---|---:|---:|
| Điều 11 | 17 | 1 |
| Điều 12 | 16 | 4 |
| Điều 13 | 3 | 14 |
| Điều 14 | 3 | 14 |
| Ngoài phạm vi, không có ID luật | 1 | 7 |

Các câu ngoài phạm vi không bị coi là lỗi thiếu mã luật. Điều 11 trong tập kiểm tra chỉ có clarify, chưa có answer mới để đo tìm kiếm. Phân bố đủ bốn điều không đồng nghĩa đủ mọi loại câu trong từng điều.

## Phép thử trùng nhóm trên dữ liệu thật, trong bộ nhớ

Tạo bản sao hai tập, chuyển riêng EV019 từ phát triển sang kiểm tra. EV001 và EV019 có ID khác nhau, cùng nhóm law11_direct_throw_in. Bản sao vẫn có đủ 80 câu đúng một lần; kiểm tra chỉ dựa vào ID sẽ bỏ sót việc một tình huống bị chia sang hai bên.

Thông báo thực tế từ check_disjoint:

```text
group_id law11_direct_throw_in xuất hiện ở cả hai tập.
```

audit_split cũng từ chối vì trùng nhóm, nhóm bắt buộc lọt vào kiểm tra và kích thước bản sao thành 39/41. Tất cả thao tác thử chỉ ở bộ nhớ; mã băm bộ gốc, luật, lịch sử, kế hoạch và bốn tệp chia không đổi. Kiểm tra lại bản lưu thật bằng verify_bundle thành công.

## Giải thích để tự kiểm tra việc học

**Chia theo nhóm:** EV001 và EV019 cùng hỏi ngoại lệ nhận trực tiếp từ ném biên, chỉ đổi cách diễn đạt. Để một câu ở phát triển và câu còn lại ở kiểm tra có thể làm kết quả kiểm tra cao vì hệ thống đã được điều chỉnh dựa trên chính tình huống đó. Vì vậy phải đưa cả nhóm về một phía, dù ID khác nhau.

**Giữ tập cuối kỳ đến tuần 7:** dùng tập phát triển để xem lỗi và thử cải thiện. Sau khi chốt hệ thống, tập cuối kỳ cung cấp lần đo riêng. Nếu liên tục xem kết quả cuối kỳ rồi sửa hệ thống theo các câu đó, tập này sẽ dần bị dùng như tập phát triển và khó phản ánh khả năng tổng quát hóa. Giữ đến tuần 7 là quy ước của kế hoạch dự án, cùng với yêu cầu không dùng kết quả của tập đó để điều chỉnh trước lượt đo cuối kỳ.

Bạn có thể tự giải thích bằng hai câu hỏi: Vì sao EV001 và EV019 không được tách? Nếu EV008 tìm sai, nên xem và điều chỉnh trên tập nào? Đây là gợi ý học, chưa phải ghi nhận bạn đã trả lời đúng.

## Kết luận theo bằng chứng

Các đầu ra kỹ thuật của buổi 3.4 đã có và vượt kiểm tra, gồm phép thử lỗi trùng nhóm. Không mở lại đánh giá cuối kỳ hoặc sửa bộ tệp đã cố định. Giữ riêng hai phần chưa xác minh: toàn bộ lịch sử điều chỉnh cá nhân và khả năng tự giải thích của người học; không tự tích hoàn tất hai phần đó.

[Báo cáo máy đọc được](results/session_3_4_user_checklist_20261130.json). [Kết quả phát triển và bản chốt](SESSION_3_4_COMPLETION.md).
