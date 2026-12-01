# Tiến độ dự án

## 30/11/2026 — Kiểm tra checklist kết thúc buổi 3.4 do người dùng cung cấp

- Đọc lại hướng dẫn, tiến độ, tài liệu kết quả và mã kiểm tra. Dùng Conda ml_env gọi load_inputs/verify_bundle trên bản lưu: hợp lệ, 40/40 câu, 80 approved và 0 draft, đủ mỗi ID đúng một lần, không trùng ID/nhóm. Nhãn/đáp án đã được trợ lý đối chiếu theo ủy quyền, không ghi như người dùng tự đọc từng câu.
- Thực hiện phép thử lỗi trong bộ nhớ: chuyển riêng EV019 sang bản sao kiểm tra trong khi EV001 còn phát triển. Vẫn đủ 80 ID đúng một lần và không trùng ID, nhưng check_disjoint báo đúng group_id law11_direct_throw_in xuất hiện ở cả hai tập. audit_split cũng từ chối, kèm lỗi nhóm bắt buộc lọt vào kiểm tra và kích thước 39/41. Tệp thật không đổi mã băm.
- Đủ 33 nhóm/35 câu có lịch sử đã biết cùng các biến thể liên quan ở phát triển. Giữ giới hạn: used_for_tuning còn null ở 80 dòng metadata; chưa thể khẳng định xác minh hết lịch sử điều chỉnh cá nhân. Không sửa lịch sử để tự tích checklist.
- Tạo docs/SESSION_3_4_CHECKLIST.md với kết quả từng mục, thống kê loại/Điều 11–14, phép thử thực tế, giải thích chia theo nhóm và giữ tập cuối kỳ tuần 7. Báo cáo tại docs/results/session_3_4_user_checklist_20261130.json. Phần người học tự giải thích được chưa đánh giá trực tiếp; có ví dụ tự kiểm tra, không tự đánh dấu người dùng đã hiểu.
- Các đầu ra kỹ thuật buổi 3.4 vẫn hoàn thành với giới hạn đã công bố. Không chạy lại TF-IDF hoặc truy vấn tập cuối kỳ trong lượt checklist; giữ nguyên kế hoạch và bộ tệp v1, không triển khai thêm chức năng.

## 30/11/2026 — Hoàn thành bước 5 và buổi 3.4: chạy riêng tập phát triển

- Đọc lại AGENTS, README, tiến độ, hướng dẫn, bộ tệp và mã đánh giá/TF-IDF. Kiểm tra trước chạy bằng split_questions_exercise.py --verify, mã 0. Giữ nguyên kế hoạch đã cố định và toàn bộ tệp bản chia v1.
- Dùng Conda ml_env gọi đúng entry point dev_retrieval_demo.main với tìm kiếm thật; lớp quan sát chỉ ghi lời gọi và chuyển tiếp, không thay kết quả. Chạy thành công mã 0: đúng 37 câu answer của tập phát triển được tìm kiếm theo thứ tự đã lưu; chỉ mục 71 mục luật approved, ma trận 71 x 618. Không gọi câu thiếu thông tin/ngoài phạm vi hoặc câu ngoài tập phát triển.
- Kết quả thực tế: Hit@3 theo expected_ids = 36/37 = 97,30%; 30/37 có ID đúng đứng đầu. Theo Điều 11/12/13/14 lần lượt 15/16, 15/15, 3/3, 3/3. Ba câu không chấm hành vi là EV020, EV038 (clarify), EV073 (ngoài phạm vi); không đưa vào mẫu số. Trường skipped=0 trong summary_answer_only chỉ nói về 37 answer; ba câu hành vi nằm ở skipped_behavior_cases của báo cáo ngoài.
- Câu chưa đạt EV008: kỳ vọng law11-004, thực tế top 3 law11-001 (0,435800), law13-004 (0,364466), law11-002 (0,362481). Phân tích lại riêng EV008 trên cùng cấu hình cho thấy law11-004 hạng 4, điểm 0,346040. Token vị/việt/trí và các từ chung góp điểm cho những đoạn khác; ảnh hưởng độ dài đoạn là giả thuyết chưa thử. Không sửa nhãn, dữ liệu, thuật toán hoặc bộ từ vựng để cải thiện lần đo này.
- Kiểm tra độc lập đủ 37 dòng/111 kết quả: tối đa ba mục, điểm dương và giảm dần; mã, số khoản, URL, phiên bản, nội dung khớp mục nguồn; tính lại hit bằng ID và kiểm tra đúng mẫu số. Mã băm câu hỏi, luật, lịch sử, kế hoạch, bốn tệp chia và mã tìm kiếm/chuẩn bị/đánh giá không đổi. Tập cuối kỳ chỉ được kiểm tra cấu trúc ở --verify, chưa dùng câu hỏi của tập đó để truy vấn.
- Lưu kết quả thực tại docs/results/development/session_3_4_dev_20261130_223635_065436.json, kèm _trace.json và _analysis.json; hồ sơ hoàn thành docs/results/session_3_4_step5_20261130.json. Thêm docs/SESSION_3_4_COMPLETION.md gồm bảng 37 câu, nguồn/điểm theo thứ tự và phân tích EV008; đồng bộ README và hướng dẫn. Không có lỗi chạy hoặc lỗi nguồn trong lượt này.
- **Bước 5 và buổi 3.4 đã hoàn thành** với các giới hạn được ghi rõ. Đây là kết quả truy hồi trên phát triển, không phải đánh giá cuối kỳ, chất lượng câu trả lời hay khả năng hỏi thêm/từ chối. Nhóm đã từng dùng nằm trong phát triển; lịch sử tuning chưa xác minh toàn bộ, tập cuối kỳ vẫn chưa có answer Điều 11 mới. Mọi cải thiện sau này chỉ thử trên phát triển khi được giao; lượt đánh giá cuối kỳ dành tuần 7.

## 30/11/2026 — Hoàn thành bước 4 buổi 3.4: lưu và kiểm tra bản chia v1

- Đọc lại hướng dẫn, tài liệu và mã lưu/chia hiện có. Theo yêu cầu “hoàn thành chính xác bước 4 cho tôi”, cố định split_plan.json cho session_3_4_v1 trước khi ghi; giữ nguyên byte kế hoạch từ lúc manifest chốt mã băm, cập nhật tiến độ qua tài liệu/báo cáo riêng. Bộ câu hỏi gốc, dữ liệu luật và lịch sử giữ nguyên mã băm.
- Chạy Conda ml_env: python split_questions_exercise.py --write mã 0, tạo mới data/evaluation/splits/session_3_4_v1 với source_questions.json (bản chụp 80 câu giống từng byte), development.json, test_final.json và split_manifest.json. Không ghi đè công việc có sẵn.
- Bổ sung verify_bundle và chế độ --verify vào chương trình hiện có. Đọc lại tệp, kiểm tra mã băm, nguồn, bản chụp kế hoạch, phương pháp/chính sách, nội dung/thứ tự theo thuật toán, mã luật, duyệt, độ phủ, giao ID/nhóm và thống kê manifest. Lệnh --verify thực tế mã 0; hai CLI validate_questions trên development/test_final đều mã 0.
- Kết quả bản lưu: 40 phát triển/38 nhóm và 40 kiểm tra/39 nhóm; đủ 80 ID đúng một lần, tất cả approved, không có ID hoặc group_id ở cả hai tập. Đủ 33 nhóm/35 câu có lịch sử đã biết trong phát triển. Phân loại phát triển knowledge/application/exception/clarify/ngoài phạm vi: 15/12/10/2/1; kiểm tra 5/13/5/10/7. Phạm vi Điều 11/12/13/14: 17/16/3/3 và 1/4/14/14; 1/7 câu ngoài phạm vi không tham chiếu luật. Tất cả mã luật có căn cứ approved cùng bản 2026/27.
- Thêm bốn kiểm tra lưu tệp vào tests/test_split_questions.py: đọc lại đúng bản lưu, từ chối ghi đè và giữ byte các tệp, phát hiện tệp dữ liệu bị sửa, phát hiện thống kê manifest sai. Lượt sandbox đầu 13 test cũ đạt, bốn test mới gặp WinError 5 ở thư mục tạm Windows; đã yêu cầu và chạy lại theo quyền được cấp, 17/17 test đạt mã 0. Không phải lỗi dữ liệu luật/câu hỏi.
- Tạo docs/SESSION_3_4_SAVED_SPLIT.md và docs/results/session_3_4_step4_20261130.json với thống kê từ bản lưu và mã băm; đồng bộ README/hướng dẫn hiện tại. Không thay đổi báo cáo lịch sử bước 2–3. Các thử lỗi lưu tệp ở thư mục tạm được dọn bởi TemporaryDirectory; bản v1 giữ nguyên.
- **Bước 4 hoàn thành.** Chưa chạy TF-IDF trên bất kỳ câu nào trong lượt này; chưa có kết quả phát triển hoặc cuối kỳ. Tiếp theo bước 5: python dev_retrieval_demo.py chỉ dùng development.json, giữ test_final cho tuần 7. Giới hạn chưa đổi: used_for_tuning còn chưa xác minh đầy đủ; kiểm tra Điều 11 chỉ có clarify, chưa đo được answer Điều 11 mới.

## 30/11/2026 — Hoàn thành bước 3 buổi 3.4: thuật toán chia theo nhóm

- Theo yêu cầu “hoàn thiện bước 3 cho tôi”, đọc lại hướng dẫn, README, tiến độ, kế hoạch và mã hiện có; trợ lý trực tiếp triển khai ba hàm, không để người dùng phải điền tiếp TODO ở bước này.
- group_questions dùng dict {group_id: list[dict]} và append để giữ nguyên từng câu; assign_groups duyệt sorted tên nhóm và sorted ID, extend cả nhóm vào phát triển khi thuộc nhóm bắt buộc/bổ sung, còn lại vào kiểm tra; check_disjoint dùng giao set để báo rõ ID và group_id xuất hiện ở cả hai tập.
- Thêm tests/test_split_questions.py. Chạy Conda ml_env: 13/13 kiểm tra đạt, mã 0. Bao gồm đầu vào rỗng, gom nhóm hai câu, giữ nguyên dữ liệu, phân cả nhóm đã dùng/bổ sung, lặp lại cùng thứ tự dù đảo nguồn, trùng ID, trùng nhóm với ID khác, mất câu, lặp câu trong tập, chuyển nhóm đã dùng sang kiểm tra, sửa nội dung, draft và mã luật không tồn tại. Các mẫu lỗi chỉ ở bộ nhớ, không sửa dữ liệu thật.
- Chạy trực tiếp python split_questions_exercise.py thành công, mã 0: chia trong bộ nhớ 40 phát triển (38 nhóm)/40 kiểm tra (39 nhóm). Phát triển: 15 knowledge, 12 application, 10 exception, 2 clarify, 1 ngoài phạm vi; kiểm tra: 5/13/5/10/7 tương ứng. Phạm vi theo ID: phát triển Điều 11/12/13/14 là 17/16/3/3, kiểm tra 1/4/14/14; không tham chiếu luật tương ứng 1 và 7 câu ngoài phạm vi. Hai tập lần lượt 37 và 23 answer.
- Đối chiếu Counter đủ 80 ID đúng một lần; giao ID và nhóm đều rỗng. Toàn bộ 33 nhóm/35 câu có lịch sử đã biết vào phát triển; duyệt nhãn bước 2 được kiểm tra và còn nguyên. Mã băm câu hỏi, luật và metadata lịch sử không đổi. Tập kiểm tra chỉ được kiểm tra cấu trúc/phân bố, chưa truy vấn tìm kiếm.
- Lưu báo cáo docs/results/session_3_4_step3_20261130.json, thêm split_implementation và phase split_implementation_verified_pending_save vào split_plan; đồng bộ README và hướng dẫn. **Bước 3 hoàn thành.** Chưa chạy --write, chưa tạo bộ tệp chia, chưa kiểm tra khả năng lưu tệp ở bước này, chưa có kết quả tìm kiếm. Bước 4 tiếp theo lưu hai tập/manifest và kiểm tra bản lưu; bước 5 chỉ chạy tập phát triển.
- Giới hạn giữ nguyên: chưa xác minh toàn bộ lịch sử used_for_tuning; tập kiểm tra dự kiến chưa có answer Điều 11 mới. Không coi việc kiểm tra chia là kết quả đánh giá chất lượng tìm kiếm; tập cuối kỳ dành tuần 7.

## 30/11/2026 — Chốt hoàn thành bước 2 buổi 3.4 theo ủy quyền

- Người dùng tiếp tục yêu cầu “hoàn thành bước 2 một cách chính xác cho tôi” sau khi nhận bảng đối chiếu. Ghi nhận đây là yêu cầu giao trợ lý chốt dựa trên phần đã kiểm tra; không yêu cầu thêm một câu xác nhận theo mẫu và không ghi như người dùng đã tự đọc từng câu.
- Đối chiếu lại mã băm báo cáo, đủ các trường từng câu và nguyên văn luật so với căn cứ đã rà; mọi tệp dữ liệu/code bảo toàn đều không đổi. Chốt 80 nhãn/ý đáp án và 77 nhóm cho việc chia, giữ 60 answer, 12 clarify, 8 ngoài phạm vi và ba cặp diễn đạt lại. Không sửa nội dung hoặc trạng thái approved vốn có của câu hỏi/luật.
- Điền đúng 80 question_ids và 77 group_ids trong user_confirmation của split_plan.json, kèm approval_mode=delegated_assistant_review, approved_by, authorization_message, user_personally_reviewed_each_item=false. Tên trường cũ giữ để tương thích công cụ, nguồn phê duyệt được ghi minh bạch. Chuyển phase sang labels_and_groups_approved_pending_TODOs.
- Tạo báo cáo chốt riêng docs/results/session_3_4_step2_completion_20261130.json, liên kết báo cáo đối chiếu cũ và mã băm nguồn. Giữ nguyên báo cáo cũ như lịch sử ở thời điểm còn chờ. Đồng bộ README, hướng dẫn buổi 3.4, bảng 80 câu, bảng kết luận và tài liệu phương án bước 1 với trạng thái hiện tại.
- Kiểm tra trực tiếp bằng Conda ml_env: validate_data mã 0 (71 mục), validate_questions mã 0 (80 câu/77 nhóm), --inspect mã 0 và nhận đủ 80 câu đã duyệt. Hàm require_user_confirmation chấp nhận hồ sơ đầy đủ; hai bản sao bộ nhớ cố ý thiếu một ID câu hoặc một nhóm đều bị từ chối đúng. Hồ sơ/mã băm khớp, ba TODO vẫn chưa triển khai và thư mục chia chưa tồn tại; không có lỗi trong các kiểm tra lượt chốt này.
- Giới hạn: lịch sử used_for_tuning vẫn chưa xác minh, giữ nguyên metadata và chính sách 33 nhóm/35 câu phát triển; tập kiểm tra dự kiến chưa có answer Điều 11 mới. Chưa kiểm tra thuật toán chia vì người dùng chưa viết ba TODO, chưa tạo hai tập và chưa chạy tìm kiếm hoặc đánh giá cuối kỳ.
- **Bước 2 đã hoàn thành.** Tiếp theo là bước 3: người dùng viết ba TODO trong split_questions_exercise.py, trợ lý đối chiếu và chạy các kiểm tra sau khi nhận code. Buổi 3.4 còn phần chia và chạy riêng tập phát triển.

## 30/11/2026 — Buổi 3.4 bước 2: trợ lý rà xong, chờ người dùng xác nhận

- Đọc AGENTS, README, tiến độ, hướng dẫn/bảng duyệt, 80 câu hỏi, nguyên văn các mục luật tham chiếu, metadata lịch sử và mã kiểm tra/chia/đánh giá hiện có. Đối chiếu lại điều kiện, ngoại lệ và các nhánh hỏi thêm; không lấy thứ hạng tìm kiếm làm đáp án chuẩn.
- Kết quả: đề nghị giữ nhãn/ý đáp án của đủ 80 câu (60 answer, 12 clarify, 8 ngoài phạm vi), 77 nhóm và ba cặp diễn đạt lại EV001/EV019, EV002/EV050, EV003/EV037. Không phát hiện thêm cặp cùng một tình huống cần gộp; ghi rõ khác biệt giữa cùng chủ đề và cùng tình huống. Không sửa câu hỏi, luật hoặc trạng thái approved hiện có.
- Truy nguyên văn về nguồn cục bộ IFAB 2026/27: sau chuẩn hóa khoảng trắng, không có dòng chưa truy được trong văn bản có hiệu lực, chú giải và bảng Điều 14. Loại 4 thẻ deletedexplanation của Điều 12 và 1 của Điều 14, giữ nội dung thêm. Xem lại ảnh bảng 14.3, mở lại trang Điều 14 và thay đổi luật chính thức; không dùng văn bản mất định dạng để phục hồi phần gạch bỏ. Kiểm tra truy vết chữ được tách khỏi nhận xét đọc nghĩa từng câu.
- Rà lại lịch sử: đủ 15 câu Q01–Q15 tuần 2 đã có ánh xạ; vẫn 33 nhóm/35 câu bắt buộc phát triển. used_for_tuning chưa xác minh, giữ nguyên null và toàn bộ metadata gốc. Không suy ra câu khác chưa từng được dùng chỉ vì không có ghi chép.
- Kiểm tra thực tế bằng Conda ml_env: CLI validate_data mã 0 với 71 mục; CLI validate_questions mã 0 với 80 câu/77 nhóm; hàm kiểm tra hiện có không báo lỗi. Bảy tệp dữ liệu/code được bảo toàn khớp mã băm. Chưa chạy tìm kiếm, đánh giá cuối kỳ, chia tập hoặc điền ba TODO.
- Thêm docs/SESSION_3_4_LABEL_REVIEW.md và docs/results/session_3_4_label_review_20261130.json với từng câu, căn cứ/mã băm và ghi chú. Thêm label_review vào split_plan, cập nhật bảng duyệt, hướng dẫn và README. Chưa tự điền user_confirmation.question_ids/group_ids; theo yêu cầu ban đầu, chốt bước 2 còn cần người dùng xác nhận nhãn/ý đáp án và cách gom nhóm. Sau khi xác nhận, cập nhật đúng các ID/nhóm rồi chuyển sang bài tập ba TODO ở bước 3. Buổi 3.4 chưa hoàn thành.
- Kiểm tra đầu ra: --inspect mã 0, mã băm kế hoạch/báo cáo khớp, cổng xác nhận vẫn chặn đúng và chưa có thư mục chia. Phép đếm tài liệu ban đầu tính cả bốn dòng ví dụ nên assertion 80 không đạt; giới hạn phép đếm vào bảng kết luận thì đủ 80 dòng, không phải lỗi dữ liệu câu hỏi.

## 30/11/2026 — Buổi 3.4 bước 1: chọn giữ 80 câu với mục tiêu 40/40

- Người dùng yêu cầu giúp hoàn thành bước 1 (chốt phương án và xử lý lịch sử). Đọc lại hướng dẫn, tiến độ, bộ câu hỏi, lịch sử và khung chia. Giữ nguyên bộ gốc 80 câu, dữ liệu luật, metadata lịch sử gốc và ba TODO.
- Trợ lý chọn phương án đã trình bày: giữ 80, mục tiêu 40 phát triển/40 kiểm tra, không cắt nhóm; 35 câu trong 33 nhóm có lịch sử đã biết vào phát triển, thêm năm nhóm tương ứng EV020/EV038/EV041/EV057/EV073. Không thể có 30 phát triển chứa đủ 35 câu bắt buộc theo chính sách này. Không tạo câu mới hoặc tệp hai tập trong bước 1.
- Ghi policy_selection trong split_plan.json với nguồn yêu cầu, người chọn và giới hạn; ghi rõ người dùng chưa nói trực tiếp con số 40/40. Cờ split_policy true theo quyền chốt bước 1 được giao; danh sách xác nhận nhãn và nhóm vẫn rỗng, không tự xác nhận nội dung thay bước 2.
- Lịch sử used_for_tuning giữ chưa xác minh trong metadata gốc. Chính sách thận trọng đưa cả nhóm đã từng chạy/xem và biến thể vào phát triển, không tự gắn false/true. Nếu sau này người dùng chỉ ra nhóm khác từng dùng để sửa hệ thống, phải bổ sung và rà lại kế hoạch trước khi lưu.
- Tính dự báo phương án (chưa chạy thuật toán TODO): phát triển 15 knowledge, 12 application, 10 exception, 2 clarify, 1 ngoài phạm vi; kiểm tra 5/13/5/10/7 tương ứng. Phạm vi phát triển 17/16/3/3 và 1 ngoài; kiểm tra 1/4/14/14 và 7 ngoài. Mỗi bên đủ năm nhóm và bốn điều theo ID, nhưng kiểm tra Điều 11 chỉ có clarify, không có answer mới; không tuyên bố đo được tìm kiếm answer Điều 11 mới.
- Tạo docs/SESSION_3_4_POLICY.md và docs/results/session_3_4_policy_20261130.json; cập nhật hướng dẫn, bảng duyệt và README. Kế hoạch giữ tên trường proposed_targets để tương thích với bài tập, trạng thái quyết định đã selected. Bước tiếp theo là người dùng đối chiếu nhãn/nhóm EV001–EV010 trước, rồi tiếp tục các câu và ba TODO.

- Kiểm tra trực tiếp bằng Conda ml_env: split_questions_exercise.py --inspect thành công (mã 0); mã băm bốn tệp được bảo toàn khớp; cổng xác nhận báo đúng còn nhãn chưa được xác nhận; thư mục kết quả chia chưa tồn tại. Chưa chạy tìm kiếm hoặc đánh giá tập kiểm tra.

## 30/11/2026 — Bắt đầu buổi 3.4: rà soát nhãn và khung chia theo nhóm

- Đọc lại hướng dẫn, tiến độ, 80 câu, dữ liệu luật, công cụ kiểm tra, metadata lịch sử và chương trình đánh giá. Chạy validator bằng Conda ml_env: 80 câu hợp lệ, mã 0. Mã băm câu hỏi và nguyên văn các mục tham chiếu khớp báo cáo nội dung đã duyệt buổi 3.3. Giữ nguyên 80 approved hiện có do đợt trước; theo yêu cầu buổi này, chưa tự coi đó là người dùng đã xác nhận nhãn/đáp án và phương án chia.
- Tạo docs/SESSION_3_4_REVIEW.md gồm đủ 80 câu, ý đáp án/dữ kiện hỏi thêm/phản hồi ngoài phạm vi, mã/khoản/URL và nhóm để người dùng đọc, xác nhận theo cụm. Danh sách xác nhận người dùng trong kế hoạch hiện rỗng. Chưa sửa nhãn hoặc chuyển trạng thái câu gốc trong lượt này.
- Rà lịch sử: 33 nhóm chứa 35 câu đã từng chạy/xem, câu sửa từ nguồn đã chạy hoặc biến thể liên quan cần vào phát triển theo phương án thận trọng. Mục tiêu 30/50 không chứa đủ phần này; đề xuất 40/40 và thêm năm nhóm EV020/EV038/EV041/EV057/EV073 để bổ sung loại/phạm vi. Đề xuất chưa được người dùng xác nhận. Phát hiện toàn bộ answer Điều 11 hiện thuộc phần đã dùng; nếu giữ bộ 80, kiểm tra Điều 11 chỉ còn clarify, không đủ đo tìm kiếm answer mới về Điều 11.
- Đã hỏi người dùng về lịch sử dùng câu để chỉnh hệ thống và lựa chọn giữ bộ 80/phương án 40/40 hoặc bổ sung tình huống Điều 11 mới; chưa nhận câu trả lời trong giai đoạn chuẩn bị. Giữ used_for_tuning chưa xác minh, không tự chuyển true/false. Tạo data/evaluation/split_plan.json lưu mã băm nguồn, nhóm bắt buộc, năm nhóm bổ sung đang đề xuất, mục tiêu và xác nhận còn trống; chưa gán hai tập.
- Tạo split_questions_exercise.py với ba TODO có đầu vào/đầu ra/gợi ý: group_questions, assign_groups, check_disjoint. Phần chạy đã chuẩn bị đối chiếu nguồn, kiểm tra mất/lặp câu, nội dung/trạng thái/mã luật, nhóm bắt buộc và phân bố; chỉ ghi thư mục mới sau khi các TODO đúng và người dùng xác nhận nhãn, nhóm, phương án. Bản gốc sẽ được chụp nguyên byte cùng development.json, test_final.json và split_manifest.json ở bước ghi sau này.
- Tạo dev_retrieval_demo.py để chạy riêng development.json qua manifest và hàm tìm kiếm/đánh giá hiện có, không có lựa chọn chạy tập cuối kỳ. Chỉ answer được tính Hit@3; clarify/out_of_scope ghi chưa chấm hành vi. Chưa chạy tìm kiếm trong lượt này, chưa có kết quả phát triển; tập cuối kỳ dành tuần 7.
- Kiểm tra thực tế: hai tệp Python biên dịch cú pháp thành công; --inspect mã 0, đếm 35 câu/33 nhóm bắt buộc phát triển, 0 câu xác nhận buổi 3.4; lệnh bài tập và --write dừng TODO 1 mã 2, không tạo đầu ra; runner phát triển dừng mã 1 vì chưa có split_manifest, trước khi gọi tìm kiếm. Chưa kiểm tra thuật toán ba TODO hoặc lưu bản chia vì người dùng chưa viết code. Dữ liệu luật, câu hỏi gốc, lịch sử cũ và evaluate_retrieval.py giữ nguyên mã băm.
- Thêm docs/SESSION_3_4.md giải thích dict/set, thứ tự sorted, kế hoạch có thể lặp lại, giới hạn chia và lệnh Windows hiện tại/tương lai. Báo cáo chuẩn bị tại docs/results/session_3_4_pre_split_review_20261130.json. Còn chờ người dùng xác nhận nhãn/phương án/lịch sử và gửi từng TODO để đối chiếu, chỉ lỗi cho tự sửa; sau đó mới lưu hai tập, thống kê thực tế và chạy riêng tập phát triển. Buổi 3.4 chưa hoàn thành.

## 30/11/2026 — Kiểm tra lại theo checklist cuối buổi do người dùng chốt

- Ghi nhận tiêu chí người dùng: buổi 3.3 hoàn thành khi có bản nháp đầy đủ và công cụ chạy được; câu còn draft được duyệt tiếp ở 3.4. Không coi việc duyệt mọi câu hay xác minh toàn bộ lịch sử điều chỉnh là điều kiện bắt buộc thêm. Bộ hiện có đã approved theo các yêu cầu trước, giữ nguyên.
- Kiểm tra trực tiếp sáu tiêu chí kỹ thuật: đủ 80 câu/Điều 11–14/năm nhóm; 60 answer có mã căn cứ và ý đáp án; 12 clarify có dữ kiện hỏi thêm; ba cặp diễn đạt lại chung nhóm; đủ 15 câu Q01–Q15 tuần 2 có ánh xạ EV và development_candidate=true; validator phát hiện dữ liệu lỗi. Chưa chia tập.
- Tạo hai bản sao trong bộ nhớ: lặp EV001 thì báo câu 2 trùng câu 1; thay expected_ids bằng law99-999 thì báo đúng mã không thuộc luật đã duyệt. Chạy CLI đầy đủ trên bộ thật bằng Conda ml_env thành công, mã 0; kiểm tra byte tệp câu hỏi không thay đổi.
- Tạo docs/SESSION_3_3_CHECKLIST.md và docs/results/session_3_3_user_checklist_20261130.json, kèm ba ví dụ giải thích căn cứ EV002/law13-003, EV003/law12-002, EV004/law14-021. Không tự đánh dấu người dùng đã hiểu: khả năng người học tự giải thích chưa được đánh giá trực tiếp, cần người dùng tự trình bày/tự kiểm tra. Cập nhật bản chốt với đúng tiêu chí người dùng.
- Theo tiêu chí đầu ra dữ liệu/công cụ vừa chốt, **buổi 3.3 hoàn thành**. Các câu mới hoặc cần sửa về sau có thể giữ draft và duyệt ở 3.4; phần tự giải thích được ghi riêng như kiểm tra việc học.

## 30/11/2026 — Chốt hoàn thành buổi 3.3 và bàn giao sang 3.4

- Theo yêu cầu tiếp tục hoàn thành buổi 3.3, rà soát lại các đầu ra và phần lịch sử sử dụng còn chưa xác minh. Xác nhận đủ 80 câu approved, 0 draft, 77 nhóm; ghi chú đối chiếu đủ từng câu và cả tám trường, ba hàm kiểm tra đã hoàn thiện. Không sửa thêm câu hỏi/ý đáp án hoặc dữ liệu luật trong lượt chốt.
- Rà soát Git: git diff 2b7cac9 -- src/tfidf_search.py src/text_preparation.py không có khác biệt so với mốc kết thúc tuần 2; lịch sử hai tệp có các commit triển khai TF-IDF và hoàn thành tuần 2. Báo cáo buổi 3.2 ghi không chỉnh thuật toán trong lượt đo. Không suy bằng chứng có giới hạn này thành đã xác minh không từng dùng câu hỏi điều chỉnh ở mọi nơi.
- Hoàn thành việc ghi lịch sử với độ chắc chắn thực tế: giữ 32 câu nguyên dạng đã chạy, một câu sửa từ nguồn đã chạy và 35 development_candidate; used_for_tuning vẫn null, không tự gắn false/true. Ghi history_review kèm lệnh/báo cáo căn cứ trong manifest. Phần cần người dùng xác nhận chuyển thành thông tin bàn giao buổi 3.4 trước khi tuyên bố tập kiểm thử chưa từng xem; không bịa lịch sử để chốt buổi.
- Chạy lại kiểm tra đầy đủ bằng Conda ml_env: 80 câu hợp lệ, mã thoát 0; thống kê 20 knowledge, 25 application, 15 exception, 12 insufficient_information, 8 out_of_scope; 60 answer, 12 clarify, 8 ngoài phạm vi; phạm vi 18/20/17/17 và 8 ngoài phạm vi. Tham chiếu kết quả 10 kiểm tra tự động đã đạt từ báo cáo duyệt, xác nhận mã validator không đổi nên không chạy lặp lại không cần thiết.
- Tạo docs/SESSION_3_3_COMPLETION.md và docs/results/session_3_3_completion_20261130.json với checklist đầu ra, thống kê, kết quả lệnh cuối, mã băm và lịch sử có giới hạn. Cập nhật trạng thái session_status=complete trong manifest, README và hướng dẫn; giữ nguyên các báo cáo lịch sử. Không chia tập hoặc chấm chất lượng tìm kiếm, không thay code tìm kiếm.
- **Buổi 3.3 hoàn thành trong phạm vi soạn, đối chiếu, duyệt, kiểm tra và theo dõi bộ câu hỏi.** Việc xác nhận lịch sử chưa biết được bàn ở buổi 3.4; chưa có căn cứ tuyên bố bất kỳ tập nào là kiểm thử chưa từng xem. Bước tiếp theo là hướng dẫn buổi 3.4 khi người dùng yêu cầu.

## 30/11/2026 — Buổi 3.3 bước 4: đối chiếu và duyệt nội dung 80 câu theo yêu cầu

- Người dùng yêu cầu giúp hoàn thành chính xác bước 4. Đọc lại hướng dẫn, tài liệu, 80 câu, metadata và nguyên văn từng mục luật được tham chiếu; mở lại nguồn IFAB Điều 11–14 hiển thị 2026/27, trang thay đổi và ảnh bảng 14.3. Không lấy kết quả tìm kiếm làm đáp án, không duyệt chỉ vì validator trả mã 0.
- Đối chiếu question, expected_behavior, từng ý expected_points, từng ID căn cứ, category và group_id. Các ID của answer được xét như các lựa chọn đủ căn cứ riêng; ID của clarify là ngữ cảnh để hỏi thêm; ngoài phạm vi theo PROJECT_BRIEF, không bịa đáp án luật ngoài tập. Ghi nhận xét và căn cứ/URL/phiên bản/mã băm nguyên văn cho đủ 80 ID trong báo cáo.
- Chỉnh nội dung đúng bảy câu trước duyệt: EV002 bỏ yêu cầu giải thích nhánh không được hỏi; EV004 bổ sung hỏi bộ phận chạm lại khi cố ý để phân biệt lỗi dùng tay; EV024 thay tham chiếu luật cũ bằng phân biệt tám giây và năm giây cuối; EV039 bổ sung yếu tố chiến thuật, lợi thế và căn cứ law12-017/law12-014; EV061 làm rõ câu vô tình hai chân đồng thời, vào cầu môn trực tiếp, không lỗi khác; EV071 bổ sung mốc vị trí chân lúc bóng được đá và law14-003; EV080 thu gọn phản hồi ngoài phạm vi. Giữ mọi ID/category/expected_behavior/group_id.
- Sau đối chiếu, chuyển 80 câu và metadata current_questions tương ứng sang approved theo ủy quyền người dùng; không ghi như người dùng đã tự đọc. Hiện 80 approved, 0 draft; cơ cấu nhóm, phạm vi và 77 group_id giữ nguyên. Không đổi dữ liệu luật 71 mục, bộ câu hỏi cũ hoặc mã validator/tìm kiếm.
- Cập nhật lịch sử trung thực: có 32 câu nguyên dạng hiện tại từng chạy; EV061 sửa từ S03 đã chạy nên previously_evaluated của câu hiện tại là false, nhưng source_question_previously_evaluated=true và development_candidate vẫn true. Giữ 35 ứng viên phát triển theo nguồn/biến thể; chưa gán tập. used_for_tuning vẫn null ở các mục do không có căn cứ xác minh từng câu/nhóm đã dùng điều chỉnh gì. Duyệt nội dung không tự xác nhận lịch sử điều chỉnh.
- Chạy CLI đầy đủ và --summary-only trong Conda ml_env, mã 0, đếm 80 approved/0 draft; 60 answer, 12 clarify, 8 ngoài phạm vi; 18/20/17/17 câu Điều 11/12/13/14. Chạy 10 kiểm tra test_validate_questions.py, tất cả đạt; validator không sửa dữ liệu. Kiểm tra nhóm diễn đạt lại nhất quán; dữ liệu luật, câu hỏi cũ và validator giữ nguyên mã băm.
- Lưu docs/results/session_3_3_content_review_20261130.json và .md với chênh lệch từng trường, ghi chú 80 câu, nguồn và đầu ra kiểm tra. Cập nhật README, SESSION_3_3, QUESTION_SET_REVIEW và manifest, giữ nguyên các báo cáo draft trước đây làm lịch sử. Tên questions_draft.json không đổi, trạng thái thực tế được đọc từ review_status.
- **Bước 4 hoàn thành phần duyệt nội dung**, thống kê và nhật ký đã cập nhật. Còn người dùng xác nhận lịch sử dùng câu điều chỉnh trước khi chốt vai trò tập ở buổi 3.4; các khoảng trống độ phủ đã liệt kê vẫn giữ. Chưa chia tập, chưa chạy TF-IDF trên bộ 80 câu và chưa công bố chất lượng tìm kiếm/hỏi lại/ngoài phạm vi.

## 30/11/2026 — Buổi 3.3 bước 3: mở rộng đủ 80 câu draft

- Theo yêu cầu tiếp tục bước 3, đọc lại tài liệu, dữ liệu luật approved bản 2026/27, bộ 30 câu cũ và phần kiểm tra đã hoàn thành. Giữ nguyên cả tám trường của EV001–EV004, dữ liệu luật, câu hỏi cũ, bộ kiểm tra và báo cáo lịch sử.
- Bổ sung 76 câu, tổng EV001–EV080: 20 knowledge, 25 application, 15 exception, 12 insufficient_information, 8 out_of_scope. Có 60 answer, 12 clarify, 8 ngoài phạm vi. Phân bổ: Điều 11 có 18, Điều 12 có 20, Điều 13 có 17, Điều 14 có 17; 8 ngoài phạm vi không gắn ID. Toàn bộ 80 draft, 0 approved, không tự duyệt câu hoặc ý đáp án.
- Dùng lại đủ 15 câu Điều 11 tuần 2 và 15 Điều 12 cũ, bổ sung các trường cấu trúc mới và ý đáp án. Ngoài EV002/S01 đã có, dùng lại S04 và S03 buổi 3.2 ở EV058, EV061. Tổng 33 câu nguyên dạng đã từng chạy đánh giá. Lưu nguồn, mã cũ, URL/khoản căn cứ, phiên bản và review_required cho từng câu trong question_review_manifest.json. Không sao chép confirmed cũ thành approved mới.
- Có 77 group_id; ba cặp diễn đạt lại: EV001/EV019 nhận trực tiếp từ ném biên, EV002/EV050 phạt gián tiếp vào cầu môn đối phương, EV003/EV037 pha xoạc liều lĩnh giữa sân. Các cặp giữ cùng hành vi/căn cứ và nhóm, cờ development_candidate lan theo nhóm có câu đã chạy, tổng 35 ứng viên phát triển. used_for_tuning vẫn null vì chưa có xác nhận lịch sử điều chỉnh; chưa gán tập nào.
- Các câu clarify ghi dữ kiện cần hỏi theo nhánh, như chủ động chơi/cứu thua, tư thế tay/vị trí, tùy chọn giải đấu, loại quả phạt, vào sớm và tác động, vô tình/cố ý hai chạm, thủ môn cùng vi phạm. Các câu ngoài phạm vi ghi phản hồi nêu giới hạn Điều 11–14, không bịa đáp án, bao gồm luật khác và dự đoán kết quả. Đây là nhãn mục tiêu, không thêm tính năng hỏi lại/từ chối vào app.
- Chạy CLI đầy đủ và --summary-only trong Conda ml_env: cả hai mã 0, thống kê đúng 80 câu và 77 nhóm; toàn bộ mã căn cứ thuộc luật approved cùng phiên bản. Kiểm tra độc lập không trùng ID/câu hỏi nguyên dạng, nhóm diễn đạt lại nhất quán, gốc bốn câu không đổi. Chạy 10 kiểm tra test_validate_questions.py, tất cả đạt. Mã băm luật, câu hỏi cũ và validator khớp trước mở rộng; không chạy tìm kiếm hoặc chia tập.
- Lưu kết quả thực tế, mã băm, lịch sử và độ phủ tại docs/results/session_3_3_expansion_20261130.json; cập nhật README, SESSION_3_3, QUESTION_SET_REVIEW và manifest. Bảng duyệt có đủ 80 câu. Số mục tham chiếu trực tiếp: Điều 11 là 4/4, Điều 12 là 13/31, Điều 13 là 10/11, Điều 14 là 15/25. Liệt kê các mục chưa được tham chiếu để người dùng cân nhắc, không tuyên bố đã có câu riêng cho mọi mục luật.
- **Bước 3 hoàn thành.** Tiếp theo người dùng đối chiếu từng câu/ý đáp án và xác nhận lịch sử dùng điều chỉnh trước khi approved. Buổi 3.3 chưa hoàn thành bước duyệt; chia tập và đánh giá chất lượng vẫn để buổi 3.4 trở đi.

## 30/11/2026 — Buổi 3.3 bước 2: hoàn thành ba hàm kiểm tra câu hỏi

- Theo yêu cầu giúp hoàn thành bước 2, đọc lại hướng dẫn, tài liệu, dữ liệu và mã người dùng. Ba TODO chưa có thuật toán; hoàn thiện trực tiếp trong src/validate_questions.py, giữ chú thích để người dùng đọc hiểu. Không sửa câu hỏi, đáp án, trạng thái duyệt hoặc dữ liệu luật.
- check_duplicate_ids dùng dict lưu vị trí đầu của từng ID, báo cả vị trí hiện tại/vị trí đầu; khi lặp ba lần vẫn giữ vị trí đầu. check_expected_ids duyệt từng mã của từng câu và báo mã không có trong tập luật approved. check_answer_requirements dùng hai điều kiện độc lập để báo answer thiếu expected_ids và/hoặc expected_points; clarify/out_of_scope cho phép không gắn mã luật.
- Thêm tests/test_validate_questions.py với 10 kiểm tra hợp đồng dữ liệu: bộ câu hỏi thật không bị sửa/tự duyệt, mã trùng nhiều lần, nhiều mã luật sai, answer thiếu từng/cả hai danh sách, clarify/out_of_scope ID rỗng nhưng cần ý phản hồi, loại luật draft, tổng hợp nhiều lỗi, kiểu dữ liệu sai, tập câu hỏi rỗng. Chạy bằng Python Conda ml_env: 10/10 đạt, mã thoát 0. Không chạy lại toàn bộ các kiểm tra cũ vì không sửa phần đọc dữ liệu/tìm kiếm/đánh giá trước đó.
- Chạy lệnh kiểm tra đầy đủ trên questions_draft.json: bốn câu hợp lệ về cấu trúc/tham chiếu. Chạy --summary-only đếm 4 draft, 0 approved; 3 answer, 1 clarify; bốn nhóm kiến thức/áp dụng/ngoại lệ/thiếu thông tin, mỗi Điều 11–14 có một câu. Trên bản sao trong bộ nhớ tạo lỗi trùng EV001, mã law99-999 và EV002 thiếu hai danh sách: phát hiện đủ bốn lỗi cụ thể. Không ghi dữ liệu lỗi vào bộ thật.
- Kiểm tra mã băm dữ liệu luật và bộ câu hỏi cũ khớp hồ sơ. Lưu kết quả, ví dụ lỗi và thống kê tại docs/results/session_3_3_validator_20261130.json. Cập nhật README, SESSION_3_3, QUESTION_SET_REVIEW và trạng thái giai đoạn trong question_review_manifest.json; báo cáo trước đây giữ nguyên.
- **Bước 2 hoàn thành.** Kiểm tra này chỉ xác nhận cấu trúc/tham chiếu và các danh sách bắt buộc, không chứng minh đáp án đúng luật hoặc tự chuyển approved. Tiếp theo mở rộng khoảng 80 câu, đối chiếu và duyệt từng câu; chưa chia tập/chạy đánh giá tìm kiếm, buổi 3.3 chưa hoàn thành toàn bộ.

## 29/11/2026 — Buổi 3.3 bước 1: hỗ trợ soạn EV002–EV004 theo yêu cầu

- Người dùng yêu cầu giúp hoàn thành bước 1. Đọc lại hướng dẫn, tài liệu và nội dung luật đã duyệt; giữ nguyên EV001, dữ liệu luật, bộ câu hỏi cũ và ba TODO. Soạn ba câu mới trong questions_draft.json, toàn bộ giữ draft chờ người dùng duyệt.
- EV002: knowledge/answer, quả phạt gián tiếp đi thẳng vào cầu môn đối phương, căn cứ law13-003; ghi rõ không công nhận bàn và phát bóng cầu môn. Câu dùng lại nguyên S01 buổi 3.2, đã đánh dấu lịch sử previously_evaluated và development_candidate, không giả định đã dùng điều chỉnh hệ thống.
- EV003: application/answer, pha xoạc liều lĩnh có tiếp xúc ở giữa sân khi bóng đang trong cuộc và trọng tài đã dừng, loại điều kiện dùng lực quá mức/tước cơ hội ghi bàn rõ rệt; căn cứ law12-002, ý đáp án phạt trực tiếp và thẻ vàng. Các dữ kiện giới hạn giúp tránh phải đoán mức lỗi/vị trí/lợi thế.
- EV004: insufficient_information/clarify, câu hỏi phạt đền hai chạm chưa đủ dữ kiện; căn cứ law14-021. expected_points yêu cầu hỏi vô tình ngay khi sút hay cố ý, có bàn hay không nếu vô tình, lỗi thủ môn nếu vô tình không có bàn; không kết luận sớm. Mỗi tình huống có group_id riêng, không gom theo số điều.
- Cập nhật question_review_manifest.json, danh sách cần duyệt, SESSION_3_3 và README. Thống kê mới: 4 draft, 0 approved; knowledge, application, exception, insufficient_information mỗi nhóm 1, out_of_scope 0; 3 answer, 1 clarify; mỗi Điều 11–14 có 1 câu theo ID căn cứ, tổng 4 group_id.
- Kiểm tra trực tiếp bằng Conda ml_env: phần nền check_structure không có lỗi, các mã căn cứ đều thuộc mục approved bản 2026/27; đối chiếu các ý với nguyên văn tương ứng. --summary-only mã 0 và đếm đúng; kiểm tra đầy đủ vẫn dừng TODO 1 mã 2. Chưa tuyên bố bộ kiểm tra hoàn chỉnh. Mã băm dữ liệu luật, câu hỏi cũ và src/validate_questions.py giữ nguyên; không chạy TF-IDF, không chia tập.
- Chi tiết tại docs/results/session_3_3_first_three_20261129.json. Bước 1 đã có bản nháp ba câu để người dùng học/đối chiếu; tiếp theo viết ba TODO, gửi code để xem và kiểm tra các trường hợp hợp lệ/lỗi. Các câu vẫn chờ duyệt; chưa mở rộng khoảng 80 câu, chưa hoàn thành toàn bộ buổi 3.3.

## 29/11/2026 — Bắt đầu buổi 3.3: cấu trúc câu hỏi, ví dụ và khung kiểm tra

- Đọc AGENTS, README, tiến độ, dữ liệu 71 mục approved bản 2026/27, mã đọc/lọc/validator và chương trình đánh giá. Đọc bảng 15 câu Điều 11 tuần 2 và JSON hiện có 30 câu gồm 15 Điều 11, 15 Điều 12. Giữ nguyên dữ liệu luật, bộ câu hỏi cũ và các báo cáo.
- Tạo data/evaluation/questions_draft.json theo tám trường: id, question, category, expected_behavior, expected_ids, expected_points, group_id, review_status. Hiện chỉ lưu EV001 lấy câu Q11 cũ về nhận trực tiếp từ ném biên, căn cứ law11-003; expected_points do AI soạn nên vẫn draft. Có 1 draft, 0 approved, 1 nhóm exception/answer, phạm vi Điều 11, 1 nhóm tình huống. Điều 12–14 chưa có câu trong bản nháp mới.
- Tạo docs/SESSION_3_3.md giải thích cấu trúc, ví dụ, cách tự viết ba câu EV002–EV004 và đối chiếu căn cứ; chờ người dùng gửi trước khi mở rộng. Đề xuất ngân sách tổng 80 câu (đã tính câu cũ dùng lại), bao phủ 20 knowledge, 25 application, 15 exception, 12 insufficient_information và 8 out_of_scope. Đây là kế hoạch, chưa phải số câu đã soạn.
- Tạo data/evaluation/question_review_manifest.json và docs/QUESTION_SET_REVIEW.md để theo dõi nguồn gốc, danh sách cần duyệt và ứng viên cũ. Cả 30 câu cũ đã được chạy đánh giá; chưa có căn cứ xác nhận từng câu dùng để điều chỉnh nên used_for_tuning=null, cần người dùng xác nhận. Đánh dấu development_candidate=true để lưu ý ở buổi 3.4, chưa chia tập. Nhãn confirmed cũ không tự chuyển thành approved theo cấu trúc mới.
- Tạo src/validate_questions.py, dùng lại load_rules, validate_data và filter_approved_rules. Chuẩn bị kiểm tra dạng trường và thống kê; giữ ba TODO với đầu vào/đầu ra/gợi ý cho người dùng: mã câu trùng, mã expected_ids thuộc tập luật đã duyệt, câu answer có căn cứ và ý đáp án. Hành vi clarify/out_of_scope chỉ là nhãn kỳ vọng; không triển khai tính năng này trong app.
- Kiểm tra bằng Conda ml_env: biên dịch cú pháp thành công; --summary-only đếm đúng 1 draft/0 approved, mã thoát 0 và ghi rõ chưa chạy ba TODO. Lệnh kiểm tra đầy đủ dừng đúng TODO 1, mã thoát 2. Phần nền nhận ra thiếu group_id, ý đáp án trắng và kiểu expected_behavior sai mà không lỗi ngoài dự kiến. Chưa chạy các thuật toán TODO hoặc tuyên bố validator hoàn chỉnh. Mã băm dữ liệu luật và câu hỏi cũ giữ nguyên; liên kết tài liệu mới tồn tại. Chi tiết tại docs/results/session_3_3_setup_20261129.json.
- Còn chờ: người dùng tự soạn/gửi ba câu để góp ý, tự viết ba TODO rồi kiểm tra các trường hợp hợp lệ/lỗi, tiếp tục mở rộng khoảng 80 câu và duyệt từng câu/ý đáp án. Chưa thực hiện đánh giá chất lượng hoặc chia tập; buổi 3.3 chưa hoàn thành.

## 29/11/2026 — Hoàn thành buổi 3.2: chạy ứng dụng và năm câu sau duyệt

- Người dùng báo đã hoàn thành bước 2. Đọc lại hướng dẫn, dữ liệu và mã hiện có; chạy bước 3 đã được yêu cầu từ đầu buổi. Dùng Python Conda ml_env, giữ nguyên bộ tìm kiếm, dữ liệu, nhãn câu hỏi và các báo cáo lịch sử.
- Đọc/lọc đủ 71 mục approved, validator không có lỗi; khởi tạo lại TF-IDF bằng build_search_index trên tập hiện tại, ma trận (71, 618). Chạy đúng hai câu Điều 13, hai câu Điều 14 và câu Q11 việt vị tuần 2 đã chuẩn bị trong SESSION_3_2.md.
- S01 top 3: law13-003 (0,5789), law12-001 (0,2490), law13-011 (0,2232). S02: law13-009 (0,6717), law13-008 (0,2589), law12-017 (0,2278). S03: law14-008 (0,4162), law14-021 (0,3914), law14-014 (0,3774). S04: law14-012 (0,4408), law14-021 (0,4089), law14-003 (0,4086). S05: law11-003 (0,5643), law11-001 (0,4877), law11-004 (0,4168).
- Kết quả bộ năm câu: Hit@3 5/5, mã chấp nhận đứng đầu 4/5. Tất cả 15 kết quả có điểm dương, xếp giảm dần, tối đa ba mỗi câu; ID, khoản, nội dung, URL và phiên bản khớp dữ liệu nguồn. Đây là kiểm tra nhỏ, không suy rộng thành độ chính xác toàn bộ chatbot.
- Chạy app.py bằng subprocess mới, đi qua menu 1, nhập liên tiếp năm câu, nhập 0 về menu rồi 0 thoát; mã thoát 0. Ứng dụng nạp 71 mục; phần hiển thị từng kết quả và thứ tự khớp hàm search_rules, gồm số khoản và URL. Lưu nguyên đầu ra dòng lệnh để truy lại.
- Phân tích S04 chưa tốt: hỏi vị trí chân thủ môn nhưng mục đúng law14-003 ở hạng 3. Tính đóng góp TF-IDF thực tế: law14-012 được điểm nhiều từ đá/môn/thì/thủ; law14-021 được điểm cao từ chân/đá/thì. Các từ chung làm mục về hậu quả vi phạm và hai chạm đứng trước mục về vị trí. Chưa chỉnh thuật toán hoặc nhãn để thay đổi kết quả; cải thiện xử lý cụm từ/tách từ là hướng thử cho buổi sau và cần đánh giá lại.
- Lưu báo cáo Markdown, JSON chi tiết và bản ghi app tại docs/results/session_3_2_after_approval_20261129_153247_533044.md, .json và .app.txt. Cập nhật README và SESSION_3_2 với trạng thái thực tế. **Buổi 3.2 đã hoàn thành các đầu ra được yêu cầu**; hạn chế còn lại là xếp hạng S04 và chất lượng chưa được đo trên tập Điều 13–14 rộng hơn.

## 29/11/2026 — Hoàn thành bước 1: đối chiếu và duyệt 35 mục Điều 13–14 còn lại

- Theo yêu cầu người dùng, thực hiện bước 1 để hoàn thành phần đối chiếu/duyệt của buổi 3.2. Đọc lại AGENTS, README, tiến độ, bảng đối chiếu, dữ liệu, validator và bộ lọc. Không sửa mã hai TODO người dùng đã hoàn thành.
- Mở lại trang Điều 13, Điều 14 và thay đổi luật IFAB, xác nhận hiển thị 2026/27. Kiểm tra mã băm hai HTML và ảnh bảng 14.3 đã lưu khớp hồ sơ nguồn; phân tích độc lập các article, loại phần gạch bỏ, giữ phần thêm. Bản trích khớp đủ 27 đoạn Điều 13 và 52 đoạn Điều 14. Mở lại ảnh chính thức, đọc đủ 10 hàng và hai cột kết quả với các nhánh tác động, hai chạm, cùng vi phạm và kỷ luật.
- Đối chiếu từng mục với nguyên văn/diễn giải, ID, khoản, URL và phiên bản. Không đưa câu tự động cảnh cáo khi thủ môn/người sút cùng vi phạm đã bị xóa trở lại. Giữ nguyên ngoại lệ no retake vẫn phải xét phạt gián tiếp và ngoại lệ thủ môn cùng vi phạm khi vô tình hai chạm. Bảng LAW13_14_REVIEW.md có ghi chú đối chiếu riêng cho cả 35 mục trong đợt này.
- Chỉnh đúng ba trường explanation_vi: law14-007 thay “sút lại” bằng ra tín hiệu lần nữa cho thực hiện quả phạt đền (quả sút chưa diễn ra); law14-008 và law14-021 thay cách dịch hẹp “cẳng chân” bằng “bàn chân hoặc phần chân không dùng sút” để bao quát foot or leg. Đồng bộ duy nhất explanation_vi của R06 trong bản chép bảng đầu vào bài tập. Không sửa ô nguyên văn, ảnh, HTML, ID, section, original_text, source_url hoặc edition.
- Chuyển đúng 35 mục còn draft sang approved sau đối chiếu. 35 mục Điều 11–12 và law13-009 đã duyệt trước đó giữ nguyên. Preview cũ và ánh xạ nguồn giữ nguyên. Dữ liệu chính hiện có 71 approved, 0 draft: Điều 11 có 4, Điều 12 có 31, Điều 13 có 11, Điều 14 có 25.
- Chạy CLI validate_data.py trong Conda ml_env: 71 mục hợp lệ, mã thoát 0. Kiểm tra bộ lọc: lấy đủ 71 approved; trên bản sao trong bộ nhớ, chuyển một mục thành draft thì mục đó bị loại và còn 70 mục. Chạy lại hai hàm bài tập với nguồn vào đã đồng bộ: 10/10 hàng khớp từng trường sau chuẩn hóa khoảng trắng. Không cần tạo preview mới hoặc thay đổi môi trường.
- Lưu mã băm trước/sau, danh sách 35 ID, các trường thay đổi, ghi chú từng mục và kết quả kiểm tra tại docs/results/session_3_2_review_20261129.json. Cập nhật README, SESSION_3_2, bảng đối chiếu và hồ sơ nguồn; báo cáo trước duyệt giữ nguyên làm lịch sử.
- **Bước 1 hoàn thành.** Còn bước khởi động lại ứng dụng để tạo lại chỉ mục và chạy/lưu bộ năm câu sau duyệt (hai Điều 13, hai Điều 14, một việt vị tuần 2). Chưa chạy bộ năm câu trong nhiệm vụ này, chưa công bố chất lượng tìm kiếm Điều 13–14 hoặc kết luận toàn bộ buổi 3.2 hoàn thành.

## 24/11/2026 — Đối chiếu và duyệt riêng law13-009 theo yêu cầu người dùng

- Người dùng giao trợ lý thực hiện việc đối chiếu vừa hướng dẫn cho law13-009. Đọc lại hướng dẫn, tài liệu liên quan, dữ liệu và công cụ kiểm tra; phạm vi duyệt là đúng mục này.
- Mở lại nguồn IFAB chính thức khoản 13.3: https://www.theifab.com/laws/latest/free-kicks/#offences-and-sanctions, trang hiển thị bản 2026/27. Kiểm tra bản HTML đã lưu có SHA-256 khớp hồ sơ nguồn, mùa đang chọn 2026/27; nguyên văn mục khớp đoạn P022 trong article offences-and-sanctions, không có thẻ thêm/xóa trong đoạn.
- Đối chiếu diễn giải: giữ quy tắc đá lại khi đối phương không đủ khoảng cách và ngoại lệ lợi thế; giữ ngoại lệ cho tiếp tục khi chủ động đá nhanh bị đối phương cách dưới 9,15 m chặn bóng; giữ thẻ vàng vì trì hoãn khi đối phương cố ý ngăn đá nhanh. Nguyên văn và diễn giải hiện có đầy đủ, không cần sửa nội dung.
- Chỉ đổi review_status của law13-009 từ draft sang approved bằng thay thế byte cục bộ. So sánh trước/sau: các trường khác của mục này và toàn bộ 70 mục khác giữ nguyên. Không sửa bản preview.
- Chạy CLI validate_data.py bằng Python Conda ml_env: 71 mục hợp lệ, mã thoát 0. Kiểm tra filter_approved_rules: 36 approved, có law13-009; còn 35 draft. Cập nhật trạng thái trong bảng đối chiếu, README và phần đầu hướng dẫn buổi học.
- Bước tiếp theo: đối chiếu 10 mục Điều 13 và 25 mục Điều 14 còn draft. Chưa chạy bộ năm câu sau duyệt vì các mục kỳ vọng khác còn chưa duyệt; buổi 3.2 chưa hoàn thành toàn bộ.

## 24/11/2026 — Kiểm tra hai hàm bài tập Điều 14 đã được người dùng hoàn thành

- Đọc lại hướng dẫn, trạng thái dự án, mã bài tập và bản ghép thử hiện có. Cả row_to_original_text() và to_rule_record() đã có phần triển khai; giữ nguyên code người dùng.
- Chạy kiểm tra trực tiếp trong Conda ml_env với đủ 10 hàng bảng: nguyên văn và các trường ánh xạ khớp từng mục đã chuẩn bị sau chuẩn hóa khoảng trắng; giữ đúng thứ tự hai cột, ngữ cảnh, ID, khoản, URL, phiên bản và trạng thái draft. Các bản ghép trong bộ nhớ đều đạt validate_data và mục bài tập được loại khỏi danh sách approved.
- Chạy CLI validate_data.py cho data/processed/rules.json và data/drafts/rules_law14_table_preview.json: cả hai có 71 mục hợp lệ, mã thoát 0. Bản preview hiện khớp dữ liệu chính; 35 approved và 36 draft. Mã băm hai tệp trước/sau kiểm tra không đổi. Không tạo thêm preview, không ghi đè hoặc tự duyệt dữ liệu.
- Phần code hai TODO đã được kiểm tra. Bước tiếp theo: người dùng đối chiếu từng mục Điều 13–14 qua docs/LAW13_14_REVIEW.md, bắt đầu với law13-009; chỉ chuyển mục thực sự đã kiểm tra trong data/processed/rules.json sang approved và chạy lại validator. Sau khi duyệt dữ liệu cần dùng, khởi động lại TF-IDF và chạy bộ năm câu đã chuẩn bị. Chưa thực hiện kiểm tra tìm kiếm sau duyệt vì 36 mục mới vẫn draft.

## 24/11/2026 — Hoàn thành ghép nguyên văn một hàng bảng Điều 14

- Triển khai `row_to_original_text()` trong `law13_14_draft_exercise.py`, xóa chú thích TODO 1: ghép tên bảng, tình huống, tiêu đề và nội dung hai cột kết quả bằng xuống dòng; thêm ngữ cảnh khi có, giữ nguyên chữ và các nhánh trong từng ô.
- Kiểm tra trực tiếp bằng Python của Conda `ml_env`: cả 10 hàng nguồn khớp `original_text` đã chuẩn bị sau chuẩn hóa khoảng trắng; các trường hợp ngữ cảnh rỗng, thiếu và chứa khoảng trắng/xuống dòng đều đạt, mã thoát 0. Lần gọi kiểm tra đầu bằng `conda run ... python -c` lỗi truyền dấu ngoặc kép trên PowerShell; lần truyền stdin qua `conda run` không có đầu ra xác nhận, nên kết quả trên lấy từ lần chạy trực tiếp Python của `ml_env`.
- Hạn chế: chưa kiểm tra luồng tạo bản ghép thử vì TODO 2 vẫn chưa triển khai. Bước tiếp theo là hoàn thành `to_rule_record()` khi được yêu cầu, rồi chạy chương trình tạo bản ghép thử.

## 24/11/2026 — Buổi 3.2: chuẩn bị Điều 13–14, chờ bài tập và duyệt dữ liệu

- Đọc lại AGENTS.md, README, mô tả dự án, tiến độ, rules.json và bộ đọc/lọc, chuẩn bị văn bản, TF-IDF, validator, bài tập Điều 12, chương trình đánh giá hiện có. Giữ môi trường Conda ml_env; không cài gói hay tạo môi trường mới.
- Xác minh hai trang IFAB Điều 13, Điều 14 và trang thay đổi đang dùng 2026/27, khớp dữ liệu Điều 11–12. Lưu nguyên HTML, header HTTP và ảnh bảng 14.3, kèm thông tin truy nguồn/SHA-256 trong data/raw/IFAB_LAW13_14_SOURCE.md. Cả bốn nguồn tải HTTP 200. Curl gặp lỗi DNS và kiểm tra thu hồi chứng chỉ khi đầu tiên tải; lượt sau dùng IP đã phân giải, HTTPS kiểm tra chứng chỉ và --ssl-revoke-best-effort để lưu thành công.
- Kiểm tra CSS thêm/gạch bỏ, đối chiếu trang thay đổi chính thức và mở ảnh bảng gốc. Giữ nội dung thêm về vô tình hai chạm, từ deliberately; loại câu gạch bỏ về tự động cảnh cáo khi thủ môn và người sút cùng vi phạm. Điều 13 không có thẻ thay đổi trong các article của bản thu thập. Ảnh bảng 14.3 có phần gạch dưới, không nhầm thành xóa.
- Tạo hai bản trích nguồn đánh số đoạn, bản chép 10 hàng bảng và ánh xạ data/drafts/law13_14_record_map.json. Bảng docs/LAW13_14_REVIEW.md phủ cả ba khoản Điều 13 và phần mở đầu, ba khoản Điều 14; truy được từng đoạn Pxxx/hàng Rxx tới ID. Phần mở đầu không có số được ghi 14 (Introduction), không tạo số 14.0. law13-007 giữ cả ngữ cảnh 13.2 và chế tài 13.3, số khoản chính 13.3.
- Bổ sung 36 mục draft vào data/processed/rules.json: 11 mục Điều 13 và 25 mục Điều 14, đủ chín trường, nguyên văn, diễn giải tiếng Việt, điều kiện/ngoại lệ. Các hàng bảng giữ tên cột và mọi nhánh. Riêng R05 giữ cả các hàng dẫn chiếu phía dưới; R03 giải thích no retake không mặc nhiên có nghĩa tiếp tục trận đấu; R06 giữ ngoại lệ thủ môn cũng vi phạm và ngữ cảnh dùng tay. Toàn bộ 35 mục cũ giữ nguyên; mã băm tái dựng chúng khớp ba2544d9f898dfe42c2553c129e93589c7c8d469d2d1809965ef68a908183ee3.
- Tạo law13_14_draft_exercise.py với hai TODO có đầu vào, đầu ra, gợi ý: ghép hàng bảng thành nguyên văn có tên cột; ánh xạ dict chín trường, giữ draft. Phần chạy dùng lại load_rules, validate_data, filter_approved_rules, thay đúng ID trong bản ghép thử để tránh mã trùng, từ chối ghi đè đầu ra. Chưa tự triển khai hai TODO của người dùng. Chạy khung qua subprocess xác nhận dừng tại TODO 1, mã thoát 2, chưa tạo preview; biên dịch cú pháp thành công.
- Chạy validator trong ml_env: 71 mục hợp lệ, không thiếu trường/mã trùng/sai trạng thái/khác phiên bản. Kiểm tra từng đoạn ánh xạ có trong original_text: đủ 27 đoạn Điều 13, 52 đoạn Điều 14; đủ 10 hàng bảng. Tất cả mục mới vẫn draft. Lọc còn 35 approved, không có ID mới trong chỉ mục; ma trận TF-IDF (35, 558).
- Chạy 31 kiểm tra hồi quy hiện có, tất cả đạt. Một số kiểm tra dùng tệp tạm hệ thống nên chạy với quyền ngoài sandbox đã cho phép. Chạy app.py nhập 0, mã thoát 0, hiển thị đúng 35 mục approved và không hiển thị ID draft, dữ liệu giữ nguyên. Chỉnh dòng trạng thái ứng dụng thành mô tả chung về tra cứu mục đã duyệt để vẫn đúng khi người dùng duyệt các điều mới sau này.
- Chạy riêng một câu hồi quy về nhận bóng từ ném biên: law11-003 đứng đầu (0,6145), tiếp theo law11-004 (0,4037), law11-001 (0,3672); khoản và URL khớp dữ liệu. Đây chưa phải bộ năm câu sau duyệt. Chi tiết lưu tại docs/results/session_3_2_preapproval_20261124.json; kết quả đánh giá cũ giữ nguyên.
- Thêm docs/SESSION_3_2.md: giải thích cách chia đoạn Điều 13, chuyển hàng hai chạm Điều 14, thao tác dict/for/f-string, lệnh Windows và kế hoạch năm câu sau duyệt. Cập nhật README và bảng đối chiếu.
- **Còn chờ:** người dùng viết hai TODO và gửi code để được góp ý/chạy thử; người dùng đối chiếu 36 mục và chỉ duyệt từng mục đã xác nhận. Sau đó khởi động lại chỉ mục và chạy/lưu hai câu Điều 13, hai câu Điều 14, một câu việt vị Q11 tuần 2, ghi cả trường hợp tìm chưa đúng. Chưa có kết quả tìm kiếm sau duyệt Điều 13–14; chưa đánh dấu buổi 3.2 hoàn thành. Kiểm tra cấu trúc và độ phủ không thay thế duyệt diễn giải.

## 24/11/2026 — Đối chiếu và xác nhận toàn bộ retrieval_questions.json theo yêu cầu

- Người dùng giao trợ lý tự đối chiếu file câu hỏi. Đọc lại hướng dẫn, tài liệu, bộ câu hỏi, dữ liệu luật đã duyệt và mã đánh giá. Kiểm tra từng câu với nội dung của các expected_ids, gồm các điều kiện/ngoại lệ ở câu hỏi thủ môn, dùng tay, DOGSO, lợi thế, bắt đầu lại trận đấu và việt vị.
- Các expected_ids hiện có phù hợp với nội dung câu hỏi. Giữ danh sách ID, nội dung, nhóm và số khoản của cả 30 câu. Q29 tiếp tục chấp nhận law12-017 hoặc law12-014 vì mỗi mục đều có đủ căn cứ về lợi thế dẫn tới bàn thắng trong tình huống được hỏi.
- Xác nhận thêm 15 nhãn Q16–Q30 từ pending sang confirmed. Q01–Q15 tiếp tục confirmed như người dùng đã xác nhận. Cập nhật label_note của từng câu, giữ căn cứ nội dung, thay phần ghi chờ xác nhận bằng thông tin trợ lý đã đối chiếu theo yêu cầu người dùng ngày 24/11/2026.
- Đọc lại file bằng load_questions, đủ 30 mã duy nhất, tất cả expected_ids tồn tại, thuộc các mục approved, khớp số khoản và phiên bản 2026/27. Dữ liệu luật giữ nguyên mã băm ba2544d9f898dfe42c2553c129e93589c7c8d469d2d1809965ef68a908183ee3. Chạy validate_data.py trong Conda ml_env, 35 mục hợp lệ, mã thoát 0.
- Chạy evaluate_retrieval.py bằng Conda ml_env, đủ điều kiện chấm 30/30 câu, bỏ qua 0 câu, Hit@3 theo ID = 30/30 = 100%. Điều 11 đạt 15/15, Điều 12 đạt 15/15. Báo cáo mới tại docs/results/by_id/hit_at_3_ids_20261124_150225_120880.md, mã thoát 0.
- Đếm thứ hạng mã được chấp nhận, có 25/30 câu đúng ở vị trí đầu, gồm 10/15 câu Điều 11 và 15/15 câu Điều 12. Q02, Q04, Q08, Q09, Q14 có mã đúng đứng sau vị trí đầu. Kiểm tra mã băm câu hỏi/dữ liệu trong báo cáo khớp các file hiện tại.
- Cập nhật README và hướng dẫn đánh giá về 30 nhãn confirmed cùng kết quả thực tế. Phần đối chiếu nhãn và đánh giá trên bộ 30 câu đã hoàn thành. Bước tiếp theo là phân tích các câu chưa đúng ở vị trí đầu và mở rộng đánh giá bằng các cách hỏi khác.

## 24/11/2026 — Bổ sung câu hỏi Điều 12 vào bộ đánh giá theo ID

- Người dùng chỉ ra 15 câu hiện tại đều thuộc Điều 11. Xác nhận đây là bộ kế thừa từ tuần 2. Đọc lại tài liệu, mã đánh giá, bộ kiểm tra và dữ liệu Điều 12 đã duyệt, mở nguồn IFAB chính thức phiên bản 2026/27 để đối chiếu.
- Thêm 15 câu Q16–Q30 vào `data/evaluation/retrieval_questions.json`, gồm 5 câu trực tiếp, 5 câu diễn đạt lại và 5 câu về ngoại lệ. Phủ các khoản 12.1–12.5, dựa vào các nhóm dữ liệu đã duyệt. Ghi expected_ids và căn cứ trong label_note trước khi chạy tìm kiếm.
- Các nhãn mới là pending. Q29 chấp nhận law12-017 hoặc law12-014 vì cả hai mục đều có nội dung đủ trả lời về lợi thế dẫn tới bàn thắng sau nỗ lực dùng tay ngăn bàn không thành công. Các câu khác có một mã đề xuất. Chưa coi bộ 15 câu mới là đánh giá toàn diện mọi nhóm Điều 12.
- Giữ đúng nội dung, mã và nhãn của 15 câu Điều 11 cũ. Người dùng đã xác nhận cả 15 câu trước lượt bổ sung này. Bộ hiện có 30 mã duy nhất, 15 confirmed và 15 pending. Tất cả mã đáp án mới tồn tại, thuộc Điều 12, ở trạng thái approved và cùng phiên bản 2026/27. Mã băm rules.json vẫn là ba2544d9f898dfe42c2553c129e93589c7c8d469d2d1809965ef68a908183ee3.
- Sửa riêng kiểm tra hiển thị bảng nhãn pending để tạo trạng thái pending trên bản sao đầu vào kiểm tra. Bộ kiểm tra nhờ đó hoạt động độc lập với việc người dùng xác nhận các nhãn trong bộ dữ liệu thật.
- Chạy 17 kiểm tra trong test_evaluate_retrieval.py bằng Conda ml_env, tất cả đạt, mã thoát 0. Chạy evaluate_retrieval.py trên bộ 30 câu, mã thoát 0. Báo cáo ghi đủ điều kiện 15/30 câu, Hit@3 theo ID 15/15 trên các câu Điều 11 đã xác nhận. Các câu Điều 12 hiển thị kết quả thật nhưng chưa được chấm vì nhãn còn pending.
- Báo cáo mới lưu tại `docs/results/by_id/hit_at_3_ids_20261124_145208_022519.md`. Trong lần chạy thử này, mã đề xuất của mỗi câu Điều 12 đều xuất hiện trong top 3. Đây là đối chiếu dự đoán với nhãn đề xuất, chưa công bố tỷ lệ chính thức cho Điều 12.
- Cập nhật README và docs/RETRIEVAL_EVALUATION_BY_ID.md với bảng câu hỏi Điều 12, số lượng và trạng thái hiện tại. Bước tiếp theo là người dùng đối chiếu nhãn Q16–Q30 và xác nhận từng câu rồi chạy lại để chấm cả hai điều luật.

## 20/11/2026 — Xác nhận trạng thái sau lần chạy đánh giá của người dùng

- Đọc báo cáo `docs/results/by_id/hit_at_3_ids_20261120_153114_432712.md`, thời điểm 15:31:14 UTC+07. Mã băm dữ liệu luật và bộ câu hỏi khớp tệp hiện tại.
- Dữ liệu có 35 mục approved, gồm 4 mục Điều 11 và 31 mục Điều 12. Phần bổ sung, đối chiếu và duyệt dữ liệu của buổi 3.1 đã hoàn thành.
- Người dùng đã xác nhận nhãn Q01. Bộ câu hỏi có 1 confirmed và 14 pending. Báo cáo chấm 1/15 câu, đạt 1/1 = 100%. Tỷ lệ này áp dụng cho một câu đã xác nhận.
- Phần còn lại của công việc đánh giá theo ID là xác nhận 14 nhãn và chạy lại khi muốn chấm đủ 15 câu. Lượt này kiểm tra báo cáo và đối chiếu mã băm, không chạy lại bộ tìm kiếm hoặc kiểm tra đã đạt trước đó.

## 20/11/2026 — Trợ lý tự đối chiếu và duyệt lại law12-016, law12-017

- Người dùng giao trợ lý tự đối chiếu hai mục sau khi trao đổi về trạng thái draft chờ duyệt lại. Đã thực hiện đối chiếu và duyệt lại riêng hai mục theo yêu cầu này.
- Mở lại trang Điều 12 và trang thay đổi luật chính thức IFAB 2026/27. Kiểm tra dấu gạch bỏ của ba ví dụ trì hoãn, cụm dùng tay ngăn bàn không thành công và các phần bổ sung về điều kiện quá mức, dẫn chiếu Điều 3/15/16 và lợi thế dẫn tới bàn thắng.
- Đối chiếu nguyên văn từng đoạn/tiêu đề và các ghi chú data-explanation với bản HTML đã lưu, sau khi loại chữ trong deletedexplanation. law12-016 khớp 23 phần, law12-017 khớp 17 phần. Mã băm bản nguồn sau chuẩn hóa xuống dòng khớp mốc đã xác minh.
- Đối chiếu bản diễn giải. law12-016 giữ danh sách riêng cho cầu thủ/dự bị, hai lỗi riêng biệt đáng nhận hai thẻ và điều kiện trì hoãn quá mức. law12-017 giữ các ngoại lệ phạt đền, phân biệt dùng tay cố ý/không cố ý, mẹo chuyền bóng cho thủ môn và ngoại lệ lợi thế dẫn đến bàn thắng. Phần nhắc nội dung bị gạch bỏ được trình bày là lịch sử sửa luật.
- Chỉ đổi review_status của law12-016 và law12-017 từ draft sang approved trong rules.json. Kiểm tra toàn bộ JSON trước/sau xác nhận đây là hai trường duy nhất thay đổi. Tổng dữ liệu có 35 mục approved, 0 draft.
- Chạy validate_data.py bằng Python Conda ml_env, 35 mục hợp lệ, mã thoát 0. Bộ lọc trả đủ 35 mục và chỉ mục TF-IDF có kích thước (35, 558).
- Câu thử về trì hoãn quá mức trả law12-016 đứng đầu, điểm 0.605024. Câu thử về thẻ vàng phi thể thao và ngoại lệ phạt đền trả law12-017 đứng thứ hai, điểm 0.333796. Đã đối chiếu số khoản, URL và nội dung các kết quả với JSON. Chạy app.py nhập hai câu liên tiếp, quay về menu và thoát, mã thoát 0.
- Cập nhật README, bảng duyệt và hồ sơ nguồn về kết quả duyệt lại. Code Hit@3 theo expected_ids và dữ liệu nhãn đánh giá giữ nguyên. Có 15 nhãn pending, 0 confirmed. Việc xác nhận nhãn đánh giá là bước riêng tiếp theo.

## 20/11/2026 — Điều chỉnh yêu cầu sửa dữ liệu theo định dạng thêm/xóa IFAB

- Đọc lại hướng dẫn, trạng thái dự án, hồ sơ nguồn, hai mục luật hiện tại, bộ kiểm tra dữ liệu và phần chấm theo ID. Đối chiếu trực tiếp trang chính thức `https://www.theifab.com/law-changes/latest/`, phiên bản 2026/27, nhóm sửa khoản 12.4.
- Trang thay đổi luật đánh dấu gạch bỏ cả ba ví dụ trì hoãn và cụm dùng tay ngăn bàn không thành công. Phần thêm làm rõ điều kiện trì hoãn quá mức, dẫn chiếu Điều 3, 15, 16 và ngoại lệ khi lợi thế dẫn tới bàn thắng. Yêu cầu bổ sung trước đó xuất phát từ việc đọc mất định dạng gạch bỏ.
- Kiểm tra xác nhận bốn nội dung chưa được đưa vào dữ liệu như các trường hợp thẻ vàng còn hiệu lực. Hai mục hiện tại có phần giải thích lịch sử gạch bỏ và ghi chú IFAB. Theo nhánh “nếu chưa thêm, giữ nội dung hiện tại”, giữ nguyên original_text, explanation_vi và các trường khác của law12-016, law12-017. Cả hai tiếp tục là draft.
- Phần chỉnh trong lượt này gồm hồ sơ nguồn `data/raw/IFAB_LAW12_SOURCE.md` và nhật ký `docs/PROGRESS.md`. Dữ liệu vẫn có 35 mục, 33 approved và 2 draft. Mã băm rules.json giữ nguyên `15d6ccc7463dc3c430c5b8d27c96880f8f283a8fc2d558427cd024d81754eb8d`.
- Chạy lại CLI validate_data.py trong Conda ml_env, 35 mục hợp lệ, mã thoát 0. Kiểm tra lại bốn trường hợp chấm theo ID cho kết quả True, True, False, False, gồm cả trả sai mục dù cùng số khoản. Mã nguồn đánh giá và bộ nhãn expected_ids khớp mã băm trước lượt điều chỉnh này.
- Hit@3 tiếp tục chấm theo expected_ids. Hai mục luật và 15 nhãn ID đề xuất vẫn chờ người dùng đối chiếu/xác nhận như trạng thái đã ghi trong lần sửa trước.

## 20/11/2026 — Đối chiếu phiên bản Điều 12 và sửa Hit@3 theo mã mục

- Đọc hướng dẫn, README, PROJECT_BRIEF, tiến độ, hồ sơ nguồn, dữ liệu hiện tại, bảng câu hỏi và bộ đánh giá. Đối chiếu trang IFAB chính thức với bản HTML 2026/27 đã lưu.
- Phát hiện cả ba ví dụ trì hoãn được yêu cầu và cụm dùng tay ngăn bàn không thành công đều nằm trong `deletedexplanation` của bản 2026/27. Ghi rõ dấu hiệu HTML và ghi chú sửa luật trong hồ sơ nguồn. Bản văn do công cụ web đọc có thể vẫn hiển thị nội dung bị gạch bỏ.
- Cập nhật `law12-016` với nguyên văn ghi chú IFAB về trì hoãn và diễn giải rõ các ví dụ đã bị gạch bỏ, dẫn chiếu các quy định hiện hành và điều kiện trì hoãn quá mức. Cập nhật `law12-017` với nguyên văn đoạn Advantage, ghi chú IFAB và diễn giải điều kiện lợi thế dẫn đến bàn thắng. Cách cập nhật giữ đúng phiên bản 2026/27, thay vì đưa các dòng bị gạch bỏ trở lại danh sách thẻ vàng hiện hành.
- Đặt đúng hai mục này về `draft`. ID, số khoản, nguồn và phiên bản giữ đúng dữ liệu. Các mục khác khớp dữ liệu trước lần sửa. Tổng có 35 mục, gồm 33 approved và 2 draft. Hai mục được lọc trước TF-IDF, ma trận chỉ mục `(33, 533)`.
- Thay phép chấm theo section bằng `has_expected_id(results, expected_ids)`, xét giao của các ID trong tối đa ba kết quả với danh sách mã được chấp nhận. Một câu chỉ đóng góp tối đa một lần đạt.
- Tạo `data/evaluation/retrieval_questions.json` từ 15 câu tuần 2, đề xuất ID bằng cách đối chiếu nội dung từng câu với dữ liệu Điều 11. Giữ expected_section làm ngữ cảnh và đánh dấu cả 15 nhãn ID mới là pending, chờ người dùng xác nhận. Bộ câu hỏi Markdown và báo cáo tuần 2 được giữ làm mốc lịch sử.
- Chỉ chấm các nhãn confirmed có danh sách mã hợp lệ. Một câu confirmed vẫn nằm trong mẫu số nếu mục kỳ vọng đang draft và chưa có trong chỉ mục, báo cáo ghi rõ điều này. Nhãn pending có hit=None và được loại khỏi mẫu số. Mã không tồn tại hoặc nhãn sai cấu trúc được báo lỗi. Tập câu hỏi rỗng được xử lý, tỷ lệ nội bộ là 0.0 và báo cáo ghi chưa công bố tỷ lệ khi mẫu số bằng 0.
- Chạy công cụ kiểm tra dữ liệu bằng Python của Conda ml_env, 35 mục hợp lệ, mã thoát 0. Chạy 31 kiểm tra tự động, tất cả đạt. Lượt đầu trong sandbox bị chặn ghi các tệp tạm, lượt chạy ngoài sandbox được cấp quyền hoàn thành. Các kiểm tra bao gồm bốn trường hợp yêu cầu, giới hạn top 3, nhiều ID đúng, nhãn pending, mục chưa có trong chỉ mục, dữ liệu nhãn sai, nguồn kết quả sai, tập rỗng, đọc bảng cũ và từ chối ghi đè báo cáo.
- Kiểm tra trực tiếp bốn đầu vào mô phỏng cho kết quả True, True, False, False lần lượt với mã đúng đầu tiên, mã đúng thứ hai, kết quả rỗng và sai mã cùng số khoản. Tổng hợp 2/4 = 50% trên các đầu vào kiểm tra. Đây là kiểm tra logic, tách với kết quả tìm kiếm thực tế.
- Chạy `evaluate_retrieval.py` trên 15 câu đề xuất, đủ điều kiện chấm 0/15, bỏ qua 15 nhãn pending, chưa công bố tỷ lệ. Báo cáo cuối lưu riêng tại `docs/results/by_id/hit_at_3_ids_20261120_review.md`, có top 3 thực tế, trạng thái nhãn, lý do bỏ qua và mã băm dữ liệu/câu hỏi. Lần chạy thử trước đó cũng nằm trong thư mục by_id. Các báo cáo tuần 2 giữ nguyên.
- Chạy trực tiếp app.py với câu hỏi ăn mừng cởi áo, quay về menu rồi thoát, mã thoát 0. Kết quả đứng đầu là law12-018, ứng dụng hiển thị khoản 12.4 và nguồn. Xác nhận hai mục draft không nằm trong chỉ mục.
- Cập nhật README, bảng duyệt Điều 12 và thêm `docs/RETRIEVAL_EVALUATION_BY_ID.md`. Đang chờ người dùng đối chiếu hai mục luật sửa và xác nhận các expected_ids đề xuất trước khi duyệt lại/chấm chính thức.

## 19/11/2026 — Hoàn thành buổi 3.1, duyệt toàn bộ dữ liệu Điều 12 theo yêu cầu

- Người dùng yêu cầu trợ lý kiểm tra và hoàn thành toàn bộ các mục draft còn lại để kết thúc buổi 3.1. Đã đối chiếu 29 mục còn lại theo phạm vi được giao và duyệt từng mục đạt kiểm tra.
- Đọc lại hướng dẫn, README, tiến độ, bảng duyệt, hồ sơ nguồn và mã đọc/lọc/kiểm tra/tìm kiếm/ứng dụng/đánh giá. Mở trang IFAB chính thức phiên bản 2026/27, sử dụng bản HTML đã lưu có mã băm sau chuẩn hóa xuống dòng khớp bản nguồn ban đầu.
- Đối chiếu nguyên văn của đủ 31 mục Điều 12 với các đoạn văn/tiêu đề có hiệu lực của HTML, bao phủ 181 đoạn văn. Kiểm tra số khoản, anchor URL, phiên bản và bản diễn giải theo từng loại lỗi, người thực hiện, trạng thái bóng, vị trí, hình thức bắt đầu lại, mức kỷ luật và ngoại lệ. Giữ rõ các quy định tùy chọn theo giải đấu.
- Trước khi duyệt, sửa cách diễn giải ở tám mục. `law12-002` làm rõ việc trọng tài đánh giá mức độ. `law12-003` tách danh sách và ngoại lệ thủ môn. `law12-004` sửa quan hệ điều kiện về tư thế tay thành vừa không phải hệ quả chuyển động vừa không thể biện minh bởi chuyển động ấy. `law12-016` làm rõ hai hành vi đáng nhận hai thẻ vàng. `law12-017` tách các ngoại lệ phạt đền. `law12-019` tách DOGSO và các tùy chọn theo giải đấu. `law12-023` tách danh sách nhắc nhở. `law12-027` làm rõ thuật ngữ physical offence.
- Chuyển 29 mục draft còn lại sang approved. Tổng dữ liệu có 35 mục approved, gồm 4 mục Điều 11 và 31 mục Điều 12. Đối chiếu trước/sau xác nhận sáu mục đã duyệt trước đó khớp hoàn toàn, nguyên văn và metadata của các mục vừa duyệt giữ đúng dữ liệu nguồn.
- Chạy CLI `validate_data.py` bằng Conda `ml_env`, 35 mục hợp lệ, mã thoát 0. ID duy nhất và phiên bản thống nhất. Bộ lọc trả đủ 35 mục, ma trận TF-IDF `(35, 543)`. Câu trắng và câu ngoài từ vựng trả danh sách rỗng. Bản sao trong bộ nhớ có toàn trạng thái draft được lọc thành danh sách rỗng.
- Năm câu thử cho khoản 12.1–12.5 đều trả đúng nhóm đứng đầu. Đã đối chiếu thứ tự điểm giảm dần, giới hạn ba kết quả, nội dung, số khoản, URL và phiên bản với JSON. Bảng câu hỏi/kết quả cụ thể lưu tại `docs/LAW12_REVIEW.md`.
- Chạy trực tiếp `app.py` với hai câu hợp lệ liên tiếp về thủ môn giữ bóng và ăn mừng cởi áo, câu trắng, câu ngoài từ vựng, `0` về menu và `0` thoát. Luồng đạt, mã thoát 0, số khoản và URL khớp. Cập nhật thông báo trạng thái ứng dụng cho phần tra cứu đã hoạt động.
- Đánh giá lại bộ 15 câu Điều 11 bằng các hàm đánh giá hiện có trên tập 35 mục. Hit@3 vẫn đạt 15/15. Khoản kỳ vọng đứng đầu ở 10/15 câu (66.67%), so với 14/15 khi chỉ có bốn mục Điều 11. Các câu Q02, Q04, Q08, Q09 và Q14 có khoản kỳ vọng ở vị trí sau trong top 3. Ghi nhận ảnh hưởng của dữ liệu mới lên thứ hạng để học tiếp ở buổi sau.
- Cập nhật README, hồ sơ nguồn, bảng duyệt và nhật ký. Buổi 3.1 hoàn thành phần dữ liệu Điều 12. Bước tiếp theo là xây dựng bộ câu hỏi đánh giá Điều 12 đa dạng hơn và cải thiện xếp hạng trên tập Điều 11–12 dựa trên kết quả thực tế.

## 19/11/2026 — Đối chiếu và duyệt riêng `law12-011` theo yêu cầu người dùng

- Người dùng yêu cầu trợ lý kiểm tra mục đang được hướng dẫn là `law12-011`, sau đó chuyển riêng mục này sang `approved`. Thực hiện đối chiếu và duyệt trong phạm vi yêu cầu này.
- Đọc mục dữ liệu, hướng dẫn duyệt, hồ sơ nguồn và bản HTML IFAB 2026/27. Mã băm của HTML sau chuẩn hóa xuống dòng khớp bản nguồn đã xác minh. Mở lại nguồn chính thức khoản 12.3 và đối chiếu nội dung.
- Nguyên văn của mục khớp tám đoạn nguồn, gồm Introduction/P001 và `corner-kick`/P001–P007. Đối chiếu bản diễn giải giữ đúng điều kiện bóng trong cuộc, thủ môn trong khu phạt đền của mình, kiểm soát bằng bàn tay/cánh tay hơn tám giây trước khi thả bóng và hình thức phạt góc cho đối phương.
- Đã kiểm tra ba dạng kiểm soát bóng, thẩm quyền xác định thời điểm bắt đầu của trọng tài, giơ tay đếm năm giây cuối và việc đối phương không được tranh chấp khi thủ môn đang kiểm soát bóng bằng tay. Bản diễn giải hiện có khớp các ý của nguồn.
- Trong dữ liệu JSON, chỉ đổi `review_status` của `law12-011` từ `draft` thành `approved`. Đối chiếu toàn bộ dữ liệu trước/sau xác nhận đây là thay đổi duy nhất. Tổng số mục vẫn là 35, gồm 6 mục `approved` và 29 mục `draft`.
- Chạy `validate_data.py` bằng Python của Conda `ml_env`, 35 mục hợp lệ, mã thoát 0. Luồng lọc và TF-IDF nhận đúng sáu mã đã duyệt, ma trận `(6, 295)`, loại đủ 29 mã nháp.
- Câu thử “Thủ môn giữ bóng quá tám giây thì bị xử phạt thế nào?” trả `law12-011` / 12.3 đứng đầu, điểm 0.385464. Nội dung, số khoản và URL khớp JSON. Chạy trực tiếp luồng `app.py` với câu hỏi này, quay về menu rồi thoát, mã thoát 0, hiển thị đúng khoản và nguồn.
- Cập nhật số lượng và trạng thái trong README, bảng duyệt Điều 12. Bước tiếp theo là đối chiếu từng mục còn lại rồi duyệt theo yêu cầu hoặc xác nhận cụ thể cho từng mục, sau đó đánh giá thêm câu hỏi Điều 12.

## 19/11/2026 — Bổ sung các nhóm Điều 12 còn lại theo yêu cầu người dùng

- Đọc lại hướng dẫn, README, tiến độ, dữ liệu hiện có, hồ sơ nguồn Điều 12 và các hàm kiểm tra/đọc/lọc/chuẩn bị/tìm kiếm. Mở lại trang IFAB chính thức và dùng bản HTML phiên bản `2026/27` đã thu thập ngày 18/11/2026 làm mốc trích dữ liệu.
- Bản HTML hiện dùng CRLF, kích thước 653458 byte, SHA-256 `f83f0ee45bdd05e6ee7744283c2e3a431f0b9e4afffbef42bd9c2bb21fc79681`. Chuẩn hóa xuống dòng về LF cho mã băm khớp bản thu thập ban đầu. Ghi cả hai mốc vào hồ sơ nguồn để truy lại bản lưu.
- Thêm 30 mục `law12-002` đến `law12-031` vào `data/processed/rules.json`, đều là `draft`, cùng phiên bản `2026/27`. Tổng dữ liệu có 35 mục, gồm 4 mục Điều 11 và 31 mục Điều 12. Năm mục đã duyệt trước đó được đối chiếu và giữ đúng dữ liệu.
- Số nhóm Điều 12 theo khoản gồm 4 nhóm 12.1, 6 nhóm 12.2 (gồm `law12-001` đã duyệt), 1 nhóm 12.3, 15 nhóm 12.4 và 5 nhóm 12.5. Chia theo nhóm ý và giữ điều kiện/ngoại lệ cùng nhau, đặc biệt lỗi dùng tay của thủ môn, DOGSO, lợi thế, các tùy chọn theo giải đấu và vị trí bắt đầu lại trận đấu.
- `original_text` trích câu chữ từ HTML, giải mã ký tự và chuẩn hóa khoảng trắng, giữ các đoạn còn hiệu lực và nội dung bổ sung, loại chữ trong `deletedexplanation`. Đối chiếu đủ nguyên văn của 30 mục mới và kiểm tra độ bao phủ 181 đoạn văn có hiệu lực trong sáu khối nguồn. Ảnh minh họa ranh giới cánh tay được xem ở bản HTML.
- Viết diễn giải tiếng Việt cho từng nhóm, tạo `docs/LAW12_REVIEW.md` với bảng mã/khoản/vị trí đoạn nguồn/điều kiện cần giữ và cách duyệt. Cập nhật README về số mục, trạng thái và bước tiếp theo.
- Chạy CLI `validate_data.py` trên `rules.json` bằng Python trong Conda `ml_env`, 35 mục hợp lệ, mã thoát 0. Các mã duy nhất, chín trường đầy đủ và phiên bản thống nhất. Bộ lọc trả đúng 5 mục đã duyệt và loại đủ 30 mục nháp. Chỉ mục TF-IDF vẫn có kích thước `(5, 278)`.
- Chạy tìm kiếm với câu hợp lệ, câu trắng và câu ngoài từ vựng. Câu “Cản trở đối phương không có tiếp xúc” trả `law12-001` đứng đầu với điểm 0.500075, số khoản và nguồn khớp JSON. Câu trắng và câu ngoài từ vựng trả danh sách rỗng. Bản danh sách chỉ gồm draft được lọc thành danh sách rỗng.
- Chạy trực tiếp luồng `app.py` chọn Tra cứu luật, nhập câu hợp lệ, `0` về menu và `0` thoát. Ứng dụng hiện khoản 12.2 và đúng nguồn, mã thoát 0. Các mục nháp được loại trước khi tạo chỉ mục và liệt kê dữ liệu trên màn hình.
- Bản diễn giải của 30 mục mới đang chờ người dùng tự đối chiếu và xác nhận duyệt từng mục. Sau khi duyệt thêm, chạy lại công cụ kiểm tra, khởi động lại ứng dụng và xây dựng bộ câu hỏi Điều 12 để đánh giá chất lượng tìm kiếm cùng ảnh hưởng lên Điều 11.

## 18/11/2026 — Người dùng xác nhận duyệt mục Điều 12 đầu tiên

- Người dùng gửi “xác nhận” sau khi được yêu cầu đối chiếu và xác nhận mục `law12-001`. Đã đưa riêng mục này vào `data/processed/rules.json` với trạng thái `approved`, thuộc khoản 12.2, phiên bản `2026/27`. Đối chiếu trước khi tích hợp xác nhận bản preview khớp dữ liệu chính thức cũ cộng mục đã xác nhận.
- Dữ liệu chính thức có 5 mục đã duyệt. Bốn mục Điều 11 khớp dữ liệu trước lần tích hợp. Bản preview lưu trạng thái ghép thử với mục Điều 12 là `draft`.
- Bổ sung xử lý chạy lại trong script bài tập để nhận ra mục có cùng nội dung đã được duyệt trong dữ liệu chính thức. Trường hợp này kiểm tra dữ liệu hiện có rồi báo đã tích hợp, mã thoát 0. Đây là điều chỉnh phục vụ việc chạy lại sau khi hoàn thành bài tập.
- Chạy công cụ `validate_data.py` trên dữ liệu chính thức bằng Python của Conda `ml_env`, 5 mục hợp lệ, mã thoát 0. Tất cả ID duy nhất và phiên bản thống nhất `2026/27`.
- Luồng đọc/lọc/chuẩn bị/TF-IDF nhận đủ 5 mục, ma trận `(5, 278)`. Câu thử “Cản trở đối phương không có tiếp xúc” trả `law12-001` / 12.2 đứng đầu, điểm 0.500075. Hai mục tiếp theo là `law11-002` (0.205512) và `law11-001` (0.200675). Đã đối chiếu nội dung, số khoản, URL và phiên bản của mục đứng đầu với JSON.
- Chạy trực tiếp `app.py` với đầu vào chọn Tra cứu luật, câu hỏi trên, `0` về menu và `0` thoát. Ứng dụng hiển thị khoản 12.2 và đúng URL IFAB, mã thoát 0. Phép thử trên bản sao trong bộ nhớ xác nhận bộ lọc vẫn loại mục khi trạng thái là `draft`.
- Cập nhật README về 5 mục đã duyệt, cách chạy và bước tiếp theo. Buổi 3.1 hoàn thành với một nhóm Điều 12. Chất lượng tìm kiếm Điều 12 mới được thử trên một câu; kết quả Hit@3 cũ thuộc bộ dữ liệu Điều 11 trước lần bổ sung.
- Khi học tiếp phần còn lại của Điều 12, chọn từng nhóm có ngữ cảnh đầy đủ từ nguồn đã lưu, giữ điều kiện/ngoại lệ trong cùng mục khi cần, cấp ID mới, ánh xạ đủ 9 trường và đặt `draft`. Ghép thử, chạy bộ kiểm tra, đối chiếu với nguồn và xác nhận riêng từng mục trước khi chuyển sang `approved`.

## 18/11/2026 — Kiểm tra phần triển khai buổi 3.1

- Người dùng đã hoàn thành `to_rule_record()` trong `law12_draft_exercise.py`. Đối chiếu đủ 9 trường với đầu vào, nguyên văn và diễn giải được giữ đúng, URL/phiên bản lấy từ `reference`, trạng thái mục mới là `draft`.
- Chạy `python law12_draft_exercise.py` bằng Python của Conda `ml_env`, mã thoát 0. Bản ghép thử có 5 mục gồm 4 mục Điều 11 và `law12-001` thuộc khoản 12.2. Tệp preview khớp dữ liệu ghép từ đầu vào hiện tại.
- Chạy `python src/validate_data.py data/drafts/rules_law12_preview.json`, 5 mục đạt kiểm tra cấu trúc, mã thoát 0. Tất cả ID duy nhất và dùng phiên bản `2026/27`. Hai phép thử biến đổi dữ liệu trong bộ nhớ xác nhận bộ kiểm tra phát hiện ID trùng và phiên bản khác.
- Dùng luồng `filter_approved_rules()` → `prepare_rules()` → `build_search_index()` trên bản ghép thử. Chỉ mục chứa đúng 4 mã Điều 11, ma trận có kích thước `(4, 270)`. Mục `law12-001` ở trạng thái `draft` được loại trước khi tạo chỉ mục.
- Chạy tìm kiếm với câu “Cản trở đối phương không có tiếp xúc” và “Nhận bóng trực tiếp từ ném biên có bị việt vị không?”. Cả hai chỉ trả các mã Điều 11, số khoản và URL khớp mục trong chỉ mục. Kết quả này kiểm tra bộ lọc trạng thái, chưa đánh giá chất lượng tìm kiếm Điều 12.
- Hoàn thành phần ánh xạ và kiểm tra kỹ thuật cho nhóm Điều 12 đầu tiên của buổi 3.1. Nội dung mới đang chờ người dùng tự đối chiếu với nguồn và xác nhận duyệt. Dữ liệu chính thức hiện có 4 mục Điều 11 đã duyệt, mục Điều 12 nằm trong bản ghép thử.
- Bước tiếp theo là người dùng đối chiếu nhóm 12.2 theo bảng điều kiện trong `docs/LAW12_DRAFT_EXERCISE.md`. Sau khi xác nhận, chuyển riêng mục đã duyệt sang `approved` và tích hợp vào dữ liệu chính thức. Khi mở rộng Điều 12, xử lý từng nhóm, cấp ID riêng, giữ nguyên điều kiện/ngoại lệ và kiểm tra lại sau mỗi lần ghép.

## 18/11/2026 — Buổi 3.1: nguồn Điều 12 và khung ánh xạ dữ liệu

### Đã đọc và xác minh

- Đọc AGENTS, README, tiến độ, PROJECT_BRIEF, hồ sơ Điều 11, cấu trúc `rules.json`, `validate_data`, hàm lọc `approved` và phần chuẩn bị văn bản. Dữ liệu hiện có gồm 4 mục Điều 11 đã duyệt, đều dùng phiên bản `2026/27`.
- Mở nguồn IFAB `https://www.theifab.com/laws/latest/fouls-and-misconduct/` bằng công cụ web. Lượt tải shell trong sandbox bị chặn proxy; lượt tải với quyền được cấp thành công, HTTP 200.
- Lưu bản HTML tại `data/raw/ifab_law12_source_2026-11-18.html`, phản hồi HTTP và hồ sơ `data/raw/IFAB_LAW12_SOURCE.md`. HTML có nút phiên bản đang chọn `2026/27`, khớp Điều 11; kích thước 652632 byte, SHA-256 `bd581ecbc1945566fab73b8fe45d20f443cc115f9c8280c2ea380750e78d06ad`.

### Phần chuẩn bị cho người dùng tự làm

- Chọn một nhóm nhỏ thuộc khoản 12.2 về cản trở đối phương khi không có tiếp xúc, mã nội bộ đề xuất `law12-001`. Nhóm giữ định nghĩa, điều kiện bóng ngoài tầm có thể chơi, quyền đối với vị trí, điều kiện che bóng và tì người hợp lệ cùng nhau.
- Tạo `data/drafts/law12_starter_input.json`, gồm nguyên văn từ sáu đoạn nguồn và diễn giải tiếng Việt đang chờ đối chiếu. Ngữ cảnh lấy từ Introduction và phần thích hợp của khoản 12.2, vị trí các đoạn ghi rõ trong hồ sơ nguồn.
- Tạo `docs/LAW12_DRAFT_EXERCISE.md` hướng dẫn chia mục, các điều kiện cần giữ, bản diễn giải và cách tự đối chiếu. Mã đề xuất đã được kiểm tra với các ID hiện có và chưa trùng.
- Tạo `law12_draft_exercise.py` với một TODO trong `to_rule_record(source_item)`. Người dùng tự ánh xạ đủ 9 trường, lấy phiên bản/URL từ dict lồng và đặt trạng thái `draft`. Phần chạy dùng lại `validate_data()` và `filter_approved_rules()`, sau khi đạt sẽ ghi bản ghép thử tại `data/drafts/rules_law12_preview.json`.
- Cập nhật README với lệnh chạy bài tập và công cụ kiểm tra trên bản thử.

### Kiểm tra thực tế trong Conda `ml_env`

- Dùng Python trực tiếp tại `C:\Users\Lenovo\miniconda3\envs\ml_env\python.exe`. Kiểm tra cú pháp script mới đạt.
- Kiểm tra kích thước/mã băm nguồn, đối chiếu từng đoạn trong `english_text` với các đoạn văn lấy từ HTML, đủ 6 đoạn. Bản diễn giải trong tệp đầu vào khớp bản trình bày trong tài liệu bài tập.
- Kiểm tra số điều 12, khoản 12.2, phiên bản 2026/27, thuộc tính ID nguồn và các liên kết tệp cục bộ. Tất cả đạt.
- Gọi khung bài tập hiện tại dừng rõ ở `NotImplementedError`, main trả mã 2; trạng thái tệp preview giữ nguyên. Phần ánh xạ đang chờ người dùng tự viết.
- Chạy công cụ cũ trên `data/processed/rules.json`, 4 mục đạt kiểm tra cấu trúc, mã thoát 0.

### Bước tiếp theo

1. Người dùng đối chiếu diễn giải với nguồn và tự triển khai TODO rồi báo hoàn thành.
2. Đối chiếu từng trường được ánh xạ, chạy script tạo bản ghép thử và CLI `validate_data.py` trên bản đó. Kiểm tra mã trùng, phiên bản và việc mục draft được lọc trước khi chuẩn bị dữ liệu cho tìm kiếm.
3. Chỉ đổi trạng thái các mục đã được người dùng xác nhận sang `approved`. Sau đó mở rộng từng nhóm Điều 12 theo cùng quy trình, cấp ID mới và giữ điều kiện/ngoại lệ cùng ngữ cảnh cần thiết.

## 15/11/2026 — Hoàn thành đánh giá thực tế buổi 4, tuần 2

- Người dùng đã chạy `evaluate_retrieval.py` và cung cấp báo cáo `docs/results/law11_hit_at_3_20261115_175822_191323.md`, thời điểm 17:58:22 UTC+07:00, Hit@3 = 15/15 = 100%.
- Đọc báo cáo và mã đánh giá đã lưu, kiểm tra mã băm của bảng câu hỏi và `rules.json` đều khớp thông tin trong báo cáo. Chạy lại các hàm đánh giá trong Conda `ml_env` để đối chiếu từng dòng, giữ bảng của lần chạy người dùng làm mốc.
- Cả 15 câu khớp câu hỏi/nhãn, khoản đứng đầu, thứ tự top 3, điểm làm tròn sáu chữ số và URL nguồn. Hàm đánh giá cũng kiểm tra nội dung/phiên bản với cùng mục nguồn. Tổng hợp đạt 15/15, mã thoát 0.
- Đếm vị trí khoản kỳ vọng cho thấy 14 câu đứng đầu và 1 câu đứng thứ hai, tương ứng Hit@1 khoảng 93.33%. Q14 kỳ vọng khoản 11.2, thực tế xếp 11.4 (0.292418), 11.2 (0.243136), 11.3 (0.232266).
- Phân tích Q14 bằng tích thành phần các vector đã chuẩn hóa l2. Với token `tiếp`, đóng góp cho 11.4 khoảng 0.047754 và cho 11.2 khoảng 0.011569. Token `đội` lần lượt khoảng 0.030358 và 0.011767. Cấu hình unigram ghi nhận các token chung trong “tiếp theo”/“tiếp xúc” và các ngữ cảnh khác, góp phần làm thứ hạng 11.4 cao hơn.
- Bổ sung phần đối chiếu, chỉ số đứng đầu và phân tích Q14 vào cuối báo cáo thực tế, cập nhật README với kết quả. Phần bảng kết quả gốc và mã nguồn tìm kiếm vẫn là mốc của lần đo này.
- Buổi 4 đã có bộ câu hỏi gán nhãn, code đánh giá qua kiểm tra ba trường hợp, bảng kết quả chạy thật và một trường hợp thứ hạng chưa tốt để phân tích. Bước tiếp theo là dùng kết quả này làm mốc khi học và đo một cải tiến ở buổi sau.

## 15/11/2026 — Điền khoản kỳ vọng theo yêu cầu người dùng

- Đọc lại hướng dẫn, README, tiến độ, bảng câu hỏi và dữ liệu Điều 11 đã duyệt. Theo yêu cầu điền giúp, đã gán đủ 15 khoản kỳ vọng bằng cách đối chiếu nội dung `original_text` và `explanation_vi`.
- Q01, Q06, Q07 thuộc 11.1. Q02, Q03, Q08, Q09, Q14 thuộc 11.2. Q05, Q11, Q12, Q13 thuộc 11.3. Q04, Q10, Q15 thuộc 11.4.
- Bổ sung căn cứ đối chiếu cho từng nhóm nhãn vào `docs/RETRIEVAL_EVALUATION.md`, ghi rõ nhãn do trợ lý điền theo yêu cầu và đang chờ người dùng xem lại, xác nhận.
- Kiểm tra bằng `load_questions()` trong Conda `ml_env` cho đúng 15 mã duy nhất, đủ 15 ô nhãn và mọi khoản đều có trong dữ liệu đã duyệt. Kiểm tra đạt, mã thoát 0.
- Bước tiếp theo là người dùng xác nhận bộ nhãn, sau đó chạy đánh giá, lưu bảng kết quả thực tế và phân tích câu tìm chưa tốt theo kế hoạch buổi 4.

## 15/11/2026 — Kiểm tra hai TODO đánh giá người dùng đã viết

- Đọc lại hướng dẫn, README, tiến độ và bản `evaluate_retrieval.py` đã lưu. `has_expected_section()` và `summarize_hits()` đã có phần triển khai do người dùng viết.
- Chạy trực tiếp hai hàm bằng Python trong Conda `ml_env` trên ba đầu vào mô phỏng đã thống nhất. Khoản đúng đứng đầu trả `True`, đứng thứ hai trả `True`, danh sách kết quả rỗng trả `False`; kiểu trả về đều là bool.
- Đưa ba dòng đó vào `summarize_hits()`, kết quả `total = 3`, `hits = 2`, `hit_at_3 = 0.6666666666666666`. Đây là phép kiểm tra code với ba đầu vào mô phỏng.
- Kiểm tra `summarize_hits([])` cho `total = 0`, `hits = 0`, `hit_at_3 = 0.0`, xử lý được trường hợp danh sách rỗng. Tất cả kiểm tra đạt, mã thoát 0.
- Bản bảng câu hỏi trên đĩa hiện có 0/15 ô khoản kỳ vọng được điền. Bước tiếp theo là người dùng điền, đối chiếu và xác nhận các nhãn, sau đó chạy bộ câu hỏi để lưu kết quả thực tế và phân tích một câu tìm chưa tốt.

## 15/11/2026 — Tuần 2, buổi 4: bảng câu hỏi và khung đánh giá Hit@3

### Đã đọc và kiểm tra lại buổi 3

- Đọc AGENTS, README, tiến độ, PROJECT_BRIEF, các hàm đọc/lọc, chuẩn bị văn bản, TF-IDF và mã ứng dụng hiện có. Đọc toàn bộ diễn giải của 4 mục Điều 11 đã duyệt phiên bản 2026/27 để soạn câu hỏi.
- Code người dùng trong `lookup_law()` và `display_search_results()` đã có đủ xử lý đầu vào và hiển thị. Chạy kiểm tra luồng `app.main()` với chọn Tra cứu luật, hai câu hợp lệ liên tiếp, chỉ khoảng trắng, câu `zzzxqvplm qqqjkvbn`, `0` về menu và `0` thoát.
- Kết quả kiểm tra ứng dụng đạt, mã thoát 0. Hàm tìm kiếm chỉ nhận đúng hai câu hợp lệ và câu ngoài từ vựng; câu trắng yêu cầu nhập lại; câu ngoài từ vựng hiện thông báo hỏi lại. Các đoạn số khoản/nội dung/URL trên màn hình khớp các dict tìm kiếm, bộ tìm kiếm được khởi tạo một lần.
- Cập nhật README với cách dùng menu ứng dụng đã chạy thành công và bước tiếp theo của buổi 4.

### Khung đánh giá đã tạo

- `docs/RETRIEVAL_EVALUATION.md` chứa bảng 15 câu hỏi từ dữ liệu đã duyệt, gồm 5 câu trực tiếp, 5 câu diễn đạt lại và 5 câu về ngoại lệ/điều kiện đặc biệt. Cột khoản kỳ vọng để trống cho người dùng điền và xác nhận trước khi đo.
- Dùng chính bảng Markdown làm nguồn câu hỏi và nhãn để giữ một nơi cập nhật. Người dùng đối chiếu từng câu với `rules.json`, sửa câu mơ hồ nếu cần rồi lưu khoản kỳ vọng.
- Tạo `evaluate_retrieval.py`, dùng lại `build_search_index()` và `search_rules()`. Hai phần tự viết là `has_expected_section()` và `summarize_hits()`, mỗi TODO có đầu vào, đầu ra và gợi ý. Định nghĩa Hit@3 là số câu có khoản kỳ vọng trong tối đa ba kết quả đầu chia tổng số câu được đánh giá.
- Phần chạy và xuất báo cáo đã có khung dùng kết quả thật để lưu khoản kỳ vọng, khoản đứng đầu, top 3 kèm mã/điểm/URL và đạt hay chưa đạt. Báo cáo dự kiến lưu ở `docs/results/`, có thời gian UTC+07:00 và mã băm dữ liệu/câu hỏi.

### Kiểm tra khung hiện tại

- Phân tích cú pháp `evaluate_retrieval.py` thành công. Hàm đọc bảng lấy đúng 15 mã duy nhất, đủ 5 câu mỗi nhóm; cả 15 ô khoản kỳ vọng đang trống theo thiết kế bài tập.
- Gọi `main()` với bảng hiện tại trả mã thoát 2 và liệt kê các mã cần điền từ Q01 đến Q15. Theo dõi lời gọi xác nhận bước này dừng trước `build_search_index()` và `search_rules()`; danh sách tệp kết quả giữ nguyên.
- `evaluate_retrieval.py --help` hiển thị các tùy chọn đầu vào/đầu ra, mã thoát 0. Các liên kết tệp cục bộ trong README và tài liệu đánh giá đều tồn tại.
- Các kiểm tra dùng trực tiếp Python 3.11.16 trong Conda `ml_env` tại `C:\Users\Lenovo\miniconda3\envs\ml_env\python.exe`.

### Phần tiếp theo cần người dùng thực hiện

1. Điền và xác nhận khoản kỳ vọng cho bộ câu hỏi trước khi chạy, đồng thời tự triển khai hai TODO rồi gửi code.
2. Sau khi người dùng báo hoàn thành, đối chiếu code và thử khoản đúng đứng đầu, đúng đứng thứ hai, danh sách rỗng. Khi có lỗi sẽ chỉ vị trí/nguyên nhân để người dùng tự sửa.
3. Khi các trường hợp thử đạt và bộ câu hỏi đã được xác nhận, chạy đủ bộ, lưu bảng thực tế và Hit@3, cùng phân tích một câu tìm chưa tốt dựa trên từ ngữ trong câu hỏi và các đoạn luật.

## 15/11/2026 — Tuần 2, buổi 3: khung menu Tra cứu luật

### Đã đọc và đối chiếu

- Đọc AGENTS, README, tiến độ, `app.py`, hàm đọc/lọc, chuẩn bị văn bản, bộ tìm kiếm và demo. Các hàm TF-IDF buổi 2 hiện đã được người dùng triển khai.
- `search_rules(question, index)` nhận chuỗi câu hỏi và dict chứa `rules`, `vectorizer`, `matrix`; trả danh sách tối đa ba dict theo điểm giảm dần, gồm `id`, `section`, `content`, `source_url`, `edition`, `score`. Chuỗi rỗng hoặc toàn từ ngoài từ vựng cho danh sách rỗng.
- `app.py` ban đầu có vòng nhập lệnh và danh sách mục đã duyệt. Đã thêm lựa chọn menu `1. Tra cứu luật`, `0. Thoát`, đồng thời hỗ trợ các lệnh thoát cũ.

### Khung đã tạo

- Trong `main()`, đặt đọc/lọc/chuẩn bị dữ liệu và `build_search_index()` trước vòng lặp menu. Biến `index` được truyền cho nhánh tra cứu và dùng lại qua các lượt.
- TODO 1 nằm trong vòng lặp `lookup_law(index)`, ghi rõ đầu vào, yêu cầu nhập lại khi câu trống, dùng `0` quay về menu, gọi `search_rules()` và chuyển kết quả sang hàm hiển thị.
- TODO 2 nằm trong `display_search_results(results)`, ghi rõ cách xử lý danh sách rỗng và hiển thị tối đa ba mục theo thứ tự với số khoản, nội dung, URL của cùng mục.
- Hai TODO dùng `NotImplementedError` để người dùng tự điền. Menu hiện báo phần bài tập cần hoàn thành khi mở nhánh này.

### Kiểm tra thực tế

- Lệnh `conda activate ml_env` trong phiên shell công cụ báo mã lỗi 9020. Đã gọi trực tiếp `C:\Users\Lenovo\miniconda3\envs\ml_env\python.exe` (Python 3.11.16) để chạy kiểm tra bằng đúng môi trường Conda.
- Kiểm tra bộ tìm kiếm đã viết ở buổi 2 trên dữ liệu thật, ma trận `(4, 270)`. Câu hỏi về nhận bóng trực tiếp từ ném biên cho ba mục xếp theo thứ tự `law11-003`, `law11-004`, `law11-002`, điểm lần lượt khoảng 0.638044, 0.277055, 0.266656. Đã so ID, số khoản, nội dung, URL và phiên bản với cùng mục trong dữ liệu chuẩn bị; tất cả khớp, điểm dương và giảm dần.
- Kiểm tra trực tiếp hàm tìm kiếm với chuỗi rỗng và chỉ khoảng trắng, kết quả `[]`. Chuỗi `zzzxqvplm qqqjkvbn` được xác nhận vector có `nnz == 0`, kết quả tìm kiếm `[]`.
- Ví dụ A–D với điểm 0.18, 0, 0.72, 0.34 cho đúng thứ tự C, D, A và nguồn tương ứng. Các kiểm tra bộ tìm kiếm đạt, mã thoát 0.
- Kiểm tra khung `main()` bằng đầu vào menu `1`, `1`, `0` và theo dõi lời gọi hàm khởi tạo. `build_search_index()` được gọi đúng một lần; hai lần mở nhánh báo TODO 1 rồi trở lại menu; cuối cùng thoát thành công. Đây là kiểm tra điều hướng khung, chưa phải hai câu hỏi hợp lệ liên tiếp.
- Lệnh thoát `QUIT` vẫn hoạt động. TODO 2 còn báo `NotImplementedError` đúng trạng thái bài tập.
- Chạy trực tiếp `app.py` với đầu vào `0`, hiển thị menu và thoát, mã thoát 0.

### Bước tiếp theo và phần chờ kiểm tra

1. Người dùng tự viết TODO 1 và TODO 2 rồi báo hoàn thành.
2. Đọc code và kiểm tra luồng ứng dụng với hai câu hợp lệ liên tiếp, chỉ khoảng trắng, câu không có kết quả và `0` quay về menu. So thứ tự, số khoản và URL trên màn hình với các dict do hàm tìm kiếm trả về.
3. Nếu phát hiện lỗi, chỉ rõ vị trí và nguyên nhân để người dùng sửa trước. Sau khi kiểm tra ứng dụng thành công mới cập nhật hướng dẫn chạy trong README và bổ sung kết quả vào nhật ký.

## 15/11/2026 — Tuần 2, buổi 2: tạo khung TF-IDF để tự triển khai

### Đã làm

- Đọc AGENTS, README, tiến độ, bài chuẩn bị văn bản và mã hiện có. `abc.py` hiện đã có vòng lặp chuẩn bị toàn bộ mục đã duyệt, giữ `search_text` cùng `id`, `section`, `source_url`, `edition`.
- Tạo `src/text_preparation.py` để tái sử dụng đúng vòng lặp chuẩn bị văn bản đó trong một hàm; giữ nguyên `abc.py`, `app.py`, hàm đọc/lọc và dữ liệu luật.
- Tạo `src/tfidf_search.py` với `build_search_index`, `search_rules`, `rank_results`; các phần fit/transform/cosine/lọc/xếp hạng/gắn nguồn đều là TODO, có đầu vào, đầu ra và gợi ý. TODO chưa được giải hộ.
- Tạo `tfidf_demo.py`, `requirements.txt` và `docs/TFIDF_EXERCISE.md`; cập nhật README với cách chạy, lý do fit/transform khác nhau, ví dụ điểm A–D và tiêu chí kiểm tra sau khi người dùng báo hoàn thành.

### Kiểm tra thực tế trong Conda `ml_env`

- Python được dùng: `C:\Users\Lenovo\miniconda3\envs\ml_env\python.exe`.
- Lần đầu `import sklearn` báo `ModuleNotFoundError`. Đã cài bằng `python -m pip install -r requirements.txt` với quyền được cấp để ghi vào môi trường Conda ngoài workspace: thành công, scikit-learn **1.9.1**. Ghi cố định phiên bản này trong `requirements.txt`.
- Các phụ thuộc được cài cùng: scipy 1.17.1, joblib 1.6.0, threadpoolctl 3.8.0, narwhals 2.28.0, cloudpickle 3.1.2; numpy 2.4.6 đã có. `python -m pip check`: `No broken requirements found`.
- Import `TfidfVectorizer` và `cosine_similarity`: thành công. Kiểm tra cú pháp ba tệp Python mới bằng `ast.parse`: đạt.
- Chạy bài chuẩn bị văn bản hiện có trong `abc.py` và so với `prepare_rules()` mới: hai danh sách bằng nhau, **4 mục**, đúng thứ tự, văn bản và metadata; đầu vào rỗng cho `[]`.
- `python tfidf_demo.py --help`: hiển thị câu hỏi và tham số đường dẫn, mã thoát `0`.
- Chạy demo với chuỗi đánh dấu kiểm tra khung: dừng đúng ở TODO 1, thông báo chưa hoàn thành và mã thoát `2`. Gọi từng hàm khung xác nhận cả TODO 1, 2, 3 đều báo `NotImplementedError`. Đây chỉ là kiểm tra khung chưa triển khai, không phải kiểm tra chất lượng tìm kiếm.
- Kiểm tra liên kết tệp cục bộ trong README và bài tập: tất cả tồn tại.
- Đã đối chiếu API với tài liệu chính thức của scikit-learn cho `TfidfVectorizer` và `cosine_similarity`. Ví dụ điểm A–D là dữ liệu minh họa của đề bài, không phải điểm đo trên luật.

### Phần chưa triển khai/kiểm tra

- Chưa có thuật toán TF-IDF hoặc xếp hạng do người dùng viết. Chưa chạy kiểm thử tìm kiếm với câu hỏi việt vị, câu rỗng hoặc toàn từ ngoài từ vựng; không ghi các trường hợp này là đã đạt.
- Khi người dùng báo hoàn thành: đọc code, đối chiếu TODO và chạy các trường hợp nêu trong bài tập. Nếu lỗi, báo vị trí/nguyên nhân để người dùng tự sửa trước; không tự ghi đè lời giải.

## 13/11/2026 — Góp ý code ghép một mục và hướng dẫn vòng lặp

### Đã hoàn thành và kiểm tra

- Đọc lại hướng dẫn, README, tiến độ, bài học, `abc.py` và hàm đọc/lọc trước khi góp ý. Code người dùng gửi khớp bản đã lưu trong `abc.py`.
- Chạy bản `abc.py` bằng `runpy.run_path` trong Conda `ml_env`, thu đầu ra và đối chiếu với JSON: đúng mục `law11-003`, khoản 11.3, trạng thái `approved`; `title`, `explanation` và toàn bộ `search_text` khớp dữ liệu gốc. Dòng in đúng ID + ` | ` + chuỗi ghép; kiểm tra đạt, mã thoát `0`.
- Xác nhận bước tự ghép một mục thật đã hoàn thành. Cách dùng `title + ". " + explanation` đúng, giữ nguyên tiếng Việt, điều kiện và xuống dòng trong phần diễn giải.
- Bổ sung mẫu vòng lặp vào phần 3 của `docs/TEXT_PREPARATION_EXERCISE.md`: mỗi lượt tạo một dict giữ `id`, `section`, `source_url`, `edition`, `search_text`, rồi thêm vào `prepared_rules`. Cập nhật bước tiếp theo trong README.
- Chạy chính khối code mẫu vòng lặp trong tài liệu trên dữ liệu hiện có: tạo đủ **4 kết quả**, thứ tự và nội dung khớp các mục approved; metadata khớp cùng mục nguồn; mỗi kết quả là một dict riêng và đầu vào không bị sửa.
- Chạy khối mẫu với danh sách approved rỗng: trả danh sách kết quả `[]`, không lỗi. Các kiểm tra đạt, mã thoát `0`.

### Phạm vi và bước tiếp theo

- Giữ nguyên `abc.py`, các hàm đọc/lọc, `app.py` và JSON dữ liệu. Vòng lặp mới được cung cấp và kiểm tra trong tài liệu hướng dẫn, chưa thay vào bài thực hành của người dùng.
- Người dùng thay phần chọn một mục và in trong `abc.py` bằng vòng lặp đã được giải thích, chạy lại `python abc.py` rồi gửi code/kết quả để đối chiếu.
- Sau khi bài thực hành xử lý toàn bộ mục chạy đúng, mới ghi nhận hoàn tất phần chuẩn bị dữ liệu của buổi này. Chưa triển khai TF-IDF hoặc tìm kiếm.

## 13/11/2026 — Tuần 2, buổi 1: đọc/lọc dữ liệu và bài tập ghép một mục

### Đã làm và kiểm tra

- Đọc AGENTS, README, tiến độ và mã hiện có trong `src/data_loader.py`, `app.py`, `abc.py`. Mã hiện tại đã hoàn thành `filter_approved_rules` bằng vòng lặp và `return`; `app.py` đã có lời gọi đọc/lọc và liệt kê mục đã duyệt. Nhật ký TODO ngày 12/11 là trạng thái cũ, không còn phản ánh phần triển khai hiện tại.
- Chạy `python abc.py` trong Conda `ml_env`: in `demo-11.1 | Vị trí việt vị. Khoản này mô tả cách xác định vị trí việt vị.`, mã thoát `0`. Đoạn ghép mẫu minh họa `title + ". " + explanation` của người dùng hoạt động đúng.
- Gọi `load_rules('data/processed/rules.json')` và kiểm tra bằng `validate_data`: **4 mục**, không có lỗi cấu trúc. Gọi `filter_approved_rules`: **4 mục đã duyệt**, đủ ID `law11-001` đến `law11-004`. Đây là trạng thái bản lưu hiện tại, thay cho lần kiểm tra trước còn một mục draft.
- Chọn mẫu thật `law11-003`, khoản 11.3, phiên bản 2026/27; lấy `id`, `title`, `explanation_vi` và nguồn `https://www.theifab.com/laws/latest/offside/#no-offence`.
- Tạo kết quả tham chiếu cho một mục bằng tiêu đề + dấu phân cách `". "` + diễn giải. Kiểm tra phần đầu khớp tiêu đề và phần còn lại khớp nguyên chuỗi diễn giải, kể cả điều kiện và xuống dòng. Đây là kết quả mong đợi của bài tập, chưa phải code ghép mẫu thật do người dùng gửi lại.
- Tạo `docs/TEXT_PREPARATION_EXERCISE.md`: giải thích list/dict và luồng đọc/lọc, đầu vào/kết quả mong đợi, gợi ý ghép một mục, định hướng giữ metadata cho vòng lặp sau đó và cách đối chiếu với JSON. Cập nhật README theo mã hiện có và lệnh chạy bài thực hành.
- Kiểm tra lại tài liệu bằng Python: khối JSON đầu vào khớp đúng ba trường của `law11-003`; khối kết quả tham chiếu khớp chuỗi ghép từ dữ liệu thật; các liên kết tệp cục bộ trong README/bài học đều tồn tại. Tất cả đạt.

### Giới hạn và phần đang chờ người dùng

- Giữ nguyên `abc.py`, `src/data_loader.py`, `app.py` và `rules.json`; không ghi đè bài thực hành của người dùng.
- Chưa có code ghép mẫu thật được gửi lại trong buổi này, chưa triển khai/kiểm tra việc tạo danh sách `search_text` cho toàn bộ mục. Không đánh dấu toàn bộ buổi 1 đã hoàn thành.
- Chưa triển khai TF-IDF, tìm kiếm hoặc tích hợp AI. Việc chuẩn bị chuỗi không thay đổi nội dung luật đã duyệt.

### Bước tiếp theo

1. Người dùng tự lấy mục thật và viết đoạn ghép `search_text` cho một mục, gửi code để được góp ý.
2. Khi phần một mục chạy đúng, dùng `for` xử lý `approved_rules`; mỗi kết quả là một dict giữ `search_text` cùng `id`, `section`, `source_url`, `edition` của chính mục đó.
3. Chạy trên dữ liệu thật, đối chiếu một kết quả và metadata với cùng mục trong JSON, cập nhật tiến độ theo kết quả thực tế. TF-IDF dành cho buổi sau.

## 12/11/2026 — Hoàn tất TODO 3 trong hàm lọc

- Phần kiểm tra `review_status == "approved"` và `results.append(record)` đã có trong mã; giữ nguyên và xóa chú thích TODO 3 đã hoàn thành.
- Kiểm tra trực tiếp trong Conda `ml_env`: xem danh sách `results` tại thời điểm hàm báo `NotImplementedError`; dữ liệu hỗn hợp giữ đúng các record approved, đúng thứ tự và cùng đối tượng ban đầu; toàn draft và đầu vào rỗng đều cho danh sách rỗng. Trường hợp thiếu trạng thái được bỏ qua. Kiểm tra đạt, mã thoát `0`.
- Giới hạn: TODO 4 vẫn chưa hoàn thành nên gọi hàm vẫn báo `NotImplementedError`; chưa kiểm tra tích hợp ứng dụng.
- Bước tiếp theo: hoàn thành phần trả về danh sách ở TODO 4 khi được yêu cầu.

## 11/11/2026 — Bài học đọc JSON và khung lọc mục đã duyệt

### Đã làm

- Đọc hướng dẫn, README, tiến độ và mã hiện có trước khi sửa. Giữ nguyên `app.py`, bộ kiểm tra dữ liệu và `data/processed/rules.json`.
- Tạo `src/data_loader.py` với `load_rules(path)`: đọc UTF-8 (chấp nhận BOM), chuyển JSON thành danh sách từ điển, kiểm tra dạng tổng thể và trả nguyên danh sách, chưa lọc trạng thái duyệt. Lệnh chạy riêng xử lý lỗi đọc tệp, JSON sai cú pháp và sai dạng dữ liệu.
- Tạo khung `filter_approved_rules(records)` với TODO để người dùng tự viết vòng lặp `for`. Dòng `NotImplementedError` thể hiện rõ hàm chưa hoàn thành; không tạo kết quả lọc giả. Lệnh đọc dữ liệu chưa gọi hàm này.
- Tạo `docs/DATA_LOADING_EXERCISE.md`: giải thích `list`/`dict`, ví dụ nhỏ, kết quả mong đợi và gợi ý từng bước; cập nhật lệnh chạy trong README.
- Thêm ba tệp mẫu kiểm tra tại `tests/fixtures/data_loader/` và `tests/test_data_loader.py`. Đây là dữ liệu minh họa rút gọn cho phần đọc, không phải luật thật hoặc dữ liệu đầy đủ schema.

### Kiểm tra đã thực hiện trong Conda `ml_env`

- `python src/data_loader.py data/processed/rules.json`: đọc đủ **4 mục**, mã thoát `0`.
- Mẫu `mixed_statuses.json` có mục đã duyệt và chờ duyệt: đọc đủ **3 mục**, giữ nguyên trạng thái, mã thoát `0`.
- Mẫu `all_draft.json`: đọc đủ **2 mục**, mã thoát `0`; phần đọc không tự bỏ các mục `draft`.
- Mẫu `broken.json`: báo lỗi cú pháp JSON ở dòng 2, cột 47, mã thoát `2`; không có traceback từ lệnh đọc.
- `python -m unittest discover -s tests -p test_data_loader.py -v`: **6 kiểm tra đạt**, bao phủ dữ liệu có tiếng Việt/trạng thái hỗn hợp, toàn bộ draft, JSON hỏng, sai dạng dữ liệu, danh sách rỗng và thông báo lỗi qua dòng lệnh.

### Phần đang chờ người dùng tự viết

- Chưa thực hiện hoặc kiểm tra kết quả của `filter_approved_rules`. Kết quả mong đợi sau khi hoàn thành: mẫu hỗn hợp giữ 2 mục approved, mẫu toàn draft trả `[]`, JSON hỏng dừng trước bước lọc.
- Chưa nối vào `app.py` để liệt kê mã, tiêu đề và nguồn, theo yêu cầu làm sau khi người dùng gửi code. Chưa kiểm tra luồng liệt kê trong ứng dụng.

### Bước tiếp theo

1. Người dùng hoàn thành các TODO của hàm lọc bằng `for` và gửi code để được góp ý.
2. Kiểm tra hàm lọc với dữ liệu hỗn hợp, toàn draft và danh sách rỗng; sau đó tích hợp việc liệt kê vào `app.py`.
3. Kiểm tra ứng dụng với mục đã duyệt, không có mục đã duyệt và JSON sai cú pháp; cập nhật lệnh chạy và tiến độ theo kết quả thực tế.

## 11/11/2026 — Kiểm tra trạng thái duyệt sau bước 4

- Người dùng thông báo đã chuyển cả 4 mục sang `approved`.
- Kiểm tra tệp `data/processed/rules.json` trên đĩa tại thời điểm này: `law11-001`, `law11-003`, `law11-004` là `approved`; riêng `law11-002` (khoản 11.2) vẫn là `draft`. Chưa ghi nhận cả 4 mục đã được duyệt trong bản lưu; có thể còn thay đổi chưa lưu trong trình soạn thảo.
- Chạy `python src/validate_data.py data/processed/rules.json` trong Conda `ml_env`: **4 mục hợp lệ về cấu trúc**, mã thoát `0`. Tệp được phép có cả `draft` và `approved`.
- Giữ nguyên nội dung và trạng thái trong JSON; không tự chuyển mục còn lại sang `approved`. Cập nhật cách mô tả trạng thái trong tài liệu để lấy JSON làm nơi ghi trạng thái hiện tại.
- Bước tiếp theo: người dùng kiểm tra trạng thái của `law11-002`, lưu tệp bằng Ctrl+S nếu đã sửa, rồi chạy lại bộ kiểm tra. Không suy ra rằng nội dung luật đúng chỉ từ kết quả kiểm tra cấu trúc.

## 11/11/2026 — Tuần 1, bước 4: dữ liệu Điều 11 và diễn giải tiếng Việt

### Đã làm

- Đọc hướng dẫn dự án, quy ước JSON, bộ kiểm tra hiện có, hồ sơ nguồn và toàn bộ nội dung bốn khoản trong HTML đã lưu. Giữ nguyên mã nguồn hiện có, bao gồm các chú thích người dùng đã bổ sung trong `src/validate_data.py`.
- Tạo `data/processed/rules.json` gồm 4 mục theo toàn bộ khoản 11.1–11.4, mã riêng `law11-001` đến `law11-004`; đầy đủ 9 trường đã thống nhất ở bước 2.
- Lấy `original_text` trực tiếp từ phần nội dung các khối `article` của bản nguồn IFAB đã lưu, giữ câu chữ, dấu câu và chú thích; chỉ bỏ thẻ HTML, giải mã ký tự và định dạng lại đoạn/danh sách. Không lấy FAQs hoặc thanh điều hướng.
- Viết `explanation_vi` cho từng khoản, giữ các điều kiện và ngoại lệ trong nguồn. Khoản 11.2 giữ chung các nhóm hành vi, định nghĩa, thời điểm và tình huống trình tự lỗi; khoản 11.4 giữ các mốc thời gian và điều kiện cảnh cáo. Đây là bản diễn giải nháp đang chờ người dùng kiểm tra nội dung.
- Mỗi mục ghi `section` chính thức, URL có fragment trỏ đến khoản và `edition` là `2026/27`. Tất cả mục mới có `review_status` là `draft`.
- Tạo `docs/LAW11_REVIEW.md` với bảng ánh xạ ID–khoản–vị trí nguồn, giải thích cách chia đoạn qua ví dụ 11.3 và hướng dẫn duyệt từng mục. Cập nhật README và PROJECT_BRIEF theo dữ liệu mới.

### Kiểm tra đã thực hiện trong Conda `ml_env`

- `python src/validate_data.py data/processed/rules.json`: **4 mục hợp lệ về cấu trúc**, mã thoát `0`.
- Đọc lại JSON đã lưu và đối chiếu tự động với toàn bộ văn bản của từng khối nguồn bằng một lượt phân tích HTML riêng: câu chữ và dấu câu của cả bốn `original_text` đều khớp, sau khi bỏ khác biệt khoảng trắng và dấu đầu dòng trình bày.
- Xác nhận đủ cả bốn khoản, ID không trùng, mỗi mục đúng 9 trường yêu cầu, số điều luật 11, phiên bản 2026/27, URL trỏ đến đúng khối nguồn và toàn bộ trạng thái còn là `draft`.
- SHA-256 của HTML vẫn là `2a378103e19124b3e4e88f3fd1f3151e2b4f0d70c597934c5dbaf7b541e3d3c1`; bản nguồn không bị sửa. Các liên kết tệp cục bộ trong README và tài liệu duyệt đều tồn tại.
- Rà bản diễn giải với nội dung nguồn trong quá trình biên soạn; chưa có xác nhận duyệt nội dung từ người dùng. Không chạy lại toàn bộ unittest vì không thay đổi chương trình kiểm tra; đã chạy trực tiếp công cụ trên dữ liệu mới.

### Giới hạn

- Kiểm tra cấu trúc và đối chiếu nguyên văn không tự xác nhận chất lượng bản diễn giải. Chưa có mục nào được người dùng duyệt thành `approved`.
- URL nguồn còn dùng `latest`; phiên bản và bản lưu cố định trong hồ sơ nguồn là mốc đối chiếu khi nội dung online thay đổi.
- Chưa bổ sung Điều 12–14, giao diện, tìm kiếm hoặc tích hợp AI; `app.py` vẫn chưa trả lời câu hỏi.

### Bước tiếp theo

1. Người dùng đối chiếu từng mục theo `docs/LAW11_REVIEW.md`, bắt đầu với `law11-003` (khoản 11.3).
2. Sửa các diễn giải cần điều chỉnh; chỉ chuyển đúng mục đã kiểm tra đầy đủ từ `draft` sang `approved` và ghi ID/ngày duyệt vào tiến độ.
3. Chạy lại `python src/validate_data.py data/processed/rules.json` sau khi sửa. Nếu thay đổi nội dung mục đã duyệt, đưa lại về `draft` để kiểm tra lại.

## 11/11/2026 — Tuần 1, bước 3: thu thập nguồn Điều 11

### Đã làm và đã xác minh

- Đọc `README.md`, `AGENTS.md`, `docs/PROJECT_BRIEF.md` và tiến độ trước khi làm. Tài liệu trước bước này chưa chọn phiên bản luật thật; các phiên bản trong `data/examples/` chỉ là minh họa.
- Mở nguồn chính thức `https://www.theifab.com/laws/latest/offside/` bằng công cụ web; tải trực tiếp bản HTML từ cùng URL với HTTP `200 OK`.
- Lưu nguyên byte tại `data/raw/ifab_law11_source_2026-11-11.html` và thông tin phản hồi tại `data/raw/ifab_law11_source_2026-11-11.http.txt`.
- Xác minh phiên bản đang được chọn trong HTML là **2026/27**; `2025/26` là lựa chọn khác. Ghi nhận 2026/27 làm phiên bản nguồn Điều 11 đầu tiên trong README và PROJECT_BRIEF.
- Tạo `data/raw/IFAB_LAW11_SOURCE.md`: tên tài liệu, tổ chức phát hành, ngôn ngữ, phiên bản, URL, ngày thu thập (11/11/2026, Asia/Bangkok), HTTP, kích thước, SHA-256, bảng truy xuất bốn khoản và hướng dẫn đối chiếu khoản 11.3.

### Kiểm tra đã thực hiện

- Phân tích HTML đã lưu bằng `html.parser` của thư viện chuẩn Python trong Conda `ml_env`: đủ bốn khối `article`, đúng thứ tự và tiêu đề khoản 11.1–11.4, có nội dung và thẻ đóng.
- Xác định các ID thực tế: `offside-position`, `offside-offence`, `no-offence`, `offences-and-sanctions`; ghi dòng đầu/cuối của từng khối vào hồ sơ nguồn. Khối 11.3 chứa 3 mục danh sách.
- Bản HTML có kích thước **317442 byte**; SHA-256: `2a378103e19124b3e4e88f3fd1f3151e2b4f0d70c597934c5dbaf7b541e3d3c1`.
- Kiểm tra cuối bằng Python: mã băm và HTTP khớp hồ sơ; bốn fragment và khoảng dòng khớp HTML; các liên kết tệp cục bộ trong README/hồ sơ tồn tại; README, PROJECT_BRIEF và PROGRESS cùng ghi 2026/27; chưa có JSON trong `data/processed/`. Tất cả đạt.
- Lần tải qua shell trong sandbox không kết nối được proxy; chạy lại với quyền được cấp đã tải thành công. Đã bỏ tệp header rỗng do lần tải thất bại tạo ra.
- Thử mở URL theo phiên bản `/laws/2026-27/offside/` bằng công cụ web không thành công; không dùng URL đó làm nguồn đã xác minh. Giữ URL gốc được yêu cầu và snapshot cục bộ để truy xuất.

### Giới hạn

- Đây là kiểm tra nguồn và cấu trúc trang; người dùng chưa tự đối chiếu từng khoản, chưa có nội dung nào được đánh dấu `approved`.
- Bản lưu là HTML của trang; không lưu đầy đủ tài nguyên phụ hoặc PDF. FAQs và điều hướng đi kèm trang không thuộc bốn khoản được lập bảng.
- URL `latest` có thể thay đổi; dòng trong bảng chỉ áp dụng cho bản HTML có mã băm đã ghi. Phiên bản hiển thị không xác nhận luật áp dụng cho mọi giải đấu.
- Chưa xác minh quyền tái phân phối/công bố toàn văn; cần làm rõ trước khi công bố dữ liệu.
- Không tạo diễn giải tiếng Việt hoặc JSON dữ liệu luật thật; giữ nguyên mã chương trình và dữ liệu minh họa.

### Bước tiếp theo — bước 4

1. Người dùng đối chiếu thủ công khoản 11.3 theo hướng dẫn trong hồ sơ nguồn, rồi kiểm tra các khoản còn lại.
2. Biên soạn diễn giải tiếng Việt và chuyển nội dung thành JSON ở trạng thái `draft`, dùng phiên bản `2026/27` và nguồn/vị trí của từng khoản.
3. Chạy bộ kiểm tra cấu trúc; chỉ đổi sang `approved` sau khi người dùng đã kiểm tra nội dung với nguồn.

## 11/11/2026 — Buổi 2: phạm vi và kiểm tra dữ liệu JSON

### Đã làm

- Đọc `README.md`, `AGENTS.md`, nhật ký tiến độ và mã hiện có trước khi triển khai.
- Tạo `docs/PROJECT_BRIEF.md`: mục tiêu giải thích bằng tiếng Việt, phạm vi Điều 11–14 của luật bóng đá 11 người; bộ dữ liệu đầu tiên chỉ gồm Điều 11 về việt vị.
- Tạo `data/examples/law11_illustration_valid.json` gồm 2 mục minh họa ở trạng thái `draft`, đủ 9 trường yêu cầu. Chưa có mục nào được người dùng duyệt; không đặt `approved` cho dữ liệu mẫu trên đĩa.
- Tạo `data/examples/law11_illustration_invalid.json` cố ý chứa lỗi để kiểm tra. Cả hai tệp dùng văn bản giữ chỗ, URL miền `.invalid` và phiên bản minh họa, tách riêng khỏi `data/raw/` và `data/processed/` dành cho luật thật.
- Viết `src/validate_data.py` nhận đường dẫn JSON, báo lỗi theo vị trí và `id`: thiếu trường, sai kiểu/chuỗi rỗng, trùng mã, sai trạng thái duyệt và khác phiên bản mốc. Có xử lý lỗi đọc tệp và sai cú pháp JSON.
- Bổ sung `tests/test_validate_data.py` bằng `unittest` của thư viện chuẩn; cập nhật README với lệnh chạy, kết quả dự kiến và cách phát hiện mã trùng. Không cài thêm thư viện hay thay đổi `app.py`.

### Kiểm tra đã thực hiện trong Conda `ml_env`

- `python src/validate_data.py data/examples/law11_illustration_valid.json`: 2 mục đạt kiểm tra cấu trúc, mã thoát `0`.
- `python src/validate_data.py data/examples/law11_illustration_invalid.json`: phát hiện đúng 5 lỗi, mã thoát `1`:
  - Mục 2 (`demo-law11-001`): thiếu `explanation_vi`, thiếu `source_url` và trùng mã với mục 1.
  - Mục 3 (`demo-law11-003`): `review_status` là `pending` và phiên bản `ILLUSTRATION-ONLY-v2` khác mốc `ILLUSTRATION-ONLY-v1` ở mục 1.
- `python -m unittest discover -s tests -v`: cả 8 kiểm tra đạt. Bao phủ hai trạng thái được phép, từng trường bắt buộc, mã lặp nhiều lần, trạng thái sai, cách chọn phiên bản mốc, dữ liệu sai kiểu, mẫu có lỗi và các lỗi đọc tệp qua dòng lệnh.
- Kiểm tra dòng lệnh bao gồm đường dẫn có khoảng trắng, UTF-8 có BOM, JSON hỏng và tệp không tồn tại. JSON hỏng và tệp không tồn tại trả mã thoát `2`, không có traceback.
- `python src/validate_data.py --help`: hiển thị hướng dẫn và tham số đường dẫn, mã thoát `0`.
- Lần chạy unittest đầu bị sandbox chặn thao tác với thư mục Temp của Windows. Đã chạy lại ngoài sandbox với quyền được cấp: tất cả đạt. Đặt `PYTHONIOENCODING=utf-8` trong phiên chạy để thu đầu ra tiếng Việt.

### Giới hạn

- Chưa thu thập hoặc xác minh nội dung luật thật; phiên bản luật chính thức vẫn chưa được chọn.
- Kiểm tra cấu trúc không xác nhận tính đúng đắn của luật, nguồn URL hoặc việc người dùng đã duyệt. Chương trình không tự chuyển `draft` thành `approved`.
- Phiên bản được đối chiếu với mục đầu tiên có `edition` là chuỗi không rỗng; mốc này không có nghĩa là phiên bản luật đúng.
- Không làm giao diện, tìm kiếm hoặc tích hợp AI trong buổi này.

### Bước tiếp theo

1. Chọn tài liệu chính thức cho Điều 11 và thống nhất một phiên bản cùng điều kiện sử dụng.
2. Thu thập văn bản gốc vào `data/raw/`; biên soạn dữ liệu thật vào `data/processed/` ở trạng thái `draft`, kèm nguồn để đối chiếu.
3. Chạy bộ kiểm tra cấu trúc; người dùng tự kiểm tra nội dung trước khi chuyển từng mục sang `approved`. Không dùng dữ liệu minh họa làm kiến thức luật.

## 11/11/2026 — Chuyển sang chạy bằng Conda

### Đã làm

- Theo lựa chọn của người dùng, từ nay chạy chương trình bằng môi trường Conda `ml_env`.
- Cập nhật `README.md` với lệnh kích hoạt Conda, chạy chương trình và chọn interpreter trong VS Code; bổ sung lựa chọn môi trường vào `AGENTS.md`.
- Giữ nguyên `app.py`, cấu hình VS Code và thư mục `.venv` đã có; không cài hoặc thay đổi gói trong Conda.

### Kiểm tra đã thực hiện

- `conda env list`: tìm thấy `ml_env` trên máy.
- `conda activate ml_env`: kích hoạt thành công trong phiên PowerShell kiểm tra.
- `python --version`: Python 3.11.16.
- `sys.executable`: `C:\Users\Lenovo\miniconda3\envs\ml_env\python.exe`.
- Chạy trực tiếp `'exit' | python app.py` trong `ml_env`: hiển thị đúng thông tin khởi động và thoát, mã thoát 0. Đặt `PYTHONIOENCODING=utf-8` trong phiên kiểm tra để thu đầu ra tiếng Việt qua pipe.

### Giới hạn và bước tiếp theo

- Chưa kiểm tra lựa chọn interpreter trong giao diện VS Code; người dùng có thể chọn **Python: Select Interpreter → ml_env**.
- Phiên terminal của người dùng cần tự kích hoạt `ml_env`; việc kích hoạt trong phiên kiểm tra không đổi môi trường của terminal khác.
- Tiếp tục chốt phạm vi, nguồn tài liệu luật và tiêu chí đánh giá. Chương trình vẫn chưa có tính năng trả lời câu hỏi.

## 11/11/2026 — Khởi tạo dự án

### Đã làm

- Kiểm tra thư mục: ban đầu chỉ có `.vscode/settings.json`; giữ nguyên nội dung cấu hình Conda.
- Tạo `AGENTS.md` quy định đọc tài liệu trước khi sửa, làm từng nhiệm vụ, kiểm tra, không bịa luật hoặc số liệu và cập nhật tiến độ.
- Tạo môi trường `.venv` bằng `py -3.12 -m venv .venv`, dùng Python 3.12.0 đã có trên máy; chưa cài thêm thư viện bên ngoài.
- Tạo `app.py`, `src/`, `data/raw/`, `data/processed/` và `docs/`; các thư mục trống có `.gitkeep` để được giữ trong Git.
- Tạo chương trình dòng lệnh hiển thị tên, phạm vi dự kiến, trạng thái chưa triển khai và hướng dẫn thoát; không giả lập câu trả lời về luật.
- Tạo `README.md` hướng dẫn cài đặt, chạy trên PowerShell và giải thích cấu trúc; tạo `.gitignore` bỏ qua môi trường và bộ nhớ đệm Python.

### Kiểm tra đã thực hiện

- `.\.venv\Scripts\python.exe --version`: Python 3.12.0.
- `.\.venv\Scripts\python.exe -m pip --version`: pip 23.2.1 trong `.venv`.
- Kiểm tra `sys.executable` trỏ đến `.venv\Scripts\python.exe` và `sys.prefix != sys.base_prefix`: đạt.
- Chạy trực tiếp `'exit' | .\.venv\Scripts\python.exe app.py`: hiển thị đúng tên, phạm vi, hướng dẫn và lời chào kết thúc; mã thoát 0.
- Chạy chương trình qua tiến trình con cho các trường hợp: nhập câu hỏi rồi thoát, dòng trống rồi `QUIT` có khoảng trắng, lệnh `thoát`, hết đầu vào (EOF): tất cả đạt, mã thoát 0, không có lỗi trên stderr.
- Nhập câu hỏi chỉ nhận thông báo tính năng chưa triển khai, không sinh nội dung luật.
- Kiểm tra nhánh xử lý `KeyboardInterrupt` bằng mô phỏng trong Python: đạt. Chưa kiểm tra thao tác nhấn Ctrl+C trong terminal tương tác.
- Xác nhận đủ các thư mục yêu cầu và cấu hình Conda hiện có được giữ nguyên.
- Lần kiểm tra tự động đầu bị lỗi do PowerShell truyền mã kiểm tra chứa tiếng Việt qua pipe với mã hóa mặc định. Đã đặt `$OutputEncoding` và `PYTHONIOENCODING` là UTF-8 cho phiên kiểm tra rồi chạy lại thành công; không phải lỗi trong chương trình.

### Giới hạn hiện tại

- Chưa có dữ liệu luật hoặc nội dung giải thích đã xác minh.
- Chưa làm giao diện đồ họa, tìm kiếm hoặc tích hợp AI.

### Bước tiếp theo

1. Chốt phạm vi luật bóng đá sân 11 người và tiêu chí đánh giá của Project 1 với giảng viên.
2. Chọn tài liệu luật chính thức; ghi rõ nguồn, phiên bản, ngôn ngữ và điều kiện sử dụng trong `data/raw/` trước khi thu thập.
3. Sau khi chốt nguồn và phạm vi, lập kế hoạch phần việc cho 8 tuần và chuẩn bị bộ câu hỏi đánh giá có đáp án đối chiếu với nguồn.
