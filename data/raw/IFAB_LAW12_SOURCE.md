# Nguồn Điều 12 cho buổi 3.1

| Thuộc tính | Giá trị |
|---|---|
| Tổ chức phát hành | The IFAB |
| Bộ tài liệu | Laws of the Game |
| Tên trang | Law 12 — Fouls and Misconduct |
| Phiên bản được chọn | **2026/27** |
| Ngôn ngữ nguồn | Tiếng Anh |
| Ngày thu thập | 18/11/2026, múi giờ Asia/Bangkok |
| URL tải và URL cuối | https://www.theifab.com/laws/latest/fouls-and-misconduct/ |
| Kết quả tải | HTTP 200 |
| Bản HTML gốc | [ifab_law12_source_2026-11-18.html](ifab_law12_source_2026-11-18.html) |
| Phản hồi HTTP | [ifab_law12_source_2026-11-18.http.txt](ifab_law12_source_2026-11-18.http.txt) |
| Kích thước | 652632 byte |
| SHA-256 HTML | `bd581ecbc1945566fab73b8fe45d20f443cc115f9c8280c2ea380750e78d06ad` |

Đã xác minh nút phiên bản đang chọn trong HTML là `2026/27`. Cả bốn mục hiện có trong `rules.json` cũng dùng chuỗi phiên bản `2026/27`. Bản lưu này là mốc đối chiếu khi URL `latest` thay đổi nội dung.

## Phần được chọn để bắt đầu

Nhóm được chọn nằm trong khoản **12.2**, dưới tiêu đề phụ **Impeding the progress of an opponent without contact**. Tiêu đề phụ trong nguồn thuộc cùng khoản 12.2. Mã `law12-001` là mã nội bộ đề xuất cho nhóm này.

Đường dẫn trỏ đến đúng khối khoản là [khoản 12.2](https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick). Mã `indirect-free-kick` đã được đối chiếu với thẻ `article` trong bản HTML.

| Vị trí trong HTML đã lưu | Nội dung được lấy làm ngữ cảnh |
|---|---|
| Dòng 652, `article#introduction` | Điều kiện chung về bóng trong cuộc khi cho phạt trực tiếp, gián tiếp hoặc phạt đền |
| Dòng 731, `article#indirect-free-kick` | Câu dẫn quy định phạt gián tiếp |
| Dòng 734 | Gạch đầu dòng về cản trở đối phương khi không có tiếp xúc |
| Dòng 752 | Tiêu đề phụ của nhóm được chọn |
| Dòng 753–755 | Định nghĩa cản trở, quyền đối với vị trí, điều kiện che bóng và tì người hợp lệ |

Phần `english_text` trong đầu vào bài tập ghép nguyên văn **sáu đoạn** ở các vị trí 652, 731, 734, 753, 754, 755 để nhóm có đủ ngữ cảnh. Các đoạn ở nhiều vị trí được nối bằng xuống dòng, gạch đầu dòng được trình bày bằng dấu `-`. Câu chữ và dấu câu của từng đoạn được lấy trực tiếp từ HTML.

Khi đối chiếu, dùng Ctrl+F tìm `id="indirect-free-kick"`, rồi tìm tiêu đề phụ nêu trên. Đọc cả phần Introduction để kiểm tra điều kiện bóng trong cuộc. Trong khoản 12.1, gạch đầu dòng về cản trở có tiếp xúc là vị trí liên quan để tiếp tục học khi mở rộng nhóm dữ liệu.

## Trạng thái nội dung

Nguồn, phiên bản và vị trí đã được kiểm tra. Bản diễn giải tiếng Việt được chuẩn bị cho người dùng tự đối chiếu trong [đầu vào bài tập](../drafts/law12_starter_input.json). Trạng thái của mục mới khi ánh xạ là `draft`; việc duyệt nội dung được ghi nhận sau khi người dùng xác nhận.
