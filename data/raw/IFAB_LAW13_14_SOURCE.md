# Nguồn Điều 13 và Điều 14 — IFAB 2026/27

- Cơ quan: The International Football Association Board (IFAB). Ngôn ngữ nguồn: tiếng Anh.
- Phiên bản đối chiếu trong dự án: **2026/27**, giống 35 mục Điều 11–12 đã có.
- Ngày thu thập: **24/11/2026**, giờ địa phương Asia/Bangkok. Cả bốn lần tải HTTP 200; URL sau chuyển hướng giữ nguyên.
- Tệp `*.http.txt` đi kèm lưu các header thực nhận, gồm Date, Content-Type và ETag nếu máy chủ cung cấp. Date là thời điểm phản hồi của máy chủ, không phải ngày bắt đầu hiệu lực của luật.
- URL `/latest/` có thể đổi sang mùa mới, nên phải giữ bản tải, phiên bản và mã băm; chỉ URL không đủ tái lập dữ liệu.

## Tài liệu đã lưu

| Tên tài liệu | Tệp | URL | SHA-256 |
|---|---|---|---|
| Laws of the Game 2026/27 — Law 13: Free Kicks | [ifab_law13_source_2026-11-24.html](ifab_law13_source_2026-11-24.html) | [https://www.theifab.com/laws/latest/free-kicks/](https://www.theifab.com/laws/latest/free-kicks/) | `167891b82f6e6cabf0cc0936e6c1cc73ab9b93344a7e9d88a1e0cda92fb6ef44` |
| Laws of the Game 2026/27 — Law 14: The Penalty Kick | [ifab_law14_source_2026-11-24.html](ifab_law14_source_2026-11-24.html) | [https://www.theifab.com/laws/latest/the-penalty-kick/](https://www.theifab.com/laws/latest/the-penalty-kick/) | `8e4d7fd6748053e1ca7e4b112a5c5c059332e2f5ff840a59f742ca5a2cac12a0` |
| Law changes 2026/27 | [ifab_law_changes_source_2026-11-24.html](ifab_law_changes_source_2026-11-24.html) | [https://www.theifab.com/law-changes/latest/](https://www.theifab.com/law-changes/latest/) | `850ac609fc36e2f920120961413911bbf5a70ab52f985669551a051057686f2b` |
| Law 14.3 Summary table — Outcome of the penalty kick | [ifab_law14_summary_2026-11-24.png](ifab_law14_summary_2026-11-24.png) | [https://static-3eb8.kxcdn.com/images/section/052026/PMMYExHYfkfkOKG.png](https://static-3eb8.kxcdn.com/images/section/052026/PMMYExHYfkfkOKG.png) | `31e4a4d8f81b665b37fab8d0b54014d8de85410f7e5f80664fcd3bd4d9524bef` |

Tải bằng HTTPS, kiểm tra chứng chỉ. Curl ban đầu gặp lỗi DNS; dùng IP vừa phân giải được với `--resolve`, vẫn gửi đúng tên miền HTTPS. Máy không truy cập được máy chủ kiểm tra thu hồi chứng chỉ nên dùng `--ssl-revoke-best-effort`; không dùng `--insecure`. Lưu nguyên byte của phản hồi, không đổi xuống dòng sau khi băm.

## Xác minh phiên bản và định dạng

1. Hai trang luật và trang thay đổi đều hiển thị mùa đang chọn **2026/27**; đồng thời có nút chuyển 2025/26. Tiêu đề nội dung lần lượt là Law 13 / Free Kicks và Law 14 / The Penalty Kick.
2. Trong CSS nguồn, `addedexplanation`/`added` dùng `text-decoration: underline`; `deletedexplanation`/`deleted` có `text-decoration: line-through` và ở chế độ hiển thị luật hiện hành có `display:none`. Phần gạch dưới là thêm/nhấn mạnh, không được nhầm với phần gạch ngang bị xóa.
3. Đối chiếu thêm trang thay đổi chính thức: dưới **Law 14 → 14.2**, đoạn vô tình hai chạm được đánh dấu thêm; từ **deliberately** được thêm vào quy tắc chạm lại sau quả sút. Câu bắt đầu **both the goalkeeper and the kicker commit an offence at the same time, the kicker is cautioned...** bị gạch ngang. Câu này còn nằm trong HTML nhưng không thuộc nội dung hiện hành được trích.
4. Điều 13 không có thẻ thêm/xóa trong ba article; trang thay đổi 2026/27 không có mục Changes to Law 13. Kết luận này chỉ nói về bản nguồn đã thu thập.
5. Bảng 14.3 là một ảnh PNG liên kết trong article `summary-table`, không phải bảng HTML. Đã mở ảnh để đọc cả mười hàng và hai cột. Các phần gạch dưới trong ảnh, chẳng hạn hai chạm và hàng thủ môn/người sút cùng vi phạm, được giữ; không thấy hàng bị gạch ngang trong ảnh này.
6. Không đưa FAQ ngoài các article vào tập dữ liệu lần này. Không trộn `data-explanation` (lời giải thích sửa luật) vào nguyên văn quy phạm.

## Bản trích để truy lại từng đoạn

- [Điều 13: các đoạn có đánh số Pxxx](ifab_law13_extracted_2026-11-24.json): 27 đoạn hiện hành và các tiêu đề.
- [Điều 14: các đoạn có đánh số Pxxx](ifab_law14_extracted_2026-11-24.json): 52 đoạn hiện hành và các tiêu đề; đoạn gạch bỏ không được tính Pxxx.
- [Bản chép các ô bảng 14.3](ifab_law14_table_2026-11-24.json): R01–R10, tên cột, nguyên văn ô và đoạn ngữ cảnh để giữ ngoại lệ. Đây là bản chép phục vụ xử lý, phải đối chiếu ảnh khi duyệt.
- Các bản trích chỉ chuẩn hóa khoảng trắng trong đoạn. Nguyên bản HTML và ảnh vẫn là căn cứ đối chiếu.
- [Bảng phủ từng khoản và từng mục](../../docs/LAW13_14_REVIEW.md) ghi quan hệ Pxxx/Rxx với ID. Trường `section` chính của law13-007 là 13.3, có ngữ cảnh từ 13.2; phần mở đầu Điều 14 ghi `14 (Introduction)` vì IFAB không đánh số riêng.

## Những điểm bảng không được làm mất

- “No retake” chỉ nói không đá lại quả phạt đền. Ở R03, chỉ bên tấn công gây tác động và bóng không vào: vẫn phải xét quả phạt gián tiếp theo 14.2, không mặc định tiếp tục trận đấu.
- R05 dẫn chiếu “offences below”: bản dữ liệu giữ cả các hàng R06–R10 để giải thích ngoại lệ.
- R06: vô tình hai chạm và không có bàn được đá lại nếu thủ môn cũng vi phạm; cố ý hai chạm xử lý khác. Ngữ cảnh 14.2 giữ ngoại lệ phạt trực tiếp cho lỗi dùng tay.
- Các hàng vào sớm giữ định nghĩa tác động từ 14.2. Hàng chỉ thủ môn vi phạm giữ quy tắc nhắc nhở lần đầu và thẻ vàng các lần sau trong trận khi lỗi làm phải đá lại.

Lúc chuẩn bị ngày 24/11, tất cả mục Điều 13–14 mới ở trạng thái `draft`. Cập nhật 29/11/2026: theo yêu cầu người dùng, trợ lý đã đối chiếu nội dung và duyệt đủ các mục; xem [nhật ký đối chiếu](../../docs/LAW13_14_REVIEW.md). HTML, ảnh gốc và các mã băm nguồn giữ nguyên; bản chép bảng phục vụ bài tập được chỉnh đúng trường explanation_vi của R06 để dịch đầy đủ foot or leg. Việc kiểm tra cấu trúc riêng không tự xác nhận nội dung luật.
