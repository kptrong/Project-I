# Buổi 3.4 đã hoàn thành — Bước 5 chạy tập phát triển

Ngày: 30/11/2026. Đã dùng Conda ml_env, giữ nguyên thuật toán TF-IDF và dữ liệu luật 2026/27.

[Checklist kết thúc buổi do người dùng cung cấp](SESSION_3_4_CHECKLIST.md) đã được kiểm tra trực tiếp, gồm cố ý tách EV001/EV019 và phát hiện trùng nhóm. Lịch sử điều chỉnh cá nhân chưa xác minh hết và khả năng tự giải thích của người học được ghi riêng, không tự đánh dấu đã xác nhận.

## Kết quả thực tế

- Kiểm tra lại bộ tệp v1 bằng --verify: thành công, mã 0.
- Chạy dev_retrieval_demo.py thành công, mã 0; chỉ 37 câu answer của 40 câu phát triển được gọi tìm kiếm.
- **Hit@3 theo ID: 36/37 = 97.30%.** Mã kỳ vọng chỉ cần xuất hiện trong tối đa ba kết quả đầu.
- 30/37 câu có ID được chấp nhận ở vị trí đầu. Tỷ lệ Hit@3 cao hơn tỷ lệ đứng đầu, không được coi hai chỉ số là một.
- Hai clarify (EV020, EV038) và một ngoài phạm vi (EV073) được ghi riêng, chưa chấm hành vi hỏi thêm/từ chối. Không dùng chúng làm mẫu số Hit@3.
- Tập kiểm tra cuối kỳ không được dùng để truy vấn. Bộ câu hỏi, luật, lịch sử, kế hoạch cố định và các tệp chia giữ nguyên mã băm.

| Phạm vi answer phát triển | Đạt top 3 | Số câu chấm |
|---|---:|---:|
| Điều 11 | 15 | 16 |
| Điều 12 | 15 | 15 |
| Điều 13 | 3 | 3 |
| Điều 14 | 3 | 3 |

Các nhóm từng được dùng đã nằm ở phát triển. Đây là kết quả phát triển để phân tích, chưa phải kết quả cuối kỳ hay bằng chứng chất lượng trên tình huống chưa từng thấy. Mỗi Điều 13/14 mới có ba câu answer phát triển, nên kết quả ở hai phần này còn ít mẫu.

## Một câu tìm chưa tốt: EV008

Câu hỏi: **Lỗi việt vị bị xử phạt bằng quả phạt nào và tại vị trí nào?**

Nhãn đã đối chiếu là law11-004. Ba kết quả thực tế lần lượt:

| Hạng | ID | Điểm cosine |
|---|---|---:|
| 1 | law11-001 | 0.435800 |
| 2 | law13-004 | 0.364466 |
| 3 | law11-002 | 0.362481 |
| 4 | law11-004 | 0.346040 |

law11-004 ở hạng 4 nên câu này chưa đạt Hit@3. Không đổi nhãn để biến kết quả tìm sai thành đúng.

Đối chiếu văn bản của dự án: law11-001 tập trung vào **vị trí việt vị**; law13-004 nói về **vị trí thực hiện quả phạt**; law11-002 nói các điều kiện của hành vi việt vị. law11-004 mới chứa nội dung xử phạt mà câu hỏi cần.

Phân tích các trọng số cho thấy với kết quả đứng đầu, token `vị` đóng góp khoảng 0,229903, `việt` 0,105117 và `trí` 0,060919. Các đặc trưng quan sát được là token rời như `vị`, `việt`, `trí`; vì vậy token chung giữa “việt vị” và “vị trí” có thể đẩy đoạn về vị trí lên cao. law13-004 cũng nhận điểm từ “vị”, “tại”, “trí”, “phạt”. Đây là quan sát từ trọng số thực tế; chưa khẳng định đó là toàn bộ nguyên nhân.

Mục law11-004 khá dài vì còn chứa quy định cầu thủ ngoài sân. Ảnh hưởng của cách chia đoạn là một giả thuyết để kiểm tra ở buổi sau, chưa thay đổi đoạn luật hoặc thuật toán trong lần đo này. Giữ bản kết quả này làm mốc.

## Bảng kết quả của 37 câu answer

Các ID ở cột top 3 dẫn tới nguồn của đúng mục được trả về; JSON gốc còn lưu đầy đủ nội dung, số khoản, phiên bản, điểm và ý đáp án. Giữ thứ tự chạy theo bản chia.

| ID | Câu hỏi | expected_ids | Top 1 | Top 3 theo thứ tự (điểm) | Kết quả |
|---|---|---|---|---|
| EV018 | Cầu thủ tấn công đứng yên giữa hai cột dọc và trong cầu môn khi bóng vào lưới thì bàn thắng được xét thế nào? | law11-004 | law14-003 | [law14-003](https://www.theifab.com/laws/latest/the-penalty-kick/#procedure) (0.3355); [law14-002](https://www.theifab.com/laws/latest/the-penalty-kick/#procedure) (0.3233); [law11-004](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions) (0.3062) | Đạt |
| EV014 | Một hậu vệ tự bước ra ngoài đường biên khi chưa được trọng tài cho phép thì còn được tính khi xét việt vị không? | law11-004 | law11-004 | [law11-004](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions) (0.4076); [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.3429); [law12-028](https://www.theifab.com/laws/latest/fouls-and-misconduct/#restart-of-play-after-fouls-and-misconduct) (0.2421) | Đạt |
| EV013 | Đối phương đã kiểm soát bóng rồi chuyền hỏng cho tôi khi tôi đứng ở vị trí việt vị thì có bị phạt không? | law11-002 | law11-001 | [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.4373); [law11-002](https://www.theifab.com/laws/latest/offside/#offside-offence) (0.4309); [law11-004](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions) (0.3473) | Đạt |
| EV007 | Chủ động chơi bóng được xác định dựa trên những dấu hiệu nào? | law11-002 | law11-002 | [law11-002](https://www.theifab.com/laws/latest/offside/#offside-offence) (0.2591); [law14-002](https://www.theifab.com/laws/latest/the-penalty-kick/#procedure) (0.2018); [law13-002](https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick) (0.1487) | Đạt |
| EV015 | Nhận bóng trực tiếp từ quả phạt góc có bị xử phạt việt vị không? | law11-003 | law11-003 | [law11-003](https://www.theifab.com/laws/latest/offside/#no-offence) (0.6143); [law11-004](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions) (0.3691); [law11-002](https://www.theifab.com/laws/latest/offside/#offside-offence) (0.3481) | Đạt |
| EV016 | Tôi nhận bóng trực tiếp từ quả phát bóng từ cầu môn khi đứng ở vị trí việt vị thì xử lý thế nào? | law11-003 | law11-003 | [law11-003](https://www.theifab.com/laws/latest/offside/#no-offence) (0.4978); [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.4333); [law11-002](https://www.theifab.com/laws/latest/offside/#offside-offence) (0.3804) | Đạt |
| EV009 | Những trường hợp nhận bóng trực tiếp nào được miễn phạt việt vị? | law11-003 | law11-003 | [law11-003](https://www.theifab.com/laws/latest/offside/#no-offence) (0.5494); [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.3225); [law11-004](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions) (0.3164) | Đạt |
| EV001 | Đang ở vị trí việt vị mà nhận bóng trực tiếp từ một quả ném biên thì có bị phạt không? | law11-003 | law11-003 | [law11-003](https://www.theifab.com/laws/latest/offside/#no-offence) (0.5643); [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.4877); [law11-004](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions) (0.4168) | Đạt |
| EV019 | Tôi nhận bóng thẳng từ cú ném biên của đồng đội khi đứng ở vị trí việt vị. Riêng việc nhận bóng này có bị thổi việt vị không? | law11-003 | law11-003 | [law11-003](https://www.theifab.com/laws/latest/offside/#no-offence) (0.5144); [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.5035); [law11-004](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions) (0.4379) | Đạt |
| EV017 | Thủ môn ném bóng cho đồng đội thì xét vị trí việt vị ở lần tiếp xúc đầu hay lần tiếp xúc cuối? | law11-002 | law11-001 | [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.4131); [law11-004](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions) (0.3806); [law11-002](https://www.theifab.com/laws/latest/offside/#offside-offence) (0.3413) | Đạt |
| EV010 | Nếu tôi ngang hàng với cầu thủ đối phương thứ hai tính từ cuối sân thì vị trí của tôi được xét ra sao? | law11-001 | law11-001 | [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.6662); [law11-004](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions) (0.3611); [law11-002](https://www.theifab.com/laws/latest/offside/#offside-offence) (0.2563) | Đạt |
| EV012 | Tôi đứng ở vị trí việt vị, không chạm bóng nhưng chắn tầm nhìn thủ môn thì có thể bị thổi phạt không? | law11-002 | law11-001 | [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.4080); [law11-002](https://www.theifab.com/laws/latest/offside/#offside-offence) (0.3906); [law11-004](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions) (0.3281) | Đạt |
| EV005 | Những điều kiện nào xác định một cầu thủ đang ở vị trí việt vị? | law11-001 | law11-001 | [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.5370); [law11-002](https://www.theifab.com/laws/latest/offside/#offside-offence) (0.3761); [law11-004](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions) (0.3473) | Đạt |
| EV008 | Lỗi việt vị bị xử phạt bằng quả phạt nào và tại vị trí nào? | law11-004 | law11-001 | [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.4358); [law13-004](https://www.theifab.com/laws/latest/free-kicks/#procedure) (0.3645); [law11-002](https://www.theifab.com/laws/latest/offside/#offside-offence) (0.3625) | Chưa đạt |
| EV006 | Thời điểm nào được dùng để xác định vị trí việt vị khi đồng đội chạm bóng? | law11-002 | law11-001 | [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.4931); [law11-002](https://www.theifab.com/laws/latest/offside/#offside-offence) (0.4382); [law11-004](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions) (0.3639) | Đạt |
| EV011 | Chỉ có cánh tay nhô về phía khung thành thì phần đó có được tính để bắt việt vị không? | law11-001 | law11-001 | [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.3945); [law11-004](https://www.theifab.com/laws/latest/offside/#offences-and-sanctions) (0.2643); [law11-002](https://www.theifab.com/laws/latest/offside/#offside-offence) (0.2525) | Đạt |
| EV027 | Bóng vô tình chạm tay tôi có phải lúc nào cũng là lỗi không, và tư thế tay được xét như thế nào? | law12-004 | law12-004 | [law12-004](https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick) (0.4698); [law14-008](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions) (0.2607); [law12-010](https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick) (0.2340) | Đạt |
| EV028 | Đá cắt kéo hoặc ngả bàn đèn được phép trong trường hợp nào? | law12-006 | law12-006 | [law12-006](https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick) (0.2938); [law12-019](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.1545); [law14-013](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions) (0.1522) | Đạt |
| EV022 | Ba mức độ bất cẩn, liều lĩnh và dùng lực quá mức khi phạm lỗi với đối phương khác nhau thế nào? | law12-002 | law12-002 | [law12-002](https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick) (0.4619); [law13-008](https://www.theifab.com/laws/latest/free-kicks/#procedure) (0.2744); [law12-021](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.2668) | Đạt |
| EV025 | Những hành vi ăn mừng bàn thắng nào khiến cầu thủ phải nhận thẻ vàng? | law12-018 | law12-018 | [law12-018](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.5333); [law14-012](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions) (0.2090); [law12-024](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.2003) | Đạt |
| EV034 | Hậu vệ phạm lỗi tước cơ hội ghi bàn rõ rệt trong khu phạt đền của mình và trọng tài cho phạt đền. Khi nào hậu vệ nhận thẻ vàng thay vì thẻ đỏ? | law12-019 | law12-019 | [law12-019](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.3713); [law12-014](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.2975); [law12-017](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.2963) | Đạt |
| EV030 | Một cầu thủ cố tình mang bóng đi sau khi trọng tài dừng trận đấu, khiến việc bắt đầu lại bị trì hoãn quá mức. Cầu thủ đó có bị cảnh cáo không? | law12-016 | law12-016 | [law12-016](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.5342); [law12-013](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.3556); [law12-012](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.3016) | Đạt |
| EV023 | Khi nào thủ môn bị phạt gián tiếp vì dùng tay bắt bóng do đồng đội cố ý đá về? | law12-010 | law12-010 | [law12-010](https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick) (0.4725); [law12-005](https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick) (0.3683); [law12-008](https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick) (0.2915) | Đạt |
| EV035 | Cầu thủ cố ý dùng tay ngăn bàn nhưng đội đối phương vẫn ghi bàn nhờ trọng tài cho lợi thế. Có phải nhận thẻ vàng vì nỗ lực ngăn bàn đó không? | law12-017, law12-014 | law12-017 | [law12-017](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.4758); [law12-014](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.4495); [law12-019](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.2893) | Đạt |
| EV026 | Chạm bóng bằng giày đang cầm trong tay có thể dẫn đến phạt trực tiếp hay phạt đền không? | law12-030 | law12-030 | [law12-030](https://www.theifab.com/laws/latest/fouls-and-misconduct/#restart-of-play-after-fouls-and-misconduct) (0.5424); [law12-004](https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick) (0.2873); [law13-011](https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions) (0.2828) | Đạt |
| EV036 | Hậu vệ bắt đầu giữ tiền đạo ngoài khu phạt đền rồi tiếp tục giữ khi cả hai đã vào trong khu phạt đền, lúc bóng đang trong cuộc. Trọng tài cho quả phạt nào? | law12-015 | law12-015 | [law12-015](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.6839); [law13-010](https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions) (0.3878); [law13-006](https://www.theifab.com/laws/latest/free-kicks/#procedure) (0.2504) | Đạt |
| EV032 | Thủ môn nhận bóng do đồng đội cố ý đá về, rõ ràng cố đá để đưa bóng vào cuộc nhưng đá hụt rồi dùng tay bắt lại trong khu phạt đền. Trường hợp này có ngoại lệ không? | law12-010 | law12-010 | [law12-010](https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick) (0.4656); [law13-010](https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions) (0.3560); [law14-019](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table) (0.3381) | Đạt |
| EV024 | Thủ môn kiểm soát bóng bằng tay trong khu phạt đền của mình quá tám giây thì bị xử lý thế nào, trọng tài đếm ra sao? | law12-011 | law12-011 | [law12-011](https://www.theifab.com/laws/latest/fouls-and-misconduct/#corner-kick) (0.5943); [law13-011](https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions) (0.2633); [law12-004](https://www.theifab.com/laws/latest/fouls-and-misconduct/#direct-free-kick) (0.2444) | Đạt |
| EV031 | Trọng tài dừng trận đấu vì cầu thủ phạm lỗi với người ngoài cuộc ngay trong sân khi bóng còn trong cuộc thì bắt đầu lại bằng gì? | law12-028 | law12-028 | [law12-028](https://www.theifab.com/laws/latest/fouls-and-misconduct/#restart-of-play-after-fouls-and-misconduct) (0.5335); [law12-027](https://www.theifab.com/laws/latest/fouls-and-misconduct/#restart-of-play-after-fouls-and-misconduct) (0.4563); [law12-029](https://www.theifab.com/laws/latest/fouls-and-misconduct/#restart-of-play-after-fouls-and-misconduct) (0.3308) | Đạt |
| EV033 | Nếu bàn thắng bị từ chối, cầu thủ đã cởi áo ăn mừng có còn bị cảnh cáo không? | law12-018 | law12-018 | [law12-018](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.5239); [law12-013](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.1893); [law12-012](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.1588) | Đạt |
| EV029 | Tôi cố dùng lời nói làm đối phương mất tập trung lúc bóng đang lăn, có thể bị thẻ vàng không? | law12-017 | law12-017 | [law12-017](https://www.theifab.com/laws/latest/fouls-and-misconduct/#disciplinary-action) (0.2848); [law12-007](https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick) (0.2344); [law12-001](https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick) (0.1983) | Đạt |
| EV002 | Đá phạt gián tiếp đi thẳng vào cầu môn đối phương thì xử lý thế nào? | law13-003 | law13-003 | [law13-003](https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick) (0.5789); [law12-001](https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick) (0.2490); [law13-011](https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions) (0.2232) | Đạt |
| EV050 | Từ quả phạt gián tiếp, bóng bay vào lưới đối phương mà không chạm cầu thủ nào khác và không có lỗi khác. Được tính bàn hay cho đội kia phát bóng? | law13-003 | law13-003 | [law13-003](https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick) (0.3690); [law13-001](https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick) (0.3028); [law12-010](https://www.theifab.com/laws/latest/fouls-and-misconduct/#indirect-free-kick) (0.3004) | Đạt |
| EV041 | Trọng tài ra tín hiệu quả phạt gián tiếp như thế nào và giữ tín hiệu đến khi nào? | law13-002 | law13-002 | [law13-002](https://www.theifab.com/laws/latest/free-kicks/#types-of-free-kick) (0.6207); [law14-007](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions) (0.5935); [law14-004](https://www.theifab.com/laws/latest/the-penalty-kick/#procedure) (0.3828) | Đạt |
| EV061 | Khi thực hiện quả phạt đền, người sút vô tình đá bóng bằng cả hai chân đồng thời và bóng đi trực tiếp vào cầu môn, không có lỗi khác. Trọng tài xử lý thế nào? | law14-008, law14-021 | law14-008 | [law14-008](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions) (0.4860); [law14-021](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table) (0.4732); [law13-008](https://www.theifab.com/laws/latest/free-kicks/#procedure) (0.3692) | Đạt |
| EV058 | Đá phạt đền, khi bóng được đá thì chân thủ môn phải ở đâu? | law14-003 | law14-012 | [law14-012](https://www.theifab.com/laws/latest/the-penalty-kick/#offences-and-sanctions) (0.4408); [law14-021](https://www.theifab.com/laws/latest/the-penalty-kick/#summary-table) (0.4089); [law14-003](https://www.theifab.com/laws/latest/the-penalty-kick/#procedure) (0.4086) | Đạt |
| EV057 | Khi phạt đền, các cầu thủ ngoài người sút và thủ môn phải đứng ở những vị trí nào? | law14-004 | law14-004 | [law14-004](https://www.theifab.com/laws/latest/the-penalty-kick/#procedure) (0.4453); [law11-001](https://www.theifab.com/laws/latest/offside/#offside-position) (0.3332); [law13-004](https://www.theifab.com/laws/latest/free-kicks/#procedure) (0.3133) | Đạt |

## Các tệp kết quả

- [JSON kết quả đầy đủ](results/development/session_3_4_dev_20261130_223635_065436.json).
- [Vết gọi hàm tìm kiếm thật](results/development/session_3_4_dev_20261130_223635_065436_trace.json).
- [Kiểm tra độc lập và phân tích EV008](results/development/session_3_4_dev_20261130_223635_065436_analysis.json).
- [Hồ sơ hoàn thành bước 5](results/session_3_4_step5_20261130.json).

## Tự chạy trên Windows

```powershell
cd D:\football-rules-chatbot
conda activate ml_env
python split_questions_exercise.py --verify
python dev_retrieval_demo.py
```

Mỗi lần chạy tạo một báo cáo thời gian mới trong docs/results/development, không ghi đè báo cáo cũ. Chạy tập phát triển không thay đổi kế hoạch hoặc tạo lại bản chia. Không truyền test_final vào đánh giá ở buổi này; lượt đánh giá cuối kỳ dành tuần 7.

**Buổi 3.4 hoàn thành**: đã duyệt, chia/lưu theo nhóm, kiểm tra bộ tệp và chạy riêng tập phát triển. Phần hỏi lại, ngoài phạm vi và chấm chất lượng giải thích chưa được đánh giá trong lần đo này. Giới hạn answer Điều 11 ở tập cuối kỳ và lịch sử điều chỉnh chưa xác minh vẫn được giữ rõ trong hồ sơ.
