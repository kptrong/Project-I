# Buổi 3.1 — Bắt đầu dữ liệu Điều 12

## Nhóm nhỏ đầu tiên

Chọn nhóm **cản trở sự di chuyển của đối phương khi không có tiếp xúc**, thuộc khoản **12.2**, cùng phiên bản **2026/27** với Điều 11.

Nguồn và bảng vị trí nằm tại [IFAB_LAW12_SOURCE.md](../data/raw/IFAB_LAW12_SOURCE.md). [Tệp đầu vào bài tập](../data/drafts/law12_starter_input.json) đã có nguyên văn được trích từ bản HTML và bản diễn giải tiếng Việt để đối chiếu.

## Cách chia mục và điều kiện cần giữ cùng nhau

Nhóm này được giữ thành **một mục**, mã đề xuất `law12-001`, `law_number` là 12, `section` là `12.2`. Mã nội bộ phân biệt các nhóm trong cùng khoản khi bổ sung tiếp.

| Phần của nhóm | Điều kiện cần giữ khi diễn giải |
|---|---|
| Điều kiện chung | Bóng đang trong cuộc khi cho phạt trực tiếp, gián tiếp hoặc phạt đền |
| Loại lỗi đang xét | Cản trở đối phương và không có tiếp xúc |
| Định nghĩa cản trở | Di chuyển vào đường đi để chắn, chặn, làm chậm hoặc buộc đổi hướng; bóng ở ngoài tầm có thể chơi của cả hai cầu thủ |
| Quyền đối với vị trí | Phân biệt việc đang ở vị trí của mình trên đường đối phương với việc di chuyển vào đường đi của họ |
| Che bóng hợp lệ | Bóng trong tầm có thể chơi; cầu thủ che bóng không dùng cánh tay hoặc thân người để giữ đối phương lại |
| Tì người hợp lệ | Khi bóng trong tầm có thể chơi, cầu thủ che bóng có thể bị đối phương tì người hợp lệ |

Giữ định nghĩa và các điều kiện che bóng trong cùng một mục giúp người đọc đối chiếu được tình huống nào thuộc nhóm cản trở đang xét. Phần có tiếp xúc cần được đối chiếu với khoản 12.1 khi học tiếp.

## Bản diễn giải tiếng Việt đang chờ đối chiếu

Phạt trực tiếp, phạt gián tiếp và phạt đền chỉ được cho đối với lỗi xảy ra khi bóng đang trong cuộc.

Một cầu thủ cản trở sự di chuyển của đối phương mà không có tiếp xúc thì bị xử phạt bằng quả phạt gián tiếp.

Cản trở ở đây là di chuyển vào đường đi của đối phương để chắn, chặn, làm chậm hoặc buộc họ đổi hướng, khi bóng ở ngoài tầm có thể chơi của cả hai cầu thủ.

Mọi cầu thủ đều có quyền đối với vị trí của mình trên sân. Việc đang ở trên đường đi của đối phương cần được phân biệt với việc di chuyển vào đường đi của họ.

Cầu thủ được phép che bóng bằng cách đứng giữa đối phương và bóng nếu bóng ở trong tầm có thể chơi và cầu thủ không dùng cánh tay hoặc thân người để giữ đối phương lại. Khi bóng ở trong tầm có thể chơi, cầu thủ đó có thể bị đối phương tì người hợp lệ.

Đối chiếu từng câu trên với sáu đoạn đã chỉ rõ trong hồ sơ nguồn. Đặc biệt kiểm tra các cụm “không có tiếp xúc”, “ngoài tầm có thể chơi”, “trong tầm có thể chơi” và điều kiện dùng tay/thân người khi che bóng. Bản diễn giải được lưu trong `draft_vi` của đầu vào, có thể sửa sau khi bạn kiểm tra.

## Bài tập ánh xạ sang dict

Mở [law12_draft_exercise.py](../law12_draft_exercise.py) và hoàn thành `to_rule_record(source_item)` tại TODO.

Đầu vào có cấu trúc sau.

| Khóa đầu vào | Ý nghĩa |
|---|---|
| `proposed_id` | Mã đề xuất cho mục mới |
| `law` | Số điều luật |
| `clause` | Số khoản chính thức |
| `heading_vi` | Tiêu đề tiếng Việt |
| `english_text` | Nguyên văn tiếng Anh kèm ngữ cảnh đã lấy từ nguồn |
| `draft_vi` | Bản diễn giải tiếng Việt đang chờ đối chiếu |
| `reference` | Dict chứa `url` và `edition` |

Bạn tự tạo dict đầu ra với đủ 9 khóa đã thống nhất ở bước 2, gồm `id`, `law_number`, `section`, `title`, `original_text`, `explanation_vi`, `source_url`, `edition`, `review_status`. Lấy giá trị từ đầu vào và đặt trạng thái của mục mới là `draft`. Gợi ý truy cập thông tin lồng bằng `source_item["reference"]["edition"]`.

## Chạy sau khi viết xong

Trong PowerShell tại thư mục dự án:

```powershell
conda activate ml_env
python law12_draft_exercise.py
```

Khung gọi lại `validate_data()` trên danh sách ghép thử gồm dữ liệu hiện có và mục mới. Nếu đạt cấu trúc và mục mới là `draft`, chương trình ghi bản thử tại `data/drafts/rules_law12_preview.json` và in các mã sau khi lọc `approved`. Mỗi lần chạy thành công cập nhật lại tệp preview này.

Dùng tiếp công cụ kiểm tra dòng lệnh đã có trên bản thử:

```powershell
python src/validate_data.py data/drafts/rules_law12_preview.json
```

## Sau khi bạn gửi code

Sẽ đối chiếu việc ánh xạ từng trường, chạy kiểm tra cấu trúc trên bản ghép thử, kiểm tra ID mới với các ID Điều 11, kiểm tra phiên bản và luồng lọc mục `draft` trước khi chuẩn bị văn bản/khởi tạo tìm kiếm. Nếu gặp lỗi, vị trí và nguyên nhân sẽ được giải thích để bạn sửa.

Bạn tự đối chiếu bản diễn giải với nguồn rồi xác nhận những mục đủ điều kiện duyệt. Việc chuyển `approved` chỉ áp dụng cho các mục bạn xác nhận. Sau đó áp dụng cùng quy trình cho từng nhóm tiếp theo của Điều 12.

Khi mở rộng, giữ `section` theo khoản IFAB, cấp `id` mới cho mỗi nhóm, giữ định nghĩa với điều kiện/ngoại lệ đi kèm, ghi đúng nguồn và phiên bản 2026/27. Dùng lại kiểm tra cấu trúc và bộ lọc `approved` sau mỗi nhóm.
