# Đối chiếu Điều 13–14 — IFAB 2026/27

Ngày chuẩn bị: 24/11/2026. Cập nhật **29/11/2026**: theo yêu cầu người dùng, trợ lý đã đối chiếu và duyệt 35 mục còn lại; toàn bộ 36 mục Điều 13–14 hiện `approved`. `law13-009` đã duyệt ngày 24/11. 35 mục Điều 11–12 được giữ nguyên nội dung và trạng thái. Tổng dữ liệu chính: **71 approved, 0 draft**.

## Cách tìm nguồn

- [Thông tin nguồn và định dạng](../data/raw/IFAB_LAW13_14_SOURCE.md). Mở trang IFAB hoặc bản HTML đã lưu, tìm tiêu đề khoản rồi tìm câu trong `original_text`.
- Pxxx là thứ tự đoạn `<p>` không rỗng trong các `<article>` của từng điều sau khi bỏ phần gạch xóa; không tính tiêu đề, FAQ, đoạn rỗng/ảnh. Xem hai tệp `ifab_law13_extracted_2026-11-24.json`, `ifab_law14_extracted_2026-11-24.json` trong `data/raw/`.
- R01–R10 là mười hàng dữ liệu của ảnh bảng 14.3 từ trên xuống, không tính tiêu đề. Cột thứ nhất là tình huống, cột thứ hai bóng vào trực tiếp từ cú sút, cột thứ ba bóng không vào. Xem ảnh và bản chép ô `ifab_law14_table_2026-11-24.json`.
- Nguyên văn được giữ chữ; chỉ chuẩn hóa khoảng trắng/xuống dòng và thêm lại tiêu đề cột nguyên văn khi chuyển bảng thành văn bản. Nội dung ghi chú thay đổi không được trộn vào nguyên văn luật hiện hành.

## Phủ từng khoản

| Khoản chính thức | Mục JSON | Phần cần đối chiếu |
|---|---|---|
| 13.1 Types of free kick | law13-001–003 | P001–006: loại quả phạt, tín hiệu, bóng vào cầu môn |
| 13.2 Procedure | law13-004–008 | P007–021: vị trí và ngoại lệ, bóng, khoảng cách, hàng rào, cách thực hiện |
| 13.3 Offences and sanctions | law13-007, law13-009–011 | P022–027; law13-007 giữ cả P018 của 13.2 và P023 của 13.3 |
| Điều 14 Introduction (không đánh số) | law14-001 | P001–002; không đặt số khoản 14.0 |
| 14.1 Procedure | law14-002–006 | P003–017: vị trí bóng/cầu thủ, cách sút, thêm thời gian |
| 14.2 Offences and sanctions | law14-007–015; ngữ cảnh law14-016–024 | P018–052; loại câu gạch bỏ, giữ thêm mới về hai chạm |
| 14.3 Summary table | law14-016–025 | Đủ R01–R10 và cả hai cột kết quả, gồm các nhánh con |

## Đối chiếu từng mục

| Mã | Khoản | Vị trí trong nguồn | Nội dung | Duyệt |
|---|---|---|---|---|
| law13-001 | 13.1 | P001 | Các loại quả phạt và đội được hưởng | approved |
| law13-002 | 13.1 | P002, P003 | Tín hiệu quả phạt gián tiếp và trường hợp phải đá lại | approved |
| law13-003 | 13.1 | P004, P005, P006 | Bóng vào cầu môn từ quả phạt trực tiếp hoặc gián tiếp | approved |
| law13-004 | 13.2 | P007, P008, P009, P010, P011 | Vị trí thực hiện quả phạt và các ngoại lệ | approved |
| law13-005 | 13.2 | P012, P013, P014 | Bóng đứng yên, thời điểm trong cuộc và chạm bóng lần hai | approved |
| law13-006 | 13.2 | P015, P016, P017 | Khoảng cách của đối phương khi thực hiện quả phạt | approved |
| law13-007 | 13.3 | P018, P023 | Khoảng cách 1 m với hàng rào từ ba cầu thủ phòng ngự | approved |
| law13-008 | 13.2 | P019, P020, P021 | Bốc bóng, động tác giả và đá bóng vào đối phương khi đá phạt | approved |
| law13-009 | 13.3 | P022 | Đối phương đứng gần bóng, đá phạt nhanh và cố tình cản đá nhanh | approved |
| law13-010 | 13.3 | P024 | Đá phạt trong khu phạt đền đội mình khi đối phương còn bên trong | approved |
| law13-011 | 13.3 | P025, P026, P027 | Chạm bóng lần hai và lỗi dùng tay của người đá phạt | approved |
| law14-001 | 14 (Introduction) | P001, P002 | Khi nào được hưởng phạt đền | approved |
| law14-002 | 14.1 | P003, P004 | Đặt bóng và xác định người thực hiện phạt đền | approved |
| law14-003 | 14.1 | P005, P013 | Vị trí và hành vi của thủ môn khi đối phương đá phạt đền | approved |
| law14-004 | 14.1 | P006, P007, P008, P009, P010, P011 | Vị trí các cầu thủ khác và tín hiệu thực hiện phạt đền | approved |
| law14-005 | 14.1 | P012, P014, P015, P016 | Hướng sút, bóng vào cuộc và hoàn thành quả phạt đền | approved |
| law14-006 | 14.1 | P017 | Thêm thời gian để thực hiện và hoàn thành quả phạt đền | approved |
| law14-007 | 14.2 | P018 | Không thực hiện quả phạt đền sau khi trọng tài ra tín hiệu | approved |
| law14-008 | 14.2 | R06; ngữ cảnh P019, P020, P021, P022 | Vô tình chạm bóng hai lần ngay khi thực hiện phạt đền | approved |
| law14-009 | 14.2 | P019, P023, P024, P025, P029, P030, P031, P032, P033, P034, P035 | Đồng đội người sút vào sớm: điều kiện bị phạt và kết quả | approved |
| law14-010 | 14.2 | P019, P026, P027, P028, P041, P042, P043 | Đồng đội thủ môn vào sớm: điều kiện bị phạt và kết quả | approved |
| law14-011 | 14.2 | P019, P029, P030, P031, P032, P033, P034, P035 | Lỗi người sút hoặc đồng đội và ba ngoại lệ phạt gián tiếp | approved |
| law14-012 | 14.2 | P019, P036, P037, P038, P039, P040 | Thủ môn vi phạm khi phạt đền: bàn thắng, đá lại và kỷ luật | approved |
| law14-013 | 14.2 | P019, P044 | Cầu thủ hai đội cùng vi phạm khi phạt đền | approved |
| law14-014 | 14.2 | P045, P046, P047 | Cố ý chạm bóng lần hai sau quả phạt đền | approved |
| law14-015 | 14.2 | P045, P048, P049, P050, P051, P052 | Tác nhân ngoài cuộc chạm bóng khi thực hiện phạt đền | approved |
| law14-016 | 14.3 | R01; ngữ cảnh P023, P024, P025 | Bảng phạt đền: chỉ cầu thủ tấn công vào sớm | approved |
| law14-017 | 14.3 | R02; ngữ cảnh P026, P027, P028 | Bảng phạt đền: chỉ cầu thủ phòng ngự vào sớm | approved |
| law14-018 | 14.3 | R03; ngữ cảnh P023, P024, P025, P026, P027, P028, P029, P030, P031, P032, P033, P034, P035, P044 | Bảng phạt đền: hai đội vào sớm, phân biệt bên gây tác động | approved |
| law14-019 | 14.3 | R04; ngữ cảnh P036, P037, P038, P039, P040 | Bảng phạt đền: chỉ thủ môn vi phạm | approved |
| law14-020 | 14.3 | R05, R06, R07, R08, R09, R10; ngữ cảnh P029, P030, P031, P032, P033, P034, P035, P045, P046, P047 | Bảng phạt đền: thủ môn và người sút cùng vi phạm, xét ngoại lệ | approved |
| law14-021 | 14.3 | R06; ngữ cảnh P019, P020, P021, P022, P045, P046, P047 | Bảng phạt đền: hai chạm vô tình hoặc cố ý | approved |
| law14-022 | 14.3 | R07; ngữ cảnh P032, P033 | Bảng phạt đền: sút ngược về phía sau | approved |
| law14-023 | 14.3 | R08; ngữ cảnh P032, P035 | Bảng phạt đền: giả sút không hợp lệ sau chạy đà | approved |
| law14-024 | 14.3 | R09; ngữ cảnh P032, P034 | Bảng phạt đền: đồng đội sút thay người đã xác định | approved |
| law14-025 | 14.3 | R10 | Bảng phạt đền: hành vi phi thể thao của người sút | approved |

## Các điểm phải giữ khi duyệt

- law13-007: ba cầu thủ phòng ngự trở lên, khoảng cách 1 m, mốc trước khi bóng vào cuộc và hậu quả phạt gián tiếp đi cùng nhau. Số khoản chính là 13.3; ngữ cảnh P018 lấy từ 13.2.
- law13-009: giữ ngoại lệ đá phạt nhanh và trường hợp cố tình ngăn đá nhanh trong cùng mục với quy tắc khoảng cách.
- law14-008 và law14-021: vô tình hai chạm ngay lúc sút khác với cố ý chạm lại; không bỏ ngoại lệ thủ môn cũng vi phạm trong bảng.
- law14-009, 010 và các hàng vào sớm: chỉ bị phạt khi đạt tiêu chí tác động ở 14.2; không phạt mọi lần bước vào sớm như nhau.
- law14-018: ô chỉ bên tấn công gây tác động và không ghi bàn ghi `no retake`; cụm này không loại bỏ quả phạt gián tiếp ở 14.2.
- law14-020: giữ R05 cùng các hàng phía dưới mà nó dẫn chiếu, gồm ngoại lệ hai chạm vô tình. Không đưa câu tự động thẻ vàng đã bị xóa trở lại.
- law14-025: giữ đúng hàng hành vi phi thể thao của người sút trong ảnh; không tự tạo ví dụ ngoài nguồn.
- Các đoạn ngữ cảnh được lặp có chủ đích để mỗi mục giữ điều kiện cần thiết. Người dùng cần kiểm tra cả ngữ cảnh, không chỉ dòng chứa câu hỏi.

## Đợt đối chiếu 29/11/2026 theo yêu cầu người dùng

- Căn cứ: HTML IFAB đã lưu, phiên bản 2026/27, bản trích từng đoạn và ảnh gốc bảng 14.3 đã mở lại; đồng thời kiểm tra trang Điều 13, Điều 14 và thay đổi luật chính thức. Mã băm HTML và ảnh khớp hồ sơ nguồn.
- Đối chiếu độc lập bằng bộ phân tích HTML: đủ 27 đoạn Điều 13, 52 đoạn Điều 14, bỏ deletedexplanation và giữ addedexplanation. Kiểm tra chữ nguyên văn và ánh xạ ID/khoản/URL/phiên bản. Đọc lại đủ 10 hàng ảnh với hai cột kết quả và các nhánh con.
- Chỉ sửa diễn giải tiếng Việt của law14-007, law14-008, law14-021 như ghi dưới đây. Nguyên văn tiếng Anh, ID, số khoản, URL và phiên bản của mọi mục giữ nguyên. Đầu vào bài tập R06 được đồng bộ đúng một trường explanation_vi để tiếp tục khớp mục law14-021; các ô nguyên văn, ảnh và HTML không sửa.
- Sau đối chiếu, chuyển đúng 35 mục còn draft sang approved. Không đổi dữ liệu Điều 11–12 hoặc mục law13-009 đã duyệt. Preview cũ giữ nguyên làm bản chụp lúc tạo, không thay thế dữ liệu chính.

| ID duyệt ngày 29/11 | Điều kiện/ngoại lệ đã kiểm tra hoặc phần chỉnh |
|---|---|
| law13-001 | Đúng đội được hưởng và các đối tượng có thể vi phạm. |
| law13-002 | Giữ tín hiệu giơ tay đến các mốc kết thúc; giữ trường hợp quên tín hiệu phải đá lại. |
| law13-003 | Phân biệt trực tiếp/gián tiếp và cầu môn đối phương/đội mình. |
| law13-004 | Đủ vị trí thông thường, ngoại lệ khu cầu môn, vào/rời sân, đường biên và phạt đền. |
| law13-005 | Bóng đứng yên, được đá và di chuyển rõ, cấm chạm lại trước cầu thủ khác. |
| law13-006 | Giữ 9,15 m, ngoại lệ đường cầu môn và vị trí ngoài khu phạt đền khi đội phòng ngự đá trong khu của mình. |
| law13-007 | Giữ hàng rào ít nhất ba người, khoảng cách 1 m, mốc bóng vào cuộc và phạt gián tiếp. |
| law13-008 | Giữ cách bốc bóng, giả động tác, điều kiện không bất cẩn/liều lĩnh/dùng lực quá mức. |
| law13-010 | Phân biệt chưa kịp rời khu phạt đền với chạm/tranh bóng trước khi bóng vào cuộc. |
| law13-011 | Giữ chạm lại, dùng tay, vị trí lỗi và ngoại lệ thủ môn trong khu phạt đền của mình. |
| law14-001 | Đúng điều kiện phạt đền, tham chiếu Điều 12–13 và khả năng ghi bàn trực tiếp; không tự tạo khoản 14.0. |
| law14-002 | Giữ bóng đứng yên, tâm chấm phạt đền, cầu môn/lưới không di chuyển và xác định người sút. |
| law14-003 | Giữ vị trí thủ môn, cấm gây phân tâm bất công và điều kiện ít nhất một phần bàn chân tại lúc đá. |
| law14-004 | Đủ bốn điều kiện vị trí đồng thời và tín hiệu của trọng tài. |
| law14-005 | Giữ đá về trước, ngoại lệ đánh gót, vào cuộc, chạm lại và mốc hoàn thành. |
| law14-006 | Giữ thời gian thêm riêng cuối hiệp, các mốc hoàn thành và đá lại khi bên phòng ngự vi phạm, sút hỏng/được cứu. |
| law14-007 | Giữ quyền áp dụng kỷ luật; sửa sút lại thành ra tín hiệu lần nữa cho thực hiện vì quả sút chưa diễn ra. |
| law14-008 | Giữ định nghĩa vô tình hai chạm, có bàn/không có bàn, ngoại lệ thủ môn; dịch foot or leg đầy đủ hơn. |
| law14-009 | Giữ hai tiêu chí tác động của vào sớm bên tấn công, kết quả và ba ngoại lệ, thẻ vàng đúng người. |
| law14-010 | Giữ hai tiêu chí tác động của vào sớm bên phòng ngự và kết quả hai nhánh. |
| law14-011 | Giữ ba ngoại lệ, giả động tác trong chạy đà được phép; tham chiếu điều kiện vào sớm và vô tình hai chạm. |
| law14-012 | Giữ bàn thắng, sút hỏng/cột xà có tác động, thủ môn cứu và nhắc nhở/thẻ vàng theo lần trong trận. |
| law14-013 | Giữ lỗi nghiêm trọng hơn, tiêu chí tác động và tham chiếu bảng; không khôi phục câu gạch bỏ. |
| law14-014 | Giữ deliberately và ngoại lệ phạt trực tiếp khi dùng tay. |
| law14-015 | Giữ hai thời điểm tác nhân ngoài cuộc can thiệp; ngoại lệ bàn thắng và điều kiện không do đội tấn công; vị trí thả bóng. |
| law14-016 | R01: đủ hai cột, tác động/không tác động, định nghĩa tác động đi kèm. |
| law14-017 | R02: đủ hai cột và tiêu chí tác động của cầu thủ phòng ngự. |
| law14-018 | R03: đủ bốn nhánh tác động trong mỗi cột; no retake vẫn cần xét phạt gián tiếp theo 14.2. |
| law14-019 | R04: phân biệt được cứu và sút hỏng/cột xà, ngoại lệ tác động và kỷ luật thủ môn. |
| law14-020 | R05 giữ cả R06–R10 được dẫn chiếu; không tự động thẻ vàng cho mọi lần cùng vi phạm. |
| law14-021 | R06 giữ vô tình/cố ý, ngoại lệ thủ môn và dùng tay; dịch foot or leg đầy đủ hơn. |
| law14-022 | R07: phạt gián tiếp cả hai cột; không tự thêm thẻ vàng. |
| law14-023 | R08: giả sút sau chạy đà khác giả động tác trong chạy đà; phạt gián tiếp và thẻ vàng. |
| law14-024 | R09: phạt gián tiếp và thẻ vàng cho người thực sự sút sai, đủ hai cột. |
| law14-025 | R10: giữ nguyên loại hành vi và kết quả cả hai cột; không tự tạo ví dụ. |

Kết quả: validator 71 mục hợp lệ, mã thoát 0; bộ lọc lấy đủ 71 approved và vẫn loại mục draft khi thử trên bản sao trong bộ nhớ. Hai hàm bài tập khớp 10/10 hàng với nguồn vào đã đồng bộ. Chưa chạy bộ năm câu tìm kiếm sau duyệt trong bước 1. Chi tiết trước/sau tại [báo cáo đối chiếu](results/session_3_2_review_20261129.json).

## Cách duyệt thủ công một mục

`law13-009` đã được trợ lý đối chiếu theo yêu cầu người dùng ngày 24/11/2026: nguyên văn khớp P022 trong HTML IFAB 2026/27 đã lưu và trang chính thức khoản 13.3; đoạn không có thẻ thêm/xóa. Diễn giải giữ đủ quy tắc đá lại với ngoại lệ lợi thế, ngoại lệ đá nhanh bị đối phương trong 9,15 m chặn bóng và thẻ vàng khi cố ý ngăn đá nhanh. Không cần sửa nguyên văn hay diễn giải; chỉ đổi trạng thái mục này thành `approved`.

1. Tìm `law13-009` trong `data/processed/rules.json`, mở khoản 13.3 và tìm P022/câu bắt đầu `If, when a free kick is taken`.
2. Đối chiếu từng nhánh: không đủ khoảng cách; lợi thế; đá nhanh bị chặn; cố ý ngăn đá nhanh. Đọc cả nguyên văn và diễn giải.
3. Chỉ khi đã xác nhận đúng, đổi `review_status` trong đúng đối tượng đó từ `draft` sang `approved`. Các mục còn lại giữ nguyên. Bảng này là nhật ký duyệt ban đầu; ghi lại mã đã duyệt và ngày sau mỗi lượt.
4. Chạy `python src/validate_data.py data/processed/rules.json`. Công cụ chỉ kiểm tra cấu trúc, không xác nhận diễn giải đúng.

Xem bài tập, ví dụ và lệnh kiểm tra tại [SESSION_3_2.md](SESSION_3_2.md).
