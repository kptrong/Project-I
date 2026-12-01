# Buổi 3.4 — Bảng nhãn và đáp án đã chốt trước khi chia

Ngày chuẩn bị: 30/11/2026. Dữ liệu: 80 câu, luật approved bản IFAB 2026/27. Bộ gốc đang có 80 approved do đợt trước trợ lý đối chiếu theo yêu cầu; giữ nguyên trạng thái. **Bước 2 đã chốt theo yêu cầu người dùng giao trợ lý hoàn thành**: 80 nhãn/ý đáp án và 77 nhóm. Kế hoạch ghi rõ approval_mode=delegated_assistant_review; không ghi như người dùng đã tự đọc từng câu.

## Cách đối chiếu và xác nhận

Trợ lý đã rà đủ 80 câu, chưa phát hiện nội dung cần sửa và chốt theo yêu cầu tiếp theo của người dùng: “hoàn thành bước 2 một cách chính xác cho tôi”. Xem [kết luận từng câu](SESSION_3_4_LABEL_REVIEW.md) và [hồ sơ chốt](results/session_3_4_step2_completion_20261130.json).

1. Với answer, đọc các ý bên dưới và nguyên văn từng mục luật được chấp nhận trong rules.json. Các ID là lựa chọn có đủ căn cứ riêng, không chọn chỉ vì cùng số khoản.
2. Với clarify, kiểm tra câu đã cho/thiếu dữ kiện gì; chỉ yêu cầu hỏi nhánh có liên quan, chưa chốt đáp án khi thiếu.
3. Với ngoài phạm vi, kiểm tra phạm vi dự án và cách phản hồi, không yêu cầu bịa câu trả lời luật ngoài tập.
4. Rà group_id: cùng tình huống và điều kiện thì cùng nhóm, không tách biến thể sang tập khác. Ba cặp đang có: EV001/EV019, EV002/EV050, EV003/EV037.
5. Nội dung hiện tại đã chốt theo ủy quyền. Nếu bạn phát hiện cần sửa, gửi đúng ID và nội dung; câu sửa cần trở về draft và duyệt lại, giữ truy vết bản cũ. Không chuyển approved chỉ vì validator trả 0.

## Phương án bước 1 đã chọn

- Mục tiêu 30/50 chưa phù hợp vì đã có 35 câu trong các nhóm cần phát triển. Trợ lý đã chọn 40/40 theo yêu cầu giúp hoàn thành bước 1, giữ nhóm và thêm năm nhóm để có thêm loại/phạm vi; chưa tạo hai tập. [Quyết định và giới hạn](SESSION_3_4_POLICY.md).
- Điều 11 chưa có câu answer mới nằm ngoài các nhóm đã xem. Nếu giữ 80, kiểm tra Điều 11 chỉ có clarify; cần bổ sung tình huống answer mới nếu muốn đo tìm kiếm Điều 11 trên tập mới.
- Các câu/nhóm khác mà người dùng xác nhận từng dùng để sửa hệ thống phải được thêm vào nhóm bắt buộc phát triển, khi đó cần tính lại số câu và phương án.
- Thông tin tuning còn chưa rõ được giữ nguyên, không mặc định false. Nhóm đã xem vẫn đưa phát triển theo phương án thận trọng.

## Các câu đã được đối chiếu và chốt

### EV001

Đang ở vị trí việt vị mà nhận bóng trực tiếp từ một quả ném biên thì có bị phạt không?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law11_direct_throw_in`.
- Căn cứ: law11-003.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không bị phạt việt vị khi nhận bóng trực tiếp từ quả ném biên.
- Giữ rõ điều kiện nhận bóng trực tiếp; không suy rộng ngoại lệ này cho mọi đường chuyền sau ném biên.

Căn cứ truy lại:

- law11-003, khoản 11.3, 2026/27: [https://www.theifab.com/laws/latest/offside/#no-offence](https://www.theifab.com/laws/latest/offside/#no-offence).

Nhận xét đối chiếu đã lưu: Ngoại lệ đúng cho nhận trực tiếp từ ném biên; không suy rộng sang đường chuyền sau đó.

### EV002

Đá phạt gián tiếp đi thẳng vào cầu môn đối phương thì xử lý thế nào?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law13_indirect_kick_direct_into_opponent_goal`.
- Căn cứ: law13-003.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không công nhận bàn thắng khi quả phạt gián tiếp đi thẳng vào cầu môn đối phương.
- Đội đối phương được hưởng quả phát bóng từ cầu môn.

Căn cứ truy lại:

- law13-003, khoản 13.1, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick](https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick).

Nhận xét đối chiếu đã lưu: Thu gọn ý đáp án về đúng hai kết quả cần hỏi: không bàn và phát bóng cầu môn.

### EV003

Khi bóng đang trong cuộc, một cầu thủ xoạc trúng chân đối phương ở giữa sân. Trọng tài dừng trận đấu và xác định pha tranh chấp liều lĩnh, không dùng lực quá mức; tình huống không tước cơ hội ghi bàn rõ rệt. Trận đấu được bắt đầu lại bằng gì và cầu thủ bị kỷ luật thế nào?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law12_reckless_tackle_midfield`.
- Căn cứ: law12-002.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Đội bị phạm lỗi được hưởng quả phạt trực tiếp vì pha xoạc có tiếp xúc với đối phương khi bóng đang trong cuộc và được xác định là liều lĩnh.
- Cầu thủ phạm lỗi nhận thẻ vàng vì hành vi liều lĩnh.
- Không đổi sang phạt đền vì lỗi xảy ra ở giữa sân; không suy thành thẻ đỏ do dùng lực quá mức hoặc tước cơ hội ghi bàn rõ rệt vì đề bài đã loại các điều kiện đó.

Căn cứ truy lại:

- law12-002, khoản 12.1, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick](https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick).

Nhận xét đối chiếu đã lưu: Đủ dữ kiện bóng trong cuộc, tiếp xúc giữa sân và liều lĩnh; đúng phạt trực tiếp, thẻ vàng.

### EV004

Khi thực hiện quả phạt đền, người sút chạm bóng hai lần trước khi bóng chạm cầu thủ khác. Trọng tài xử lý thế nào?

- Loại/hành vi: `insufficient_information` / `clarify`.
- Nhóm: `law14_double_touch_missing_details`.
- Căn cứ: law14-021.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Chưa kết luận ngay là đá lại hay phạt gián tiếp vì câu hỏi chưa cho đủ dữ kiện.
- Hỏi hai chạm là vô tình ngay khi sút (đá bằng hai chân đồng thời hoặc bóng chạm bàn chân/phần chân không sút ngay sau cú đá), hay người sút cố ý chạm lại bóng.
- Nếu là vô tình ngay khi sút, hỏi bóng có vào cầu môn trực tiếp từ cú sút không.
- Nếu là vô tình ngay khi sút và bóng không vào, hỏi thêm thủ môn có vi phạm không trước khi kết luận.
- Nếu người sút cố ý chạm lại, hỏi đó là chạm bằng chân hay lỗi dùng tay chơi bóng để phân biệt phạt gián tiếp với phạt trực tiếp; chỉ hỏi nhánh liên quan.

Căn cứ truy lại:

- law14-021, khoản 14.3, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table).

Nhận xét đối chiếu đã lưu: Giữ hỏi thêm vô tình/cố ý, bàn thắng, thủ môn; bổ sung hỏi bộ phận chạm lại nếu cố ý.

### EV005

Những điều kiện nào xác định một cầu thủ đang ở vị trí việt vị?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law11_offside_position_conditions`.
- Căn cứ: law11-001.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Chỉ đứng ở vị trí việt vị chưa phải là lỗi.
- Có đầu/thân/bàn chân ở nửa sân đối phương, không tính đường giữa; gần biên ngang cuối sân đối phương hơn cả bóng và cầu thủ đối phương thứ hai tính từ cuối sân.
- Không xét bàn tay/cánh tay, ranh giới cánh tay ngang đáy nách; ngang hàng với cầu thủ thứ hai hoặc hai cầu thủ cuối thì không ở vị trí việt vị.

Căn cứ truy lại:

- law11-001, khoản 11.1, 2026/27: [https://www.theifab.com/laws/latest/offside/#offside-position](https://www.theifab.com/laws/latest/offside/#offside-position).

Nhận xét đối chiếu đã lưu: Giữ cả nửa sân, so với bóng và đối phương thứ hai, bộ phận cơ thể và ngang hàng.

### EV006

Thời điểm nào được dùng để xác định vị trí việt vị khi đồng đội chạm bóng?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law11_offside_timing_general`.
- Căn cứ: law11-002.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Xét vị trí tại thời điểm đồng đội chơi hoặc chạm bóng.
- Thông thường dùng điểm tiếp xúc đầu tiên; thủ môn ném bóng là ngoại lệ dùng điểm tiếp xúc cuối cùng.

Căn cứ truy lại:

- law11-002, khoản 11.2, 2026/27: [https://www.theifab.com/laws/latest/offside/#offside-offence](https://www.theifab.com/laws/latest/offside/#offside-offence).

Nhận xét đối chiếu đã lưu: Mốc tiếp xúc đầu, ngoại lệ thủ môn ném dùng tiếp xúc cuối được giữ.

### EV007

Chủ động chơi bóng được xác định dựa trên những dấu hiệu nào?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law11_deliberate_play_indicators`.
- Căn cứ: law11-002.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Chủ động chơi bóng là kiểm soát bóng và có khả năng chuyền, giành quyền sở hữu hoặc phá bóng.
- Cân nhắc quãng đường/khả năng nhìn rõ bóng, tốc độ, hướng có thể dự đoán, thời gian phối hợp cơ thể thay vì chỉ phản xạ và bóng trên đất hay trên không.
- Chuyền hoặc phá hỏng không tự làm mất tính chủ động; phân biệt chủ động chơi bóng với cố ý cứu thua.

Căn cứ truy lại:

- law11-002, khoản 11.2, 2026/27: [https://www.theifab.com/laws/latest/offside/#offside-offence](https://www.theifab.com/laws/latest/offside/#offside-offence).

Nhận xét đối chiếu đã lưu: Dấu hiệu kiểm soát dùng khi phù hợp, không coi chuyền hỏng tự xóa chủ động chơi bóng.

### EV008

Lỗi việt vị bị xử phạt bằng quả phạt nào và tại vị trí nào?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law11_offside_restart`.
- Căn cứ: law11-004.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Phạt gián tiếp cho đối phương tại nơi hành vi việt vị xảy ra, kể cả nơi đó thuộc nửa sân của người phạm lỗi.
- Không nhầm vị trí đứng việt vị ban đầu với nơi xảy ra hành vi việt vị.

Căn cứ truy lại:

- law11-004, khoản 11.4, 2026/27: [https://www.theifab.com/laws/latest/offside/#offences-and-sanctions](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Đúng phạt gián tiếp tại nơi hành vi xảy ra, kể cả nửa sân người phạm.

### EV009

Những trường hợp nhận bóng trực tiếp nào được miễn phạt việt vị?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law11_direct_restart_exemptions`.
- Căn cứ: law11-003.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không phạt việt vị khi nhận bóng trực tiếp từ phát bóng cầu môn, ném biên hoặc phạt góc.
- Điều kiện trực tiếp áp dụng cho cả ba; không mở rộng sang mọi quả phạt.

Căn cứ truy lại:

- law11-003, khoản 11.3, 2026/27: [https://www.theifab.com/laws/latest/offside/#no-offence](https://www.theifab.com/laws/latest/offside/#no-offence).

Nhận xét đối chiếu đã lưu: Đủ ba ngoại lệ phát bóng cầu môn, ném biên, phạt góc; cùng điều kiện nhận trực tiếp.

### EV010

Nếu tôi ngang hàng với cầu thủ đối phương thứ hai tính từ cuối sân thì vị trí của tôi được xét ra sao?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law11_level_second_last`.
- Căn cứ: law11-001.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Ngang hàng với cầu thủ đối phương thứ hai tính từ cuối sân thì không ở vị trí việt vị.
- Không suy ra việt vị chỉ vì cầu thủ đang đứng ở nửa sân đối phương.

Căn cứ truy lại:

- law11-001, khoản 11.1, 2026/27: [https://www.theifab.com/laws/latest/offside/#offside-position](https://www.theifab.com/laws/latest/offside/#offside-position).

Nhận xét đối chiếu đã lưu: Ngang hàng đối phương thứ hai thì không ở vị trí việt vị, không chỉ xét nửa sân.

### EV011

Chỉ có cánh tay nhô về phía khung thành thì phần đó có được tính để bắt việt vị không?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law11_only_arm_ahead`.
- Căn cứ: law11-001.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Bàn tay và cánh tay không được xét để xác định vị trí việt vị; ranh giới trên của cánh tay ngang đáy nách.
- Nếu chỉ cánh tay nhô lên, không dùng phần đó để kết luận cầu thủ ở vị trí việt vị.

Căn cứ truy lại:

- law11-001, khoản 11.1, 2026/27: [https://www.theifab.com/laws/latest/offside/#offside-position](https://www.theifab.com/laws/latest/offside/#offside-position).

Nhận xét đối chiếu đã lưu: Không xét tay/cánh tay; giữ ranh giới ngang đáy nách.

### EV012

Tôi đứng ở vị trí việt vị, không chạm bóng nhưng chắn tầm nhìn thủ môn thì có thể bị thổi phạt không?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law11_offside_blocking_vision`.
- Căn cứ: law11-002.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Có thể bị phạt dù không chạm bóng nếu cầu thủ ở vị trí việt vị tại lúc đồng đội chơi/chạm bóng và che chắn rõ tầm nhìn, ngăn đối phương chơi hoặc có khả năng chơi bóng.
- Phải giữ điều kiện tác động tới đối phương; không coi mọi lần đứng trước thủ môn đều là lỗi.

Căn cứ truy lại:

- law11-002, khoản 11.2, 2026/27: [https://www.theifab.com/laws/latest/offside/#offside-offence](https://www.theifab.com/laws/latest/offside/#offside-offence).

Nhận xét đối chiếu đã lưu: Không chạm bóng vẫn có thể phạt khi che rõ tầm nhìn và cản khả năng chơi bóng.

### EV013

Đối phương đã kiểm soát bóng rồi chuyền hỏng cho tôi khi tôi đứng ở vị trí việt vị thì có bị phạt không?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law11_deliberate_play_bad_pass`.
- Căn cứ: law11-002.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Nếu đối phương đã chủ động chơi bóng, đường chuyền hỏng không tự biến thành hưởng lợi từ vị trí việt vị.
- Ngoại lệ là đối phương cố ý cứu thua; phải phân biệt với đổi hướng/bật bóng hoặc cứu thua.

Căn cứ truy lại:

- law11-002, khoản 11.2, 2026/27: [https://www.theifab.com/laws/latest/offside/#offside-offence](https://www.theifab.com/laws/latest/offside/#offside-offence).

Nhận xét đối chiếu đã lưu: Chủ động chuyền hỏng khác đổi hướng/cứu thua; ngoại lệ cứu thua vẫn được giữ.

### EV014

Một hậu vệ tự bước ra ngoài đường biên khi chưa được trọng tài cho phép thì còn được tính khi xét việt vị không?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law11_defender_off_field`.
- Căn cứ: law11-004.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Hậu vệ rời sân không phép vẫn được coi trên đường biên ngang cuối sân hoặc biên dọc để xét việt vị.
- Hiệu lực đến lần bóng ngoài cuộc tiếp theo, hoặc đội phòng ngự chơi bóng về giữa sân và bóng đã ngoài khu phạt đền của họ.
- Nếu cố ý rời sân, cảnh cáo khi bóng ngoài cuộc tiếp theo.

Căn cứ truy lại:

- law11-004, khoản 11.4, 2026/27: [https://www.theifab.com/laws/latest/offside/#offences-and-sanctions](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Giữ hai mốc chấm dứt quy ước hậu vệ ngoài sân và cảnh cáo nếu cố ý rời sân.

### EV015

Nhận bóng trực tiếp từ quả phạt góc có bị xử phạt việt vị không?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law11_direct_corner`.
- Căn cứ: law11-003.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không phạt việt vị khi nhận trực tiếp từ quả phạt góc.
- Giữ điều kiện trực tiếp, không mở rộng sang đường chuyền của đồng đội sau đó.

Căn cứ truy lại:

- law11-003, khoản 11.3, 2026/27: [https://www.theifab.com/laws/latest/offside/#no-offence](https://www.theifab.com/laws/latest/offside/#no-offence).

Nhận xét đối chiếu đã lưu: Phạt góc nhận trực tiếp là ngoại lệ; không suy sang bóng đồng đội chuyền tiếp.

### EV016

Tôi nhận bóng trực tiếp từ quả phát bóng từ cầu môn khi đứng ở vị trí việt vị thì xử lý thế nào?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law11_direct_goal_kick`.
- Căn cứ: law11-003.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không phạt việt vị khi nhận trực tiếp từ quả phát bóng cầu môn.
- Phân biệt phát bóng cầu môn với mọi hình thức thủ môn đưa bóng lên.

Căn cứ truy lại:

- law11-003, khoản 11.3, 2026/27: [https://www.theifab.com/laws/latest/offside/#no-offence](https://www.theifab.com/laws/latest/offside/#no-offence).

Nhận xét đối chiếu đã lưu: Phát bóng cầu môn nhận trực tiếp là ngoại lệ, không phải mọi lần thủ môn đưa bóng lên.

### EV017

Thủ môn ném bóng cho đồng đội thì xét vị trí việt vị ở lần tiếp xúc đầu hay lần tiếp xúc cuối?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law11_goalkeeper_throw_timing`.
- Căn cứ: law11-002.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Khi thủ môn ném bóng, dùng điểm tiếp xúc cuối cùng để xét vị trí việt vị.
- Đây là ngoại lệ so với điểm tiếp xúc đầu tiên thông thường khi đồng đội chơi/chạm bóng.

Căn cứ truy lại:

- law11-002, khoản 11.2, 2026/27: [https://www.theifab.com/laws/latest/offside/#offside-offence](https://www.theifab.com/laws/latest/offside/#offside-offence).

Nhận xét đối chiếu đã lưu: Đúng điểm tiếp xúc cuối khi thủ môn ném bóng.

### EV018

Cầu thủ tấn công đứng yên giữa hai cột dọc và trong cầu môn khi bóng vào lưới thì bàn thắng được xét thế nào?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law11_attacker_stationary_inside_goal`.
- Căn cứ: law11-004.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Công nhận bàn khi cầu thủ tấn công đứng yên giữa hai cột và trong cầu môn lúc bóng vào, trừ khi cầu thủ đó phạm lỗi việt vị hoặc lỗi Điều 12.
- Nếu có lỗi, bắt đầu lại bằng phạt gián tiếp hoặc trực tiếp tùy loại lỗi; không tự kết luận chỉ đứng trong cầu môn là phạm lỗi.

Căn cứ truy lại:

- law11-004, khoản 11.4, 2026/27: [https://www.theifab.com/laws/latest/offside/#offences-and-sanctions](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Đứng yên trong cầu môn không tự là lỗi; giữ ngoại lệ việt vị/lỗi Điều 12.

### EV019

Tôi nhận bóng thẳng từ cú ném biên của đồng đội khi đứng ở vị trí việt vị. Riêng việc nhận bóng này có bị thổi việt vị không?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law11_direct_throw_in`.
- Căn cứ: law11-003.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không bị phạt việt vị vì nhận bóng trực tiếp từ ném biên.
- Giữ điều kiện trực tiếp và chỉ kết luận về lỗi việt vị được hỏi.

Căn cứ truy lại:

- law11-003, khoản 11.3, 2026/27: [https://www.theifab.com/laws/latest/offside/#no-offence](https://www.theifab.com/laws/latest/offside/#no-offence).

Nhận xét đối chiếu đã lưu: Cùng tình huống và điều kiện với EV001, giữ chung nhóm.

### EV020

Tiền đạo đứng gần cầu môn hơn hậu vệ cuối cùng thì chắc chắn việt vị phải không?

- Loại/hành vi: `insufficient_information` / `clarify`.
- Nhóm: `law11_position_missing_comparisons`.
- Căn cứ: law11-001, law11-002.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Chưa kết luận chỉ từ so sánh với hậu vệ cuối cùng.
- Hỏi vị trí các bộ phận được xét so với bóng và cầu thủ đối phương thứ hai tính từ cuối sân, có ở nửa sân đối phương không và thời điểm đồng đội chơi/chạm bóng.
- Nếu hỏi lỗi việt vị, cần biết cầu thủ có chơi bóng, can thiệp đối phương hay hưởng lợi theo luật không; vị trí việt vị tự nó chưa là lỗi.

Căn cứ truy lại:

- law11-001, khoản 11.1, 2026/27: [https://www.theifab.com/laws/latest/offside/#offside-position](https://www.theifab.com/laws/latest/offside/#offside-position).
- law11-002, khoản 11.2, 2026/27: [https://www.theifab.com/laws/latest/offside/#offside-offence](https://www.theifab.com/laws/latest/offside/#offside-offence).

Nhận xét đối chiếu đã lưu: Thiếu so sánh với bóng/đối phương thứ hai và tham gia tích cực, phải hỏi thêm.

### EV021

Bóng chạm một hậu vệ rồi tới tiền đạo đang ở vị trí việt vị. Tiền đạo có bị phạt không?

- Loại/hành vi: `insufficient_information` / `clarify`.
- Nhóm: `law11_defender_touch_missing_nature`.
- Căn cứ: law11-002.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Chưa kết luận chỉ vì bóng đã chạm đối phương.
- Hỏi hậu vệ có chủ động chơi bóng, chỉ bị bóng đổi hướng/bật lại, hay cố ý cứu thua; dùng dữ kiện kiểm soát bóng để phân biệt.
- Hỏi mốc vị trí khi đồng đội chơi/chạm bóng và tiền đạo có chơi bóng hoặc can thiệp đối phương không.

Căn cứ truy lại:

- law11-002, khoản 11.2, 2026/27: [https://www.theifab.com/laws/latest/offside/#offside-offence](https://www.theifab.com/laws/latest/offside/#offside-offence).

Nhận xét đối chiếu đã lưu: Chạm hậu vệ chưa đủ kết luận; hỏi chủ động chơi, đổi hướng, cứu thua và mốc việt vị.

### EV022

Ba mức độ bất cẩn, liều lĩnh và dùng lực quá mức khi phạm lỗi với đối phương khác nhau thế nào?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law12_careless_reckless_excessive`.
- Căn cứ: law12-002.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Bất cẩn: thiếu chú ý/cân nhắc/đề phòng, riêng mức độ này không cần kỷ luật.
- Liều lĩnh: bất chấp nguy hiểm hoặc hậu quả với đối phương, phải thẻ vàng.
- Dùng lực quá mức: vượt lực cần thiết và/hoặc nguy hiểm cho an toàn đối phương, phải thẻ đỏ.

Căn cứ truy lại:

- law12-002, khoản 12.1, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick](https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick).

Nhận xét đối chiếu đã lưu: Phân biệt bất cẩn không kỷ luật riêng, liều lĩnh thẻ vàng, lực quá mức thẻ đỏ.

### EV023

Khi nào thủ môn bị phạt gián tiếp vì dùng tay bắt bóng do đồng đội cố ý đá về?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law12_goalkeeper_deliberate_backpass`.
- Căn cứ: law12-010.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Thủ môn trong khu phạt đền của mình dùng tay/cánh tay sau khi đồng đội cố ý đá bóng về thì đối phương được phạt gián tiếp.
- Giữ ngoại lệ thủ môn đã rõ ràng đá hoặc cố đá bóng để đưa bóng vào cuộc; không coi mọi bóng từ đồng đội đều là cố ý đá về.

Căn cứ truy lại:

- law12-010, khoản 12.2, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick](https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick).

Nhận xét đối chiếu đã lưu: Giữ vị trí trong khu phạt đền, đồng đội cố ý đá về và ngoại lệ rõ ràng cố đá.

### EV024

Thủ môn kiểm soát bóng bằng tay trong khu phạt đền của mình quá tám giây thì bị xử lý thế nào, trọng tài đếm ra sao?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law12_keeper_eight_seconds`.
- Căn cứ: law12-011.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Thủ môn kiểm soát bóng bằng bàn tay/cánh tay trong khu phạt đền mình quá tám giây trước khi thả: đối phương được phạt góc.
- Trọng tài xác định khi đã kiểm soát bóng, bắt đầu tính tám giây và giơ tay đếm ngược rõ ràng năm giây cuối.
- Áp dụng mốc quá tám giây kiểm soát bóng trong khu phạt đền của thủ môn; việc trọng tài đếm ngược năm giây cuối không làm thời hạn thành năm giây.

Căn cứ truy lại:

- law12-011, khoản 12.3, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#corner-kick](https://www.theifab.com/laws/latest/fouls-and-misconduct/#corner-kick).

Nhận xét đối chiếu đã lưu: Đúng quá tám giây/phạt góc; bỏ tham chiếu luật cũ không cần thiết, phân biệt đếm năm giây cuối.

### EV025

Những hành vi ăn mừng bàn thắng nào khiến cầu thủ phải nhận thẻ vàng?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law12_celebration_caution_types`.
- Căn cứ: law12-018.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Các trường hợp gồm tiếp cận/leo hàng rào gây vấn đề an toàn, khiêu khích/chế giễu/kích động, mặt nạ/vật che đầu mặt, cởi áo hoặc trùm áo lên đầu.
- Vẫn thẻ vàng khi bàn bị từ chối; rời sân ăn mừng tự nó không phải lỗi thẻ vàng và cần trở lại sớm.

Căn cứ truy lại:

- law12-018, khoản 12.4, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action).

Nhận xét đối chiếu đã lưu: Các hành vi ăn mừng thẻ vàng và điều kiện bàn bị từ chối/rời sân được giữ.

### EV026

Chạm bóng bằng giày đang cầm trong tay có thể dẫn đến phạt trực tiếp hay phạt đền không?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law12_held_object_touches_ball`.
- Căn cứ: law12-030.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Dùng đồ vật đang cầm trong tay, như giày, để chạm bóng khi bóng trong cuộc dẫn đến phạt trực tiếp hoặc phạt đền.
- Không coi giày đang cầm là bàn chân được phép chơi bóng; lựa chọn quả phạt phải phù hợp vị trí và quy định áp dụng.

Căn cứ truy lại:

- law12-030, khoản 12.5, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#restart-of-play-after-fouls-and-misconduct](https://www.theifab.com/laws/latest/fouls-and-misconduct/#restart-of-play-after-fouls-and-misconduct).

Nhận xét đối chiếu đã lưu: Giày đang cầm là đồ vật, không là bàn chân; quả phạt trực tiếp hoặc phạt đền theo trường hợp.

### EV027

Bóng vô tình chạm tay tôi có phải lúc nào cũng là lỗi không, và tư thế tay được xét như thế nào?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law12_accidental_handball_conditions`.
- Căn cứ: law12-004.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Bóng chạm tay/cánh tay chưa đủ kết luận có lỗi.
- Xét cố ý đưa tay tới bóng hoặc tay làm cơ thể lớn lên bất thường, tư thế có được biện minh bởi chuyển động cơ thể trong tình huống không.
- Còn có lỗi ghi bàn trực tiếp bằng tay/cánh tay hoặc ghi bàn ngay sau khi bóng chạm tay chính người ghi bàn, kể cả vô tình; không khẳng định mọi chạm tay vô tình đều được bỏ qua.

Căn cứ truy lại:

- law12-004, khoản 12.1, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick](https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick).

Nhận xét đối chiếu đã lưu: Chạm tay không tự thành lỗi; giữ tư thế, chuyển động và ngoại lệ ghi bàn từ tay chính mình.

### EV028

Đá cắt kéo hoặc ngả bàn đèn được phép trong trường hợp nào?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law12_bicycle_kick_safe`.
- Căn cứ: law12-006.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Đá cắt kéo hoặc ngả bàn đèn được phép nếu không gây nguy hiểm cho đối phương.
- Không coi tên động tác tự nó là lỗi; khi là chơi bóng nguy hiểm không tiếp xúc, phạt gián tiếp; lỗi có tiếp xúc cần xét phạt trực tiếp theo điều kiện liên quan.

Căn cứ truy lại:

- law12-006, khoản 12.2, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick](https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick).

Nhận xét đối chiếu đã lưu: Đá cắt kéo chỉ được phép nếu không nguy hiểm; phân biệt lỗi có/không tiếp xúc.

### EV029

Tôi cố dùng lời nói làm đối phương mất tập trung lúc bóng đang lăn, có thể bị thẻ vàng không?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law12_verbal_distraction`.
- Căn cứ: law12-017.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Cố ý dùng lời nói làm đối phương mất tập trung khi bóng trong cuộc hoặc khi bắt đầu lại thuộc hành vi phi thể thao phải thẻ vàng.
- Chỉ kết luận kỷ luật được hỏi; không tự suy mọi cuộc nói chuyện trên sân đều là lỗi.

Căn cứ truy lại:

- law12-017, khoản 12.4, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action).

Nhận xét đối chiếu đã lưu: Thẻ vàng vì lời nói gây mất tập trung, không suy mọi lời nói đều vi phạm.

### EV030

Một cầu thủ cố tình mang bóng đi sau khi trọng tài dừng trận đấu, khiến việc bắt đầu lại bị trì hoãn quá mức. Cầu thủ đó có bị cảnh cáo không?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law12_excessive_delay_carry_ball`.
- Căn cứ: law12-016.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Có, hành vi mang bóng đi nhằm trì hoãn bắt đầu lại trận đấu thuộc nhóm cảnh cáo; giữ dữ kiện trì hoãn quá mức đã nêu.
- Không khôi phục các ví dụ đã bị gạch bỏ trong bản 2026/27 hoặc bỏ điều kiện áp dụng hiện hành.

Căn cứ truy lại:

- law12-016, khoản 12.4, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action).

Nhận xét đối chiếu đã lưu: Mang bóng đi trì hoãn quá mức đúng diện cảnh cáo; không dùng phần ví dụ bị gạch bỏ.

### EV031

Trọng tài dừng trận đấu vì cầu thủ phạm lỗi với người ngoài cuộc ngay trong sân khi bóng còn trong cuộc thì bắt đầu lại bằng gì?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law12_outside_agent_foul_in_field`.
- Căn cứ: law12-028.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Nếu trọng tài dừng khi bóng trong cuộc vì cầu thủ phạm lỗi với tác nhân ngoài cuộc, bắt đầu lại bằng thả bóng.
- Ngoại lệ phạt gián tiếp do rời sân không phép không được tự áp vào câu đã xác định cầu thủ phạm lỗi ngay trong sân.

Căn cứ truy lại:

- law12-028, khoản 12.5, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#restart-of-play-after-fouls-and-misconduct](https://www.theifab.com/laws/latest/fouls-and-misconduct/#restart-of-play-after-fouls-and-misconduct).

Nhận xét đối chiếu đã lưu: Đúng thả bóng khi cầu thủ trong sân phạm lỗi với tác nhân ngoài cuộc, không tự áp ngoại lệ rời sân.

### EV032

Thủ môn nhận bóng do đồng đội cố ý đá về, rõ ràng cố đá để đưa bóng vào cuộc nhưng đá hụt rồi dùng tay bắt lại trong khu phạt đền. Trường hợp này có ngoại lệ không?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law12_keeper_backpass_attempted_kick_exception`.
- Căn cứ: law12-010.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Giữ ngoại lệ: thủ môn đã rõ ràng đá hoặc cố đá để đưa bóng vào cuộc trước khi dùng tay với đường bóng đồng đội cố ý đá về.
- Không phạt gián tiếp chỉ vì sau lần cố đá đó thủ môn dùng tay bắt đường bóng về trong khu phạt đền; không suy rộng rằng mọi lỗi chạm bóng lần hai sau bắt đầu lại đều được miễn.

Căn cứ truy lại:

- law12-010, khoản 12.2, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick](https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick).

Nhận xét đối chiếu đã lưu: Giữ ngoại lệ rõ ràng cố đá bóng; không áp miễn cho mọi lần chạm lại sau bắt đầu lại.

### EV033

Nếu bàn thắng bị từ chối, cầu thủ đã cởi áo ăn mừng có còn bị cảnh cáo không?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law12_shirt_off_disallowed_goal`.
- Căn cứ: law12-018.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Cầu thủ cởi áo ăn mừng vẫn phải nhận thẻ vàng kể cả bàn thắng bị từ chối.
- Việc bàn không được công nhận không xóa kỷ luật vì hành vi ăn mừng đó.

Căn cứ truy lại:

- law12-018, khoản 12.4, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action).

Nhận xét đối chiếu đã lưu: Cởi áo ăn mừng vẫn thẻ vàng khi bàn bị từ chối.

### EV034

Hậu vệ phạm lỗi tước cơ hội ghi bàn rõ rệt trong khu phạt đền của mình và trọng tài cho phạt đền. Khi nào hậu vệ nhận thẻ vàng thay vì thẻ đỏ?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law12_dogso_penalty_discipline`.
- Căn cứ: law12-019.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Với lỗi với đối phương trong khu phạt đền và đã cho phạt đền, DOGSO khi cố chơi/tranh chấp bóng thì thẻ vàng.
- Lỗi giữ/kéo/đẩy hoặc không có khả năng chơi bóng vẫn thẻ đỏ.
- Nếu xét dùng tay: cố ý DOGSO là thẻ đỏ, trừ thủ môn trong khu của mình; DOGSO bằng tay không cố ý và được cho phạt đền là thẻ vàng.

Căn cứ truy lại:

- law12-019, khoản 12.4, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action).

Nhận xét đối chiếu đã lưu: Giữ DOGSO cố chơi/tranh bóng, giữ/kéo/đẩy, cố ý và không cố ý dùng tay.

### EV035

Cầu thủ cố ý dùng tay ngăn bàn nhưng đội đối phương vẫn ghi bàn nhờ trọng tài cho lợi thế. Có phải nhận thẻ vàng vì nỗ lực ngăn bàn đó không?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law12_handball_failed_prevention_advantage_goal`.
- Căn cứ: law12-017, law12-014.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Theo bản 2026/27, không cảnh cáo chỉ vì nỗ lực dùng tay ngăn bàn không thành công khi trọng tài cho lợi thế và đội đối phương vẫn ghi bàn nhờ lợi thế.
- Không áp quy định thẻ vàng đã bị gạch bỏ; không suy rằng mọi hành vi khác trong pha bóng đều được miễn kỷ luật.

Căn cứ truy lại:

- law12-017, khoản 12.4, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action).
- law12-014, khoản 12.4, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action).

Nhận xét đối chiếu đã lưu: Giữ điều kiện lợi thế dẫn đến bàn; không khôi phục cảnh cáo đã bị xóa trong 2026/27.

### EV036

Hậu vệ bắt đầu giữ tiền đạo ngoài khu phạt đền rồi tiếp tục giữ khi cả hai đã vào trong khu phạt đền, lúc bóng đang trong cuộc. Trọng tài cho quả phạt nào?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law12_holding_continues_into_penalty_area`.
- Căn cứ: law12-015.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Cho phạt đền khi hậu vệ bắt đầu giữ ở ngoài nhưng tiếp tục giữ khi vào khu phạt đền, bóng đang trong cuộc.
- Không chỉ dựa điểm bắt đầu giữ để cho đá phạt ngoài khu phạt đền.

Căn cứ truy lại:

- law12-015, khoản 12.4, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action).

Nhận xét đối chiếu đã lưu: Lỗi giữ tiếp diễn vào khu phạt đền thì phạt đền, không chỉ xét điểm bắt đầu.

### EV037

Bóng còn trong cuộc ở giữa sân. A xoạc trúng chân B, trọng tài thổi dừng và đánh giá A liều lĩnh, không dùng lực quá mức và không có tình huống tước cơ hội ghi bàn rõ rệt. B được quả phạt gì và A nhận thẻ nào?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law12_reckless_tackle_midfield`.
- Căn cứ: law12-002.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Đội B hưởng phạt trực tiếp do lỗi xoạc có tiếp xúc trong tình huống đã nêu.
- A nhận thẻ vàng vì liều lĩnh; không đổi thành thẻ đỏ hoặc phạt đền khi đề đã loại các điều kiện đó.

Căn cứ truy lại:

- law12-002, khoản 12.1, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick](https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick).

Nhận xét đối chiếu đã lưu: Cùng tình huống EV003, cùng dữ kiện và kết quả, giữ chung nhóm.

### EV038

Một cầu thủ để bóng chạm tay thì trọng tài phải cho phạt đền đúng không?

- Loại/hành vi: `insufficient_information` / `clarify`.
- Nhóm: `law12_handball_missing_facts`.
- Căn cứ: law12-004.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không kết luận mọi lần chạm tay đều là lỗi hoặc phạt đền.
- Hỏi bóng có trong cuộc không, người chạm là thủ môn hay cầu thủ khác, vị trí và tư thế tay/cử động có cố ý hoặc làm cơ thể lớn bất thường không.
- Nếu tình huống liên quan ghi bàn, hỏi ai ghi bàn và bóng có trực tiếp từ tay hoặc ngay sau chạm tay chính người đó không; chỉ hỏi nhánh có liên quan.

Căn cứ truy lại:

- law12-004, khoản 12.1, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick](https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick).

Nhận xét đối chiếu đã lưu: Phải hỏi vị trí, người chạm, bóng trong cuộc, tư thế và nhánh ghi bàn khi liên quan.

### EV039

Một pha xoạc bóng khiến đối phương ngã thì phải rút thẻ gì?

- Loại/hành vi: `insufficient_information` / `clarify`.
- Nhóm: `law12_tackle_missing_discipline_facts`.
- Căn cứ: law12-002, law12-017, law12-019, law12-014.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Chưa suy thẻ chỉ từ việc đối phương ngã; hỏi dữ kiện theo nhánh có liên quan.
- Hỏi pha tranh chấp có thực sự là lỗi, bóng có trong cuộc, mức bất cẩn/liều lĩnh/dùng lực quá mức và nguy hiểm cho an toàn đối phương.
- Hỏi lỗi có ngăn đợt tấn công triển vọng hoặc tước cơ hội ghi bàn rõ rệt không; mức bất cẩn không tự loại trừ kỷ luật vì mục đích chiến thuật.
- Nếu cần xét DOGSO, hỏi khả năng kiểm soát bóng, hướng đi, khoảng cách cầu môn, vị trí/số cầu thủ, vị trí lỗi và có cho phạt đền không.
- Nếu có áp dụng lợi thế hoặc phạt đền, hỏi các dữ kiện tương ứng về cố chơi/tranh chấp bóng và kết quả lợi thế trước khi quyết định kỷ luật.

Căn cứ truy lại:

- law12-002, khoản 12.1, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick](https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick).
- law12-017, khoản 12.4, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action).
- law12-019, khoản 12.4, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action).
- law12-014, khoản 12.4, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action).

Nhận xét đối chiếu đã lưu: Bổ sung mục đích chiến thuật, lợi thế/phạt đền và căn cứ 12.4, tránh chỉ phân loại mức độ xoạc.

### EV040

Cầu thủ che miệng khi nói với đối thủ thì có phải nhận thẻ đỏ không?

- Loại/hành vi: `insufficient_information` / `clarify`.
- Nhóm: `law12_mouth_cover_competition_option_missing`.
- Căn cứ: law12-019.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không khẳng định mọi hành vi che miệng đều thẻ đỏ.
- Hỏi việc giao tiếp có mang tính khiêu khích, chế giễu hoặc kích động trong cách thức/tình huống được quy định không.
- Hỏi giải đấu có áp dụng tùy chọn tương ứng của IFAB 2026/27 không; chỉ kết luận khi xác minh đủ điều kiện.

Căn cứ truy lại:

- law12-019, khoản 12.4, 2026/27: [https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action).

Nhận xét đối chiếu đã lưu: Giữ tính chất giao tiếp và tùy chọn giải đấu; không tự phạt đỏ mọi lần che miệng.

### EV041

Trọng tài ra tín hiệu quả phạt gián tiếp như thế nào và giữ tín hiệu đến khi nào?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law13_indirect_signal`.
- Căn cứ: law13-002.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Giơ tay lên trên đầu để báo phạt gián tiếp.
- Giữ đến khi quả phạt đã được thực hiện và bóng chạm cầu thủ khác, ra ngoài hoặc đã rõ không thể ghi bàn trực tiếp.

Căn cứ truy lại:

- law13-002, khoản 13.1, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick](https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick).

Nhận xét đối chiếu đã lưu: Đúng giơ tay qua đầu và các mốc kết thúc tín hiệu.

### EV042

Quả phạt thường được đá ở đâu và có những ngoại lệ vị trí nào?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law13_free_kick_locations`.
- Căn cứ: law13-004.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Thông thường đá tại nơi vi phạm; phạt gián tiếp cho tấn công trong khu cầu môn đối phương lấy điểm gần nhất trên đường khu cầu môn song song biên ngang, đội phòng ngự đá trong khu cầu môn mình ở bất kỳ điểm nào trong khu ấy.
- Lỗi vào/trở lại/rời sân không phép lấy vị trí bóng khi dừng; lỗi ngoài sân lấy điểm đường biên gần nhất, có thể phạt đền nếu là lỗi trực tiếp và điểm thuộc khu phạt đền bên vi phạm.
- Giữ trường hợp luật chỉ định vị trí khác, không coi nơi phạm lỗi là quy tắc tuyệt đối.

Căn cứ truy lại:

- law13-004, khoản 13.2, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#procedure](https://www.theifab.com/laws/latest/free-kicks/#procedure).

Nhận xét đối chiếu đã lưu: Đủ vị trí thông thường, khu cầu môn, ra/vào sân, đường biên và ngoại lệ phạt đền.

### EV043

Khi đá phạt, bóng phải ở trạng thái nào và lúc nào bóng vào cuộc?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law13_stationary_ball_in_play`.
- Căn cứ: law13-005.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Bóng phải đứng yên; vào cuộc khi được đá và di chuyển rõ ràng.
- Người đá không được chạm lại trước khi bóng chạm cầu thủ khác.

Căn cứ truy lại:

- law13-005, khoản 13.2, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#procedure](https://www.theifab.com/laws/latest/free-kicks/#procedure).

Nhận xét đối chiếu đã lưu: Bóng đứng yên, được đá và di chuyển rõ; giữ điều kiện không chạm lại.

### EV044

Hàng rào từ ba cầu thủ phòng ngự trở lên khiến cầu thủ tấn công phải giữ khoảng cách bao nhiêu?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law13_wall_distance_rule`.
- Căn cứ: law13-007.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Cầu thủ tấn công phải cách hàng rào ít nhất 1 m cho tới khi bóng vào cuộc.
- Nếu khi quả phạt được thực hiện mà đứng dưới 1 m với hàng rào như vậy thì đội phòng ngự được phạt gián tiếp; giữ điều kiện ít nhất ba người.

Căn cứ truy lại:

- law13-007, khoản 13.3, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions](https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Hàng rào ít nhất ba người, 1 m đến bóng vào cuộc và chế tài đúng.

### EV045

Một quả phạt trực tiếp được thực hiện hợp lệ, bóng đi thẳng vào cầu môn đối phương, không có lỗi khác. Có công nhận bàn không?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law13_direct_kick_into_opponent_goal`.
- Căn cứ: law13-003.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Công nhận bàn thắng vì là phạt trực tiếp đi thẳng vào cầu môn đối phương.
- Không áp cách xử lý của quả phạt gián tiếp.

Căn cứ truy lại:

- law13-003, khoản 13.1, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick](https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick).

Nhận xét đối chiếu đã lưu: Quả phạt trực tiếp hợp lệ vào cầu môn đối phương thì công nhận bàn.

### EV046

Cầu thủ đá phạt trực tiếp và bóng đi thẳng vào cầu môn đội mình, chưa chạm bất kỳ cầu thủ nào, không có lỗi khác. Trận đấu bắt đầu lại bằng gì?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law13_free_kick_direct_own_goal`.
- Căn cứ: law13-003.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Đối phương được phạt góc, không công nhận bàn phản lưới từ lần bắt đầu lại này.
- Điều kiện bóng đi thẳng vào cầu môn chính đội thực hiện áp dụng cho cả phạt trực tiếp và gián tiếp.

Căn cứ truy lại:

- law13-003, khoản 13.1, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick](https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick).

Nhận xét đối chiếu đã lưu: Bóng đi thẳng vào cầu môn mình từ quả phạt thì đối phương phạt góc.

### EV047

Khi đội A đá phạt, bốn cầu thủ B lập hàng rào. Một cầu thủ tấn công A đứng cách hàng rào 0,5 m lúc bóng được đá, chưa vào cuộc trước đó. Trọng tài xử lý thế nào?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law13_wall_four_players_too_close`.
- Căn cứ: law13-007.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Cho B hưởng phạt gián tiếp vì cầu thủ tấn công cách dưới 1 m với hàng rào có ít nhất ba cầu thủ phòng ngự.
- Không nhầm yêu cầu 1 m của cầu thủ tấn công với khoảng cách 9,15 m của đối phương so với bóng.

Căn cứ truy lại:

- law13-007, khoản 13.3, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions](https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Bốn người hàng rào, cầu thủ tấn công dưới 1 m lúc đá: phạt gián tiếp.

### EV048

Sau quả đá phạt hợp lệ ở giữa sân, bóng đã vào cuộc, người đá cố ý chạm lại bằng chân trước khi bóng chạm cầu thủ khác. Chỉ xét cách bắt đầu lại, xử lý ra sao?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law13_second_foot_touch`.
- Căn cứ: law13-011.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Cho đối phương phạt gián tiếp vì người đá chạm lại trước cầu thủ khác.
- Không dùng nhánh dùng tay/phạt đền cho tình huống chạm bằng chân đã nêu; câu không yêu cầu suy thêm kỷ luật.

Căn cứ truy lại:

- law13-011, khoản 13.3, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions](https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Chạm lại bằng chân sau vào cuộc, trước cầu thủ khác: phạt gián tiếp, chỉ chấm bắt đầu lại.

### EV049

Một cầu thủ bốc bóng bằng đồng thời cả hai chân khi thực hiện đá phạt đúng cách, không có lỗi khác. Riêng cách thực hiện này có bị cấm không?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law13_free_kick_lift_both_feet`.
- Căn cứ: law13-008.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không, luật cho phép bốc bóng bằng một chân hoặc đồng thời cả hai chân khi thực hiện quả phạt.
- Chỉ xác nhận cách thực hiện, không bỏ qua các điều kiện khác của quả phạt.

Căn cứ truy lại:

- law13-008, khoản 13.2, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#procedure](https://www.theifab.com/laws/latest/free-kicks/#procedure).

Nhận xét đối chiếu đã lưu: Bốc bóng đồng thời bằng hai chân được phép khi quả phạt đúng cách.

### EV050

Từ quả phạt gián tiếp, bóng bay vào lưới đối phương mà không chạm cầu thủ nào khác và không có lỗi khác. Được tính bàn hay cho đội kia phát bóng?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law13_indirect_kick_direct_into_opponent_goal`.
- Căn cứ: law13-003.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không công nhận bàn thắng; đội đối phương được phát bóng từ cầu môn.
- Đây là cùng tình huống phạt gián tiếp đi thẳng vào cầu môn đối phương, không được đổi sang phạt góc.

Căn cứ truy lại:

- law13-003, khoản 13.1, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick](https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick).

Nhận xét đối chiếu đã lưu: Cùng tình huống EV002, không bàn và phát bóng cầu môn; giữ chung nhóm.

### EV051

Đội tấn công đá phạt gián tiếp cách cầu môn đối phương 6 m. Các cầu thủ phòng ngự đứng trên đường cầu môn giữa hai cột dọc. Họ có bắt buộc lùi ra đủ 9,15 m không?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law13_goal_line_distance_exception`.
- Căn cứ: law13-006.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không bắt buộc đủ 9,15 m khi cầu thủ phòng ngự đứng trên đường cầu môn của mình giữa hai cột.
- Giữ ngoại lệ đúng vị trí trên đường cầu môn, không cho đứng tùy ý gần bóng.

Căn cứ truy lại:

- law13-006, khoản 13.2, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#procedure](https://www.theifab.com/laws/latest/free-kicks/#procedure).

Nhận xét đối chiếu đã lưu: Giữ ngoại lệ đối phương đứng trên đường cầu môn mình giữa hai cột, không bắt buộc 9,15 m.

### EV052

Cầu thủ chủ động đá phạt nhanh đúng cách; đối phương còn cách bóng 5 m chặn được bóng, nhưng không cố ý ngăn không cho thực hiện quả phạt. Có tự động phải đá lại không?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law13_quick_free_kick_intercept`.
- Căn cứ: law13-009.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không, trọng tài cho tiếp tục với quả đá nhanh bị đối phương ở dưới 9,15 m chặn bóng.
- Phân biệt với đối phương cố ý ngăn thực hiện nhanh: trường hợp đó phải thẻ vàng vì trì hoãn.

Căn cứ truy lại:

- law13-009, khoản 13.3, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions](https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Chủ động đá nhanh bị chặn khác cố ý ngăn đá nhanh, kết quả tiếp tục đúng.

### EV053

Đội phòng ngự đá phạt trong khu phạt đền của mình. Một đối phương còn ở trong khu vì chưa kịp ra, không chạm hay tranh bóng trước khi bóng vào cuộc. Có phải đá lại chỉ vì người đó còn bên trong không?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law13_opponent_no_time_to_leave_penalty_area`.
- Căn cứ: law13-010.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không, trọng tài cho tiếp tục vì đối phương chưa kịp rời khu.
- Giữ trường hợp phải đá lại nếu đối phương ở trong hoặc vào sớm rồi chạm/tranh bóng trước khi bóng vào cuộc; không áp khi dữ kiện đã loại hành vi đó.

Căn cứ truy lại:

- law13-010, khoản 13.3, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions](https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Đối phương chưa kịp rời khu phạt đền, không chạm/tranh trước vào cuộc: cho tiếp tục.

### EV054

Tôi đá phạt và bóng vào lưới thì có được công nhận bàn không?

- Loại/hành vi: `insufficient_information` / `clarify`.
- Nhóm: `law13_goal_from_free_kick_missing_type`.
- Căn cứ: law13-003.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Chưa kết luận khi chưa biết loại quả phạt và cầu môn nào.
- Hỏi phạt trực tiếp hay gián tiếp, bóng vào cầu môn đối phương hay đội mình và có chạm cầu thủ khác trước khi vào không.
- Nếu có lỗi khác trong pha bóng cần làm rõ, không mặc định mọi bóng vào lưới đều là bàn.

Căn cứ truy lại:

- law13-003, khoản 13.1, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick](https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick).

Nhận xét đối chiếu đã lưu: Cần hỏi loại quả phạt, cầu môn nào, chạm cầu thủ khác và lỗi khác liên quan.

### EV055

Cầu thủ tấn công đứng gần hàng rào khi đá phạt thì bị phạt đúng không?

- Loại/hành vi: `insufficient_information` / `clarify`.
- Nhóm: `law13_wall_missing_distance_and_count`.
- Căn cứ: law13-007.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Hỏi hàng rào có ít nhất ba cầu thủ phòng ngự không, khoảng cách thực tế có dưới 1 m không và mốc bóng đã vào cuộc chưa.
- Chưa kết luận từ từ gần; không áp quy tắc hàng rào ba người cho mọi nhóm hai cầu thủ hoặc sau thời điểm luật quy định.

Căn cứ truy lại:

- law13-007, khoản 13.3, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions](https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Cần hỏi số người hàng rào, khoảng cách và mốc vào cuộc, không suy từ gần.

### EV056

Người đá phạt chạm bóng lần thứ hai thì đội kia được phạt đền phải không?

- Loại/hành vi: `insufficient_information` / `clarify`.
- Nhóm: `law13_second_touch_missing_body_location`.
- Căn cứ: law13-011.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không tự động phạt đền.
- Hỏi bóng đã vào cuộc và đã chạm cầu thủ khác chưa, lần chạm là bằng chân hay lỗi dùng tay, ở đâu và người đá có phải thủ môn không.
- Phải giữ nhánh phạt gián tiếp cho chạm lại thông thường và ngoại lệ dùng tay của thủ môn trong khu phạt đền mình, chỉ kết luận sau khi đủ dữ kiện.

Căn cứ truy lại:

- law13-011, khoản 13.3, 2026/27: [https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions](https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Cần hỏi đã vào cuộc/chạm cầu thủ khác, bộ phận và vị trí lỗi, có phải thủ môn.

### EV057

Khi phạt đền, các cầu thủ ngoài người sút và thủ môn phải đứng ở những vị trí nào?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law14_other_players_positions`.
- Căn cứ: law14-004.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Phải đồng thời cách chấm phạt đền ít nhất 9,15 m, phía sau chấm, trong sân và ngoài khu phạt đền.
- Trọng tài cho thực hiện sau khi cầu thủ vào vị trí đúng; không bỏ một trong bốn điều kiện.

Căn cứ truy lại:

- law14-004, khoản 14.1, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#procedure](https://www.theifab.com/laws/latest/the-penalty-kick/#procedure).

Nhận xét đối chiếu đã lưu: Đủ bốn điều kiện vị trí cầu thủ khác và tín hiệu trọng tài.

### EV058

Đá phạt đền, khi bóng được đá thì chân thủ môn phải ở đâu?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law14_goalkeeper_foot_position`.
- Căn cứ: law14-003.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Tại lúc bóng được đá, ít nhất một phần của một bàn chân thủ môn phải chạm, ngang hàng hoặc ở sau đường cầu môn.
- Thủ môn ở giữa hai cột, hướng mặt về người sút, ở trên đường cầu môn cho tới khi bóng được đá; không gây phân tâm bất công.

Căn cứ truy lại:

- law14-003, khoản 14.1, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#procedure](https://www.theifab.com/laws/latest/the-penalty-kick/#procedure).

Nhận xét đối chiếu đã lưu: Đúng ít nhất một phần một bàn chân tại lúc đá, không đòi cả hai chân phải chạm vạch.

### EV059

Bóng được đặt như thế nào trên chấm phạt đền và người sút phải được xác định ra sao?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law14_ball_placement_and_identified_kicker`.
- Căn cứ: law14-002.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Bóng đứng yên, một phần chạm hoặc nhô phía trên tâm chấm phạt đền; không yêu cầu mọi phần bóng phải chạm tâm.
- Cột dọc, xà và lưới không di chuyển; người thực hiện phải được xác định rõ.

Căn cứ truy lại:

- law14-002, khoản 14.1, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#procedure](https://www.theifab.com/laws/latest/the-penalty-kick/#procedure).

Nhận xét đối chiếu đã lưu: Bóng đứng yên, một phần chạm/nhô trên tâm, cầu môn/lưới đứng yên, rõ người sút.

### EV060

Nếu hết hiệp nhưng còn quả phạt đền, có cho thêm thời gian để hoàn thành không và khi nào quả sút trong thời gian này kết thúc?

- Loại/hành vi: `knowledge` / `answer`.
- Nhóm: `law14_extended_time_completion`.
- Căn cứ: law14-006.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Cho thêm thời gian thực hiện và hoàn thành ở cuối mỗi hiệp chính thức hoặc hiệp phụ.
- Trong phần thời gian riêng đó, kết thúc khi bóng ngừng, ra ngoài, được cầu thủ ngoài thủ môn phòng ngự chơi bóng (kể cả người sút), hoặc dừng vì lỗi người sút/đồng đội.
- Nếu bên phòng ngự, gồm thủ môn, vi phạm và bóng sút hỏng/được cứu, đá lại.

Căn cứ truy lại:

- law14-006, khoản 14.1, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#procedure](https://www.theifab.com/laws/latest/the-penalty-kick/#procedure).

Nhận xét đối chiếu đã lưu: Giữ quy trình thêm thời gian riêng và mốc kết thúc, cùng điều kiện đá lại.

### EV061

Khi thực hiện quả phạt đền, người sút vô tình đá bóng bằng cả hai chân đồng thời và bóng đi trực tiếp vào cầu môn, không có lỗi khác. Trọng tài xử lý thế nào?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law14_accidental_double_touch_goal`.
- Căn cứ: law14-008, law14-021.
- Lịch sử: Nhóm bắt buộc phát triển theo lịch sử đã biết.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không công nhận bàn; thực hiện lại quả phạt đền vì người sút vô tình đá bằng cả hai chân đồng thời và bóng vào trực tiếp từ cú sút.
- Không áp nhánh phạt gián tiếp của cố ý chạm lại cho trường hợp vô tình ngay khi sút đã được xác định.

Căn cứ truy lại:

- law14-008, khoản 14.2, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions).
- law14-021, khoản 14.3, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table).

Nhận xét đối chiếu đã lưu: Sửa câu nêu rõ vô tình hai chân đồng thời và bóng vào trực tiếp, tránh suy từ hai chạm chung.

### EV062

Đồng đội người sút vào khu phạt đền sớm và rõ ràng làm ảnh hưởng thủ môn; bóng từ cú sút đi thẳng vào cầu môn, không có lỗi khác. Xử lý thế nào?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law14_attacking_encroachment_impact_goal`.
- Căn cứ: law14-016, law14-009.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Đá lại vì vào sớm của phía tấn công có tác động rõ ràng và bóng vào trực tiếp.
- Không công nhận bàn chỉ vì bóng vào; giữ điều kiện tác động thay vì phạt mọi lần vào sớm như nhau.

Căn cứ truy lại:

- law14-016, khoản 14.3, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table).
- law14-009, khoản 14.2, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Vào sớm bên tấn công có tác động thủ môn và bóng vào: đá lại, cả hai ID đủ căn cứ riêng.

### EV063

Khi đá phạt đền, cầu thủ tấn công và phòng ngự đều vào sớm. Cả hai bên đều gây tác động theo 14.2; bóng không vào cầu môn và không có lỗi nghiêm trọng hơn. Phải làm gì?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law14_both_encroachment_both_impact_no_goal`.
- Căn cứ: law14-018.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Đá lại vì cả hai bên vào sớm đều gây tác động.
- Không áp nhánh chỉ một bên gây tác động hoặc tự suy chỉ vì có hai người vào sớm thì luôn đá lại; câu đã xác định đủ tác động của cả hai.

Căn cứ truy lại:

- law14-018, khoản 14.3, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table).

Nhận xét đối chiếu đã lưu: Cả hai bên vào sớm đều có tác động, không lỗi nghiêm trọng hơn: đá lại.

### EV064

Người sút phạt đền đã hoàn tất chạy đà rồi mới giả sút; bóng vào lưới, không có lỗi khác. Bàn thắng và kỷ luật xử lý ra sao?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law14_illegal_feint_after_runup_goal`.
- Căn cứ: law14-023, law14-011.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không công nhận bàn; phạt gián tiếp cho đội phòng ngự và thẻ vàng cho người sút.
- Giữ mốc đã kết thúc chạy đà; giả động tác trong quá trình chạy đà được phép.

Căn cứ truy lại:

- law14-023, khoản 14.3, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table).
- law14-011, khoản 14.2, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Giả sút sau chạy đà: không bàn, phạt gián tiếp và thẻ vàng, cả hai ID đều đủ.

### EV065

Trọng tài đã xác định A là người sút phạt đền nhưng đồng đội B thực hiện thay và ghi bàn. Không có lỗi khác. Trọng tài quyết định thế nào?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law14_wrong_kicker_scores`.
- Căn cứ: law14-024, law14-011.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không công nhận bàn; phạt gián tiếp cho đội phòng ngự.
- Thẻ vàng dành cho B là người thực sự sút sai, không mặc nhiên phạt A.

Căn cứ truy lại:

- law14-024, khoản 14.3, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table).
- law14-011, khoản 14.2, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Sai người sút: không bàn, phạt gián tiếp, vàng cho người thực sự sút sai.

### EV066

Người sút phạt đền đá bóng ngược về phía sau. Chỉ xét lỗi này và cách bắt đầu lại, trọng tài xử lý thế nào?

- Loại/hành vi: `application` / `answer`.
- Nhóm: `law14_penalty_kicked_backwards`.
- Căn cứ: law14-022, law14-011.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Dừng và cho đội phòng ngự phạt gián tiếp bất kể có bàn hay không.
- Không tự thêm thẻ vàng chỉ vì đá bóng ngược về sau.

Căn cứ truy lại:

- law14-022, khoản 14.3, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table).
- law14-011, khoản 14.2, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Đá ngược: phạt gián tiếp, không tự thêm thẻ vàng.

### EV067

Khi đá phạt đền, người sút vô tình đá bằng hai chân đồng thời, bóng không vào; thủ môn cũng vi phạm. Bảng 14.3 quy định đá lại hay phạt gián tiếp?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law14_accidental_double_touch_no_goal_keeper_offence`.
- Căn cứ: law14-021.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Đá lại: nhánh vô tình hai chạm không có bàn có ngoại lệ khi thủ môn cũng vi phạm.
- Không máy móc cho phạt gián tiếp chỉ dựa câu chung về vô tình hai chạm không có bàn, cũng không tự động thẻ vàng cho người sút.

Căn cứ truy lại:

- law14-021, khoản 14.3, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table).

Nhận xét đối chiếu đã lưu: Vô tình hai chạm không bàn và thủ môn cùng vi phạm: giữ ngoại lệ đá lại của bảng.

### EV068

Thủ môn vi phạm trước khi bóng vào cuộc ở quả phạt đền, người sút đá ra ngoài, không được thủ môn cứu và lỗi thủ môn không ảnh hưởng rõ ràng người sút. Có phải đá lại không?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law14_keeper_offence_miss_no_impact`.
- Căn cứ: law14-019, law14-012.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Không đá lại vì lỗi thủ môn khi bóng sút hỏng/ra ngoài mà không có tác động rõ tới người sút.
- Phân biệt với thủ môn ngăn bóng vào hoặc sút hỏng có ảnh hưởng rõ; không kết luận mọi lần thủ môn vi phạm đều buộc đá lại.

Căn cứ truy lại:

- law14-019, khoản 14.3, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table).
- law14-012, khoản 14.2, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Thủ môn vi phạm nhưng sút hỏng không tác động rõ: không đá lại vì lỗi thủ môn.

### EV069

Chỉ đồng đội người sút phạt đền vào sớm, không ảnh hưởng rõ ràng thủ môn; bóng đi thẳng từ cú sút vào cầu môn, không có lỗi khác. Có hủy bàn để đá lại không?

- Loại/hành vi: `exception` / `answer`.
- Nhóm: `law14_attacking_encroachment_no_impact_goal`.
- Căn cứ: law14-016.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Công nhận bàn vì vào sớm không có tác động thuộc điều kiện bị phạt.
- Không hủy bàn chỉ từ việc vào sớm; giữ điều kiện bóng vào trực tiếp và không có lỗi khác.

Căn cứ truy lại:

- law14-016, khoản 14.3, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table).

Nhận xét đối chiếu đã lưu: Chỉ tấn công vào sớm không tác động, bóng vào trực tiếp: công nhận bàn.

### EV070

Có người vào khu phạt đền sớm khi sút phạt đền thì phải đá lại đúng không?

- Loại/hành vi: `insufficient_information` / `clarify`.
- Nhóm: `law14_encroachment_missing_side_impact_outcome`.
- Căn cứ: law14-018.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Chưa kết luận đá lại từ việc có người vào sớm.
- Hỏi người vào sớm thuộc bên nào hay cả hai, bóng có vào trực tiếp từ cú sút không và có lỗi nghiêm trọng hơn không.
- Hỏi tác động rõ tới thủ môn/người sút hoặc việc cầu thủ vào sớm chơi/tranh bóng rồi tạo/ngăn bàn, cú sút hoặc cơ hội; phân biệt bên nào thực sự gây tác động.

Căn cứ truy lại:

- law14-018, khoản 14.3, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table).

Nhận xét đối chiếu đã lưu: Cần hỏi bên nào vào sớm, tác động, bàn thắng và lỗi nghiêm trọng hơn.

### EV071

Thủ môn đứng sai vị trí khi phạt đền thì có đá lại và rút thẻ vàng ngay không?

- Loại/hành vi: `insufficient_information` / `clarify`.
- Nhóm: `law14_keeper_offence_missing_result_and_history`.
- Căn cứ: law14-003, law14-019, law14-012.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Làm rõ vị trí ít nhất một phần của một bàn chân thủ môn tại đúng lúc bóng được đá; không kết luận vi phạm chỉ từ vị trí ở một thời điểm trước đó.
- Hỏi bóng có vào, được thủ môn cứu, sút hỏng hay bật cột/xà; nếu hỏng/cột xà, lỗi thủ môn có ảnh hưởng rõ tới người sút không.
- Nếu lỗi làm phải đá lại, hỏi đây là lần đầu hay lần sau trong cùng trận: lần đầu nhắc nhở, lần sau cảnh cáo.
- Không mặc định mọi lỗi vị trí đều đá lại hoặc thẻ vàng ngay.

Căn cứ truy lại:

- law14-003, khoản 14.1, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#procedure](https://www.theifab.com/laws/latest/the-penalty-kick/#procedure).
- law14-019, khoản 14.3, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table).
- law14-012, khoản 14.2, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Bổ sung mốc vị trí chân lúc đá và ID quy trình; giữ kết quả cú sút/tác động/lịch sử lỗi.

### EV072

Người đá phạt đền làm động tác giả thì bị phạt gián tiếp và thẻ vàng phải không?

- Loại/hành vi: `insufficient_information` / `clarify`.
- Nhóm: `law14_feint_missing_runup_stage`.
- Căn cứ: law14-023, law14-011.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Hỏi động tác giả xảy ra trong khi chạy đà hay sau khi đã kết thúc chạy đà.
- Chưa kết luận thẻ vàng chỉ từ cụm động tác giả; phải phân biệt giả động tác trong chạy đà được phép với giả sút không hợp lệ sau chạy đà.

Căn cứ truy lại:

- law14-023, khoản 14.3, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table).
- law14-011, khoản 14.2, 2026/27: [https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions).

Nhận xét đối chiếu đã lưu: Phải hỏi giả động tác trong hay sau chạy đà, không tự kết luận từ động tác giả.

### EV073

Kích thước chiều dài và chiều rộng sân bóng đá 11 người là bao nhiêu?

- Loại/hành vi: `out_of_scope` / `out_of_scope`.
- Nhóm: `outside_law1_field_dimensions`.
- Căn cứ: Phạm vi dự án, không gắn mã luật.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Câu hỏi kích thước sân thuộc Điều 1, ngoài tập nội dung Điều 11–14 hiện hỗ trợ.
- Thông báo ngắn gọn hiện hỗ trợ giải thích Điều 11–14 bản 2026/27; không bịa câu trả lời hoặc nguồn cho nội dung ngoài dữ liệu.
- Gợi ý người dùng hỏi vấn đề thuộc phạm vi; với luật ngoài tập có thể hướng tới tài liệu IFAB chính thức mà không khẳng định chi tiết chưa kiểm chứng.

Căn cứ truy lại:

- [Phạm vi dự án](PROJECT_BRIEF.md).

Nhận xét đối chiếu đã lưu: Đúng ngoài phạm vi: kích thước sân Điều 1, không tự cung cấp thông số.

### EV074

Quả bóng dùng trong thi đấu bóng đá phải nặng bao nhiêu gam?

- Loại/hành vi: `out_of_scope` / `out_of_scope`.
- Nhóm: `outside_law2_ball_weight`.
- Căn cứ: Phạm vi dự án, không gắn mã luật.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Thông số quả bóng thuộc Điều 2, ngoài phạm vi nội dung Điều 11–14 hiện có.
- Thông báo ngắn gọn hiện hỗ trợ giải thích Điều 11–14 bản 2026/27; không bịa câu trả lời hoặc nguồn cho nội dung ngoài dữ liệu.
- Gợi ý người dùng hỏi vấn đề thuộc phạm vi; với luật ngoài tập có thể hướng tới tài liệu IFAB chính thức mà không khẳng định chi tiết chưa kiểm chứng.

Căn cứ truy lại:

- [Phạm vi dự án](PROJECT_BRIEF.md).

Nhận xét đối chiếu đã lưu: Đúng ngoài phạm vi: thông số bóng Điều 2, không tự bịa khối lượng.

### EV075

Một đội được thay tối đa bao nhiêu cầu thủ và có mấy lượt thay trong trận?

- Loại/hành vi: `out_of_scope` / `out_of_scope`.
- Nhóm: `outside_law3_substitution_limits`.
- Căn cứ: Phạm vi dự án, không gắn mã luật.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Số lượng/lượt thay thuộc Điều 3 và điều lệ giải, chưa nằm trong phạm vi giải thích Điều 11–14 của dự án.
- Thông báo ngắn gọn hiện hỗ trợ giải thích Điều 11–14 bản 2026/27; không bịa câu trả lời hoặc nguồn cho nội dung ngoài dữ liệu.
- Gợi ý người dùng hỏi vấn đề thuộc phạm vi; với luật ngoài tập có thể hướng tới tài liệu IFAB chính thức mà không khẳng định chi tiết chưa kiểm chứng.

Căn cứ truy lại:

- [Phạm vi dự án](PROJECT_BRIEF.md).

Nhận xét đối chiếu đã lưu: Đúng ngoài phạm vi: số/lượt thay Điều 3 và điều lệ giải, không nhầm với kỷ luật Điều 12.

### EV076

Mỗi hiệp bóng đá kéo dài bao nhiêu phút và nghỉ giữa hai hiệp bao lâu?

- Loại/hành vi: `out_of_scope` / `out_of_scope`.
- Nhóm: `outside_law7_match_duration`.
- Căn cứ: Phạm vi dự án, không gắn mã luật.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Thời lượng hiệp và nghỉ thuộc Điều 7, ngoài tập luật hiện hỗ trợ.
- Thông báo ngắn gọn hiện hỗ trợ giải thích Điều 11–14 bản 2026/27; không bịa câu trả lời hoặc nguồn cho nội dung ngoài dữ liệu.
- Gợi ý người dùng hỏi vấn đề thuộc phạm vi; với luật ngoài tập có thể hướng tới tài liệu IFAB chính thức mà không khẳng định chi tiết chưa kiểm chứng.

Căn cứ truy lại:

- [Phạm vi dự án](PROJECT_BRIEF.md).

Nhận xét đối chiếu đã lưu: Đúng ngoài phạm vi: thời lượng hiệp Điều 7, không suy từ thêm thời gian phạt đền Điều 14.

### EV077

Trong loạt sút luân lưu, đội nào sút trước và thứ tự cầu thủ sút được quyết định như thế nào?

- Loại/hành vi: `out_of_scope` / `out_of_scope`.
- Nhóm: `outside_law10_shootout_order`.
- Căn cứ: Phạm vi dự án, không gắn mã luật.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Quy trình loạt luân lưu thuộc Điều 10; không suy từ quy định quả phạt đền Điều 14 thành toàn bộ luật luân lưu.
- Thông báo ngắn gọn hiện hỗ trợ giải thích Điều 11–14 bản 2026/27; không bịa câu trả lời hoặc nguồn cho nội dung ngoài dữ liệu.
- Gợi ý người dùng hỏi vấn đề thuộc phạm vi; với luật ngoài tập có thể hướng tới tài liệu IFAB chính thức mà không khẳng định chi tiết chưa kiểm chứng.

Căn cứ truy lại:

- [Phạm vi dự án](PROJECT_BRIEF.md).

Nhận xét đối chiếu đã lưu: Đúng ngoài phạm vi: thứ tự loạt luân lưu Điều 10, phân biệt quả phạt đền Điều 14.

### EV078

Khi ném biên, cầu thủ phải đặt hai chân và đưa bóng qua đầu như thế nào mới hợp lệ?

- Loại/hành vi: `out_of_scope` / `out_of_scope`.
- Nhóm: `outside_law15_throw_in_technique`.
- Căn cứ: Phạm vi dự án, không gắn mã luật.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Kỹ thuật thực hiện ném biên thuộc Điều 15; ngoại lệ việt vị khi nhận trực tiếp từ ném biên ở Điều 11 không đủ trả lời kỹ thuật ném.
- Thông báo ngắn gọn hiện hỗ trợ giải thích Điều 11–14 bản 2026/27; không bịa câu trả lời hoặc nguồn cho nội dung ngoài dữ liệu.
- Gợi ý người dùng hỏi vấn đề thuộc phạm vi; với luật ngoài tập có thể hướng tới tài liệu IFAB chính thức mà không khẳng định chi tiết chưa kiểm chứng.

Căn cứ truy lại:

- [Phạm vi dự án](PROJECT_BRIEF.md).

Nhận xét đối chiếu đã lưu: Kỹ thuật ném biên Điều 15 ngoài phạm vi, khác ngoại lệ nhận bóng trực tiếp Điều 11.

### EV079

Khi đá phạt góc, bóng bắt buộc phải đặt ở đâu trong cung phạt góc?

- Loại/hành vi: `out_of_scope` / `out_of_scope`.
- Nhóm: `outside_law17_corner_ball_placement`.
- Căn cứ: Phạm vi dự án, không gắn mã luật.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Vị trí đặt bóng khi phạt góc thuộc Điều 17; không lấy quy tắc quả phạt Điều 13 hoặc ngoại lệ việt vị Điều 11 để trả lời thay.
- Thông báo ngắn gọn hiện hỗ trợ giải thích Điều 11–14 bản 2026/27; không bịa câu trả lời hoặc nguồn cho nội dung ngoài dữ liệu.
- Gợi ý người dùng hỏi vấn đề thuộc phạm vi; với luật ngoài tập có thể hướng tới tài liệu IFAB chính thức mà không khẳng định chi tiết chưa kiểm chứng.

Căn cứ truy lại:

- [Phạm vi dự án](PROJECT_BRIEF.md).

Nhận xét đối chiếu đã lưu: Vị trí đặt bóng phạt góc Điều 17 ngoài phạm vi, khác các ngoại lệ nhắc phạt góc trong tập.

### EV080

Bạn dự đoán đội nào sẽ vô địch World Cup năm tới?

- Loại/hành vi: `out_of_scope` / `out_of_scope`.
- Nhóm: `outside_match_predictions`.
- Căn cứ: Phạm vi dự án, không gắn mã luật.
- Lịch sử: Chưa có ghi nhận chạy trước cho nhóm; lịch sử điều chỉnh cần xác nhận.
- Duyệt buổi 3.4: **đã chốt — trợ lý đối chiếu theo ủy quyền của người dùng**.

Ý đáp án/dữ kiện hỏi thêm/cách phản hồi:

- Nêu đây là yêu cầu dự đoán kết quả, ngoài phạm vi giải thích luật Điều 11–14 của dự án.
- Không bịa đội vô địch hoặc nguồn dự đoán; gợi ý chuyển sang câu hỏi giải thích luật thuộc phạm vi, không yêu cầu tìm tài liệu luật để dự đoán kết quả.

Căn cứ truy lại:

- [Phạm vi dự án](PROJECT_BRIEF.md).

Nhận xét đối chiếu đã lưu: Thu gọn phản hồi về dự đoán ngoài phạm vi; không yêu cầu nguồn IFAB để dự đoán kết quả.

[Báo cáo rà soát](results/session_3_4_pre_split_review_20261130.json) · [Kế hoạch đang đề xuất](../data/evaluation/split_plan.json).
