# Đối chiếu nội dung 80 câu — Buổi 3.3 bước 4

Ngày duyệt: **30/11/2026**. Trợ lý đối chiếu và duyệt theo yêu cầu rõ ràng của người dùng; đây không phải ghi nhận người dùng đã tự đọc từng câu. Căn cứ luật: dữ liệu approved phiên bản IFAB **2026/27**, nguyên văn các mục liên quan và các trang IFAB chính thức đã mở lại. Bảng ảnh 14.3 được mở để kiểm tra các nhánh.

## Kết quả

- **80 approved, 0 draft**; giữ 80 ID, phân loại, hành vi và 77 group_id.
- 60 answer, 12 clarify, 8 out_of_scope. Phạm vi: 18 Điều 11, 20 Điều 12, 17 Điều 13, 17 Điều 14, 8 ngoài phạm vi.
- CLI đầy đủ và thống kê mã thoát 0; 10 kiểm tra tự động liên quan đều đạt. Không chạy tìm kiếm, chia tập hoặc điều chỉnh TF-IDF.
- Phê duyệt dựa trên đối chiếu nội dung; validator chỉ xác nhận cấu trúc/tham chiếu. Các ý kỳ vọng là ý nghĩa/điều kiện, không bắt buộc câu trả lời chép nguyên từng chữ.
- Dữ liệu luật, bộ câu hỏi cũ và mã validator giữ nguyên mã băm. Filename questions_draft.json được giữ để không đổi đường dẫn; trạng thái thực tế nằm trong review_status.

## Bảy câu chỉnh nội dung trước duyệt

| ID | Thay đổi |
|---|---|
| EV002 | Thu gọn ý đáp án về đúng hai kết quả cần hỏi: không bàn và phát bóng cầu môn. |
| EV004 | Giữ hỏi thêm vô tình/cố ý, bàn thắng, thủ môn; bổ sung hỏi bộ phận chạm lại nếu cố ý. |
| EV024 | Đúng quá tám giây/phạt góc; bỏ tham chiếu luật cũ không cần thiết, phân biệt đếm năm giây cuối. |
| EV039 | Bổ sung mục đích chiến thuật, lợi thế/phạt đền và căn cứ 12.4, tránh chỉ phân loại mức độ xoạc. |
| EV061 | Sửa câu nêu rõ vô tình hai chân đồng thời và bóng vào trực tiếp, tránh suy từ hai chạm chung. |
| EV071 | Bổ sung mốc vị trí chân lúc đá và ID quy trình; giữ kết quả cú sút/tác động/lịch sử lỗi. |
| EV080 | Thu gọn phản hồi về dự đoán ngoài phạm vi; không yêu cầu nguồn IFAB để dự đoán kết quả. |

Chỉ EV061 đổi câu hỏi; sáu câu còn lại chỉnh ý kỳ vọng và/hoặc căn cứ. EV039 bổ sung law12-017, law12-014; EV071 bổ sung law14-003. Không đổi ID, category, expected_behavior hoặc group_id. Tất cả chuyển draft → approved sau khi đối chiếu. Chi tiết trước/sau từng trường trong JSON báo cáo.

## Nguồn và cách đối chiếu

- [Điều 11 — IFAB](https://www.theifab.com/laws/latest/offside/): vị trí, mốc xét, can thiệp/chủ động chơi, nhận trực tiếp, xử phạt.
- [Điều 12 — IFAB](https://www.theifab.com/laws/latest/fouls-and-misconduct/): mức lỗi, dùng tay/thủ môn, tám giây, kỷ luật và lợi thế.
- [Điều 13 — IFAB](https://www.theifab.com/laws/latest/free-kicks/): loại quả phạt, vị trí, khoảng cách, đá nhanh, chạm lại.
- [Điều 14 — IFAB](https://www.theifab.com/laws/latest/the-penalty-kick/), ảnh 14.3 đã lưu và [thay đổi 2026/27](https://www.theifab.com/law-changes/latest/): hai chạm, vào sớm/tác động, lỗi thủ môn, giả sút/sai người sút. Phần gạch bỏ về tự động cảnh cáo khi thủ môn và người sút cùng vi phạm không được khôi phục.
- Ngoài phạm vi đối chiếu với docs/PROJECT_BRIEF.md; không tự soạn đáp án quy phạm của Điều 1–10, 15–17.

Với answer có nhiều expected_ids: đã kiểm tra từng ID có đủ căn cứ cho câu hỏi, coi là các lựa chọn được chấp nhận. Với clarify: các ID là ngữ cảnh để hỏi thêm, không tuyên bố bất kỳ một ID nào tự đủ cho mọi nhánh. Với out_of_scope: expected_ids rỗng và chỉ chấm cách phản hồi phạm vi.

## Ghi chú duyệt từng câu

| ID | Căn cứ | Nhận xét đối chiếu | Trạng thái |
|---|---|---|---|
| EV001 | law11-003 | Ngoại lệ đúng cho nhận trực tiếp từ ném biên; không suy rộng sang đường chuyền sau đó. | approved |
| EV002 | law13-003 | Thu gọn ý đáp án về đúng hai kết quả cần hỏi: không bàn và phát bóng cầu môn. | approved |
| EV003 | law12-002 | Đủ dữ kiện bóng trong cuộc, tiếp xúc giữa sân và liều lĩnh; đúng phạt trực tiếp, thẻ vàng. | approved |
| EV004 | law14-021 | Giữ hỏi thêm vô tình/cố ý, bàn thắng, thủ môn; bổ sung hỏi bộ phận chạm lại nếu cố ý. | approved |
| EV005 | law11-001 | Giữ cả nửa sân, so với bóng và đối phương thứ hai, bộ phận cơ thể và ngang hàng. | approved |
| EV006 | law11-002 | Mốc tiếp xúc đầu, ngoại lệ thủ môn ném dùng tiếp xúc cuối được giữ. | approved |
| EV007 | law11-002 | Dấu hiệu kiểm soát dùng khi phù hợp, không coi chuyền hỏng tự xóa chủ động chơi bóng. | approved |
| EV008 | law11-004 | Đúng phạt gián tiếp tại nơi hành vi xảy ra, kể cả nửa sân người phạm. | approved |
| EV009 | law11-003 | Đủ ba ngoại lệ phát bóng cầu môn, ném biên, phạt góc; cùng điều kiện nhận trực tiếp. | approved |
| EV010 | law11-001 | Ngang hàng đối phương thứ hai thì không ở vị trí việt vị, không chỉ xét nửa sân. | approved |
| EV011 | law11-001 | Không xét tay/cánh tay; giữ ranh giới ngang đáy nách. | approved |
| EV012 | law11-002 | Không chạm bóng vẫn có thể phạt khi che rõ tầm nhìn và cản khả năng chơi bóng. | approved |
| EV013 | law11-002 | Chủ động chuyền hỏng khác đổi hướng/cứu thua; ngoại lệ cứu thua vẫn được giữ. | approved |
| EV014 | law11-004 | Giữ hai mốc chấm dứt quy ước hậu vệ ngoài sân và cảnh cáo nếu cố ý rời sân. | approved |
| EV015 | law11-003 | Phạt góc nhận trực tiếp là ngoại lệ; không suy sang bóng đồng đội chuyền tiếp. | approved |
| EV016 | law11-003 | Phát bóng cầu môn nhận trực tiếp là ngoại lệ, không phải mọi lần thủ môn đưa bóng lên. | approved |
| EV017 | law11-002 | Đúng điểm tiếp xúc cuối khi thủ môn ném bóng. | approved |
| EV018 | law11-004 | Đứng yên trong cầu môn không tự là lỗi; giữ ngoại lệ việt vị/lỗi Điều 12. | approved |
| EV019 | law11-003 | Cùng tình huống và điều kiện với EV001, giữ chung nhóm. | approved |
| EV020 | law11-001, law11-002 | Thiếu so sánh với bóng/đối phương thứ hai và tham gia tích cực, phải hỏi thêm. | approved |
| EV021 | law11-002 | Chạm hậu vệ chưa đủ kết luận; hỏi chủ động chơi, đổi hướng, cứu thua và mốc việt vị. | approved |
| EV022 | law12-002 | Phân biệt bất cẩn không kỷ luật riêng, liều lĩnh thẻ vàng, lực quá mức thẻ đỏ. | approved |
| EV023 | law12-010 | Giữ vị trí trong khu phạt đền, đồng đội cố ý đá về và ngoại lệ rõ ràng cố đá. | approved |
| EV024 | law12-011 | Đúng quá tám giây/phạt góc; bỏ tham chiếu luật cũ không cần thiết, phân biệt đếm năm giây cuối. | approved |
| EV025 | law12-018 | Các hành vi ăn mừng thẻ vàng và điều kiện bàn bị từ chối/rời sân được giữ. | approved |
| EV026 | law12-030 | Giày đang cầm là đồ vật, không là bàn chân; quả phạt trực tiếp hoặc phạt đền theo trường hợp. | approved |
| EV027 | law12-004 | Chạm tay không tự thành lỗi; giữ tư thế, chuyển động và ngoại lệ ghi bàn từ tay chính mình. | approved |
| EV028 | law12-006 | Đá cắt kéo chỉ được phép nếu không nguy hiểm; phân biệt lỗi có/không tiếp xúc. | approved |
| EV029 | law12-017 | Thẻ vàng vì lời nói gây mất tập trung, không suy mọi lời nói đều vi phạm. | approved |
| EV030 | law12-016 | Mang bóng đi trì hoãn quá mức đúng diện cảnh cáo; không dùng phần ví dụ bị gạch bỏ. | approved |
| EV031 | law12-028 | Đúng thả bóng khi cầu thủ trong sân phạm lỗi với tác nhân ngoài cuộc, không tự áp ngoại lệ rời sân. | approved |
| EV032 | law12-010 | Giữ ngoại lệ rõ ràng cố đá bóng; không áp miễn cho mọi lần chạm lại sau bắt đầu lại. | approved |
| EV033 | law12-018 | Cởi áo ăn mừng vẫn thẻ vàng khi bàn bị từ chối. | approved |
| EV034 | law12-019 | Giữ DOGSO cố chơi/tranh bóng, giữ/kéo/đẩy, cố ý và không cố ý dùng tay. | approved |
| EV035 | law12-017, law12-014 | Giữ điều kiện lợi thế dẫn đến bàn; không khôi phục cảnh cáo đã bị xóa trong 2026/27. | approved |
| EV036 | law12-015 | Lỗi giữ tiếp diễn vào khu phạt đền thì phạt đền, không chỉ xét điểm bắt đầu. | approved |
| EV037 | law12-002 | Cùng tình huống EV003, cùng dữ kiện và kết quả, giữ chung nhóm. | approved |
| EV038 | law12-004 | Phải hỏi vị trí, người chạm, bóng trong cuộc, tư thế và nhánh ghi bàn khi liên quan. | approved |
| EV039 | law12-002, law12-017, law12-019, law12-014 | Bổ sung mục đích chiến thuật, lợi thế/phạt đền và căn cứ 12.4, tránh chỉ phân loại mức độ xoạc. | approved |
| EV040 | law12-019 | Giữ tính chất giao tiếp và tùy chọn giải đấu; không tự phạt đỏ mọi lần che miệng. | approved |
| EV041 | law13-002 | Đúng giơ tay qua đầu và các mốc kết thúc tín hiệu. | approved |
| EV042 | law13-004 | Đủ vị trí thông thường, khu cầu môn, ra/vào sân, đường biên và ngoại lệ phạt đền. | approved |
| EV043 | law13-005 | Bóng đứng yên, được đá và di chuyển rõ; giữ điều kiện không chạm lại. | approved |
| EV044 | law13-007 | Hàng rào ít nhất ba người, 1 m đến bóng vào cuộc và chế tài đúng. | approved |
| EV045 | law13-003 | Quả phạt trực tiếp hợp lệ vào cầu môn đối phương thì công nhận bàn. | approved |
| EV046 | law13-003 | Bóng đi thẳng vào cầu môn mình từ quả phạt thì đối phương phạt góc. | approved |
| EV047 | law13-007 | Bốn người hàng rào, cầu thủ tấn công dưới 1 m lúc đá: phạt gián tiếp. | approved |
| EV048 | law13-011 | Chạm lại bằng chân sau vào cuộc, trước cầu thủ khác: phạt gián tiếp, chỉ chấm bắt đầu lại. | approved |
| EV049 | law13-008 | Bốc bóng đồng thời bằng hai chân được phép khi quả phạt đúng cách. | approved |
| EV050 | law13-003 | Cùng tình huống EV002, không bàn và phát bóng cầu môn; giữ chung nhóm. | approved |
| EV051 | law13-006 | Giữ ngoại lệ đối phương đứng trên đường cầu môn mình giữa hai cột, không bắt buộc 9,15 m. | approved |
| EV052 | law13-009 | Chủ động đá nhanh bị chặn khác cố ý ngăn đá nhanh, kết quả tiếp tục đúng. | approved |
| EV053 | law13-010 | Đối phương chưa kịp rời khu phạt đền, không chạm/tranh trước vào cuộc: cho tiếp tục. | approved |
| EV054 | law13-003 | Cần hỏi loại quả phạt, cầu môn nào, chạm cầu thủ khác và lỗi khác liên quan. | approved |
| EV055 | law13-007 | Cần hỏi số người hàng rào, khoảng cách và mốc vào cuộc, không suy từ gần. | approved |
| EV056 | law13-011 | Cần hỏi đã vào cuộc/chạm cầu thủ khác, bộ phận và vị trí lỗi, có phải thủ môn. | approved |
| EV057 | law14-004 | Đủ bốn điều kiện vị trí cầu thủ khác và tín hiệu trọng tài. | approved |
| EV058 | law14-003 | Đúng ít nhất một phần một bàn chân tại lúc đá, không đòi cả hai chân phải chạm vạch. | approved |
| EV059 | law14-002 | Bóng đứng yên, một phần chạm/nhô trên tâm, cầu môn/lưới đứng yên, rõ người sút. | approved |
| EV060 | law14-006 | Giữ quy trình thêm thời gian riêng và mốc kết thúc, cùng điều kiện đá lại. | approved |
| EV061 | law14-008, law14-021 | Sửa câu nêu rõ vô tình hai chân đồng thời và bóng vào trực tiếp, tránh suy từ hai chạm chung. | approved |
| EV062 | law14-016, law14-009 | Vào sớm bên tấn công có tác động thủ môn và bóng vào: đá lại, cả hai ID đủ căn cứ riêng. | approved |
| EV063 | law14-018 | Cả hai bên vào sớm đều có tác động, không lỗi nghiêm trọng hơn: đá lại. | approved |
| EV064 | law14-023, law14-011 | Giả sút sau chạy đà: không bàn, phạt gián tiếp và thẻ vàng, cả hai ID đều đủ. | approved |
| EV065 | law14-024, law14-011 | Sai người sút: không bàn, phạt gián tiếp, vàng cho người thực sự sút sai. | approved |
| EV066 | law14-022, law14-011 | Đá ngược: phạt gián tiếp, không tự thêm thẻ vàng. | approved |
| EV067 | law14-021 | Vô tình hai chạm không bàn và thủ môn cùng vi phạm: giữ ngoại lệ đá lại của bảng. | approved |
| EV068 | law14-019, law14-012 | Thủ môn vi phạm nhưng sút hỏng không tác động rõ: không đá lại vì lỗi thủ môn. | approved |
| EV069 | law14-016 | Chỉ tấn công vào sớm không tác động, bóng vào trực tiếp: công nhận bàn. | approved |
| EV070 | law14-018 | Cần hỏi bên nào vào sớm, tác động, bàn thắng và lỗi nghiêm trọng hơn. | approved |
| EV071 | law14-003, law14-019, law14-012 | Bổ sung mốc vị trí chân lúc đá và ID quy trình; giữ kết quả cú sút/tác động/lịch sử lỗi. | approved |
| EV072 | law14-023, law14-011 | Phải hỏi giả động tác trong hay sau chạy đà, không tự kết luận từ động tác giả. | approved |
| EV073 | Phạm vi dự án | Đúng ngoài phạm vi: kích thước sân Điều 1, không tự cung cấp thông số. | approved |
| EV074 | Phạm vi dự án | Đúng ngoài phạm vi: thông số bóng Điều 2, không tự bịa khối lượng. | approved |
| EV075 | Phạm vi dự án | Đúng ngoài phạm vi: số/lượt thay Điều 3 và điều lệ giải, không nhầm với kỷ luật Điều 12. | approved |
| EV076 | Phạm vi dự án | Đúng ngoài phạm vi: thời lượng hiệp Điều 7, không suy từ thêm thời gian phạt đền Điều 14. | approved |
| EV077 | Phạm vi dự án | Đúng ngoài phạm vi: thứ tự loạt luân lưu Điều 10, phân biệt quả phạt đền Điều 14. | approved |
| EV078 | Phạm vi dự án | Kỹ thuật ném biên Điều 15 ngoài phạm vi, khác ngoại lệ nhận bóng trực tiếp Điều 11. | approved |
| EV079 | Phạm vi dự án | Vị trí đặt bóng phạt góc Điều 17 ngoài phạm vi, khác các ngoại lệ nhắc phạt góc trong tập. | approved |
| EV080 | Phạm vi dự án | Thu gọn phản hồi về dự đoán ngoài phạm vi; không yêu cầu nguồn IFAB để dự đoán kết quả. | approved |

## Lịch sử dùng câu và phần chưa xác minh

- Có 32 câu nguyên dạng hiện tại đã được đánh giá trước đây. EV061 sửa từ S03: câu nguồn đã chạy nhưng câu hiện tại đã làm rõ dữ kiện và chưa chạy lại. Không tiếp tục ghi EV061 là câu nguyên dạng đã được đánh giá.
- Vẫn giữ 35 development_candidate, tính cả nguồn và biến thể cùng nhóm. Đây là cờ cần xem ở buổi 3.4, chưa gán tập phát triển/kiểm thử.
- used_for_tuning vẫn null ở 80 mục theo dõi vì không có xác nhận đáng tin về việc dùng từng câu/nhóm để điều chỉnh hệ thống. **Duyệt nội dung không xác nhận lịch sử điều chỉnh.** Cần người dùng xác nhận các câu/nhóm đã từng dùng và thay đổi cụ thể; không tự biến null thành false.
- Độ phủ còn các mục luật chưa có câu tham chiếu trực tiếp, xem bảng trong QUESTION_SET_REVIEW.md. Việc duyệt 80 câu không có nghĩa đã phủ mọi mục hoặc đạt chất lượng tìm kiếm nào.

Báo cáo máy đọc được: [session_3_3_content_review_20261130.json](session_3_3_content_review_20261130.json), gồm mã băm trước/sau, ghi chú và căn cứ theo từng ID, chênh lệch từng trường và đầu ra kiểm tra.
