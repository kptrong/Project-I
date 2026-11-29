# Nguồn Điều 12 cho buổi 3.1

## Duyệt lại hai mục ngày 20/11/2026

Theo yêu cầu người dùng giao trợ lý tự đối chiếu, đã kiểm tra lại `law12-016`, `law12-017` với [khoản 12.4](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action), [trang thay đổi luật](https://www.theifab.com/law-changes/latest/) và bản HTML đã lưu. Nguyên văn và ghi chú IFAB khớp nguồn, bản diễn giải giữ các điều kiện hiện hành và giải thích rõ phần đã gạch bỏ. Hai mục được duyệt lại thành `approved`. Các phần dưới ghi lịch sử trước thời điểm duyệt lại này.

## Đối chiếu lại trang thay đổi luật ngày 20/11/2026

Đã mở [trang thay đổi luật chính thức IFAB 2026/27](https://www.theifab.com/law-changes/latest/) và kiểm tra nhóm sửa khoản 12.4. Trong phần văn bản sửa đổi, ba ví dụ trì hoãn và cụm dùng tay ngăn bàn không thành công đều được gạch ngang. Điều kiện trì hoãn quá mức cùng dẫn chiếu Điều 3, 15, 16 được đánh dấu bổ sung. Ngoại lệ về lợi thế dẫn tới bàn thắng cũng là phần được thêm.

Yêu cầu bổ sung trước đó xuất phát từ việc đọc văn bản đã mất định dạng gạch bỏ. Khi công cụ chuyển trang thành văn bản thuần, các chữ bị xóa có thể vẫn xuất hiện cùng phần có hiệu lực. Cần đọc dấu thêm/xóa và phần giải thích sửa luật cùng nhau.

Đã kiểm tra `original_text` và `explanation_vi` của `law12-016`, `law12-017`. Các mục hiện tại chỉ nêu bốn nội dung trong phần giải thích rằng chúng đã bị gạch bỏ, cùng quy định hiện hành và ghi chú IFAB. Bốn nội dung chưa được thêm như các trường hợp thẻ vàng còn hiệu lực, vì vậy giữ nguyên nội dung hai mục theo yêu cầu điều chỉnh. Các mục vẫn là `draft`, chờ người dùng duyệt lại. Phần Hit@3 theo `expected_ids` tiếp tục được sử dụng.

## Đối chiếu yêu cầu sửa dữ liệu ngày 20/11/2026

Phiên bản trong dữ liệu vẫn là `2026/27`. Bốn nội dung được yêu cầu bổ sung đều nằm trong thẻ `deletedexplanation` của bản HTML nguồn đã lưu. Công cụ đọc trang web thành văn bản có thể hiển thị cả chữ bị gạch bỏ. Khi đối chiếu cần xem thẻ HTML và ghi chú sửa luật của IFAB.

| Nội dung được nêu | Dấu hiệu trong nguồn 2026/27 | Xử lý trong dữ liệu |
|---|---|---|
| Giả vờ ném biên rồi nhường đồng đội | `deletedexplanation` trong Delaying the restart of play | Giải thích việc xử lý trì hoãn theo quy định hiện hành, giữ điều kiện quá mức |
| Trì hoãn rời sân khi được thay | `deletedexplanation` cùng nhóm | Dẫn chiếu Điều 3 và các quy trình được khoản 12.4 nêu |
| Trì hoãn quá mức việc bắt đầu lại | Gạch đầu dòng riêng trong `deletedexplanation`, còn điều kiện excessively ở câu dẫn hiện hành | Giữ điều kiện ở câu dẫn, ghi rõ thay đổi danh sách |
| Dùng tay ngăn bàn không thành công | Cụm `or in an unsuccessful attempt to prevent a goal` nằm trong `deletedexplanation` | Giữ quy định lợi thế hiện hành, gồm ngoại lệ khi lợi thế dẫn tới bàn thắng |

Ghi chú IFAB của ba ví dụ trì hoãn giải thích hình thức chuyển quyền ném biên hoặc cho phạt góc được coi là đủ, trừ khi hành động gây trì hoãn ở mức quá đáng. Ghi chú của tình huống dùng tay nêu không cảnh cáo khi trọng tài cho lợi thế sau một nỗ lực dùng tay/cánh tay ngăn bàn không thành công. Đoạn Advantage của khoản 12.4 giữ điều kiện đội không phạm lỗi ghi bàn nhờ lợi thế thì không áp dụng kỷ luật vì lỗi tước cơ hội ghi bàn đó.

`original_text` của `law12-016` được bổ sung nguyên văn ghi chú `data-explanation` về trì hoãn. `law12-017` được bổ sung nguyên văn đoạn Advantage và ghi chú `data-explanation` về dùng tay. Các ghi chú này là nội dung giải thích sửa luật của IFAB trên cùng trang, được phân biệt ở đây để truy lại nguồn. Cả hai mục được đặt `draft` để người dùng đối chiếu và duyệt lại. Nguồn đối chiếu là [IFAB khoản 12.4](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) và bản HTML đã lưu dưới đây.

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

## Mở rộng các nhóm còn lại ngày 19/11/2026

Mục `law12-001` đã được người dùng xác nhận và chuyển sang `approved`. Phần văn bản còn lại của Điều 12 được chia thành 30 mục, ban đầu là `draft`. Ngày 19/11/2026, các mục còn lại đã được trợ lý đối chiếu và duyệt theo yêu cầu người dùng. Bảng vị trí và kết quả duyệt nằm trong [LAW12_REVIEW.md](../../docs/LAW12_REVIEW.md).

| Khoản | Tiêu đề chính thức | ID khối HTML |
|---|---|---|
| Introduction | Introduction | `introduction` |
| 12.1 | Direct free kick | `direct-free-kick` |
| 12.2 | Indirect free kick | `indirect-free-kick` |
| 12.3 | Corner kick | `corner-kick` |
| 12.4 | Disciplinary action | `disciplinary-action` |
| 12.5 | Restart of play after fouls and misconduct | `restart-of-play-after-fouls-and-misconduct` |

Bản HTML tại thời điểm mở rộng dùng xuống dòng CRLF, kích thước 653458 byte, SHA-256 `f83f0ee45bdd05e6ee7744283c2e3a431f0b9e4afffbef42bd9c2bb21fc79681`. Sau khi chuẩn hóa CRLF về LF, SHA-256 khớp chính xác mã `bd581ecbc1945566fab73b8fe45d20f443cc115f9c8280c2ea380750e78d06ad` của bản thu thập ban đầu. Hai mốc mã băm giúp kiểm tra bản lưu khi cách xuống dòng thay đổi.

Nguồn hiển thị cả nội dung bổ sung và nội dung bị gạch bỏ khi sửa luật. Khi trích phần có hiệu lực của phiên bản 2026/27, giữ chữ trong `addedexplanation`, loại chữ trong `deletedexplanation` và giữ các nhãn “competition option”. Ảnh minh họa về ranh giới cánh tay được xem trực tiếp trong bản HTML.
