# Buổi 3.3 — Soạn bản nháp bộ câu hỏi Điều 11–14

Ngày bắt đầu: 29/11/2026. **Hoàn thành ngày 30/11/2026.** Bộ câu hỏi có 80 approved, 0 draft, 77 group_id; ba hàm kiểm tra và đối chiếu nội dung đã xong, nguồn luật IFAB 2026/27. [Bản chốt buổi 3.3](SESSION_3_3_COMPLETION.md) ghi checklist, thống kê, lệnh chạy và bàn giao sang 3.4. Lịch sử dùng câu đã được rà soát với phần chưa biết ghi rõ; giữ used_for_tuning=null và 35 development_candidate để xem ở buổi 3.4, chưa chia tập hoặc chạy đánh giá chất lượng. Các hướng dẫn soạn ban đầu dưới đây giữ làm tài liệu học.

## 1. Cấu trúc một câu hỏi

Tệp `data/evaluation/questions_draft.json` là một danh sách các dict, mỗi dict có tám trường:

| Trường | Kiểu | Ý nghĩa |
|---|---|---|
| id | str | Mã duy nhất của câu, dùng EV001, EV002… để phân biệt Qxx cũ |
| question | str | Câu hỏi hoặc tình huống sẽ đưa vào hệ thống |
| category | str | knowledge, application, exception, insufficient_information hoặc out_of_scope |
| expected_behavior | str | answer: trả lời; clarify: hỏi thêm; out_of_scope: thông báo ngoài phạm vi |
| expected_ids | list[str] | Các ID luật được chấp nhận, lấy từ dữ liệu đã duyệt |
| expected_points | list[str] | Các ý phải có, dữ kiện cần hỏi thêm hoặc cách phản hồi ngoài phạm vi |
| group_id | str | Cùng tình huống và điều kiện thì cùng nhóm, kể cả khi diễn đạt khác |
| review_status | str | draft khi chờ đối chiếu; approved sau khi người dùng xác nhận hoặc giao trợ lý đối chiếu và duyệt đúng câu, căn cứ, ý đáp án |

Các câu knowledge/application/exception dùng hành vi answer. Câu insufficient_information dùng clarify. Câu out_of_scope dùng out_of_scope.

Với answer, từng expected_id được hiểu là một mục được chấp nhận làm căn cứ cho câu đó. Nếu cần kết hợp nhiều mục mới trả lời đủ, phải ghi rõ điểm nào cần căn cứ nào trong expected_points và đánh dấu để bàn thêm cách chấm ở buổi sau; không ngầm coi một ID bất kỳ là đã đủ đáp án. Bộ kiểm tra buổi này chỉ phát hiện lỗi cấu trúc/tham chiếu, không chứng minh đáp án đúng luật.

## 2. Ví dụ thật đã lưu: EV001

Ví dụ lấy nguyên câu Q11 tuần 2: nhận bóng **trực tiếp** từ ném biên khi đang ở vị trí việt vị. Căn cứ `law11-003`, khoản 11.3, đã approved, có dòng nguyên văn `There is no offside offence if a player receives the ball directly from:` và danh sách gồm `a throw-in`.

- category = exception vì đây là ngoại lệ nhận bóng trực tiếp.
- expected_behavior = answer vì câu đã có dữ kiện cần thiết cho vấn đề việt vị được hỏi.
- expected_ids = ["law11-003"]. Không lấy tất cả mục có số khoản 11 chỉ vì cùng điều luật.
- expected_points giữ kết luận không phạt việt vị **và** điều kiện nhận trực tiếp. Không khẳng định mọi hành vi khác trong tình huống đều hợp lệ.
- group_id = law11_direct_throw_in. Một câu chỉ đổi cách nói nhưng vẫn hỏi đúng tình huống này dùng cùng group_id. Câu về nhận trực tiếp từ phạt góc là tình huống khác, dùng nhóm khác dù cùng ID luật.
- Ví dụ EV001 ban đầu giữ draft dù câu cũ confirmed vì có ý đáp án mới. Ngày 30/11, EV001 đã được trợ lý đối chiếu và chuyển approved theo yêu cầu người dùng; không suy trạng thái này tự động từ nhãn cũ.

Bạn có thể đọc toàn bộ tám trường của ví dụ trong JSON. URL và phiên bản không lặp trong từng câu: expected_ids truy về các mục luật; [hồ sơ câu hỏi](../data/evaluation/question_review_manifest.json) ghi phiên bản, mã băm nguồn và lịch sử dùng lại để truy vết.

## 3. Ba câu đầu tiên — đã có bản nháp hỗ trợ theo yêu cầu

Giữ EV001 làm ví dụ. EV002–EV004 đã được trợ lý soạn theo yêu cầu giúp hoàn thành bước 1, dựa trên các đề bài dưới đây. Bạn đọc lại câu, căn cứ và expected_points trong questions_draft.json rồi xác nhận hoặc sửa; các hướng dẫn tự soạn vẫn được giữ để học. Đây là hướng dẫn giai đoạn ba câu đầu; hiện đã mở rộng và duyệt 80 câu theo các đợt sau đó.

| Câu bạn viết | Đề bài để tự soạn | Cách tìm căn cứ |
|---|---|---|
| EV002 | Một câu kiến thức: kết quả khi quả phạt gián tiếp đi thẳng vào cầu môn đối phương | Tìm mục có tiêu đề về bóng vào cầu môn trong Điều 13; đọc cả ba nhánh để chọn đúng nhánh |
| EV003 | Một tình huống áp dụng Điều 12: mô tả rõ bóng trong cuộc, lỗi với đối phương, mức độ và vị trí; hỏi hình thức bắt đầu lại và kỷ luật | Tìm mục phân biệt bất cẩn, liều lĩnh và dùng lực quá mức; chọn một mức, đừng tự suy thẻ từ việc cầu thủ bị ngã |
| EV004 | Một câu thiếu thông tin về hai chạm khi phạt đền | Tìm quy định vô tình/cố ý và bảng kết quả của Điều 14; chỉ rõ câu bạn viết thiếu dữ kiện nào, chưa kết luận ngay |

Với từng câu, làm lần lượt:

1. Đọc original_text và explanation_vi của các mục liên quan trong rules.json. Xác nhận edition là 2026/27 và trạng thái approved.
2. Viết câu hỏi bằng lời của bạn. Với tình huống, nêu các dữ kiện cần thiết; nếu cố ý để thiếu thì dùng clarify.
3. Chọn category và expected_behavior. Điền expected_ids sau khi đã tìm đúng nội dung, không chọn bằng kết quả TF-IDF.
4. Ghi expected_points thành từng ý ngắn: kết luận và điều kiện; hoặc dữ kiện cần hỏi thêm. Không dùng các ý mơ hồ như "trả lời đúng luật".
5. Đặt group_id theo tình huống cụ thể. Giữ review_status=draft để gửi thảo luận, chưa tự đánh dấu đã duyệt chỉ vì JSON chạy được.

Với EV004, tùy câu bạn viết, dữ kiện cần hỏi có thể gồm: hai chạm vô tình ngay lúc sút hay cố ý chạm lại; bóng có vào từ cú sút không; thủ môn có vi phạm không. Chỉ hỏi dữ kiện mà câu thực sự chưa cung cấp. Trong expected_points ghi rõ phải hỏi gì trước khi kết luận. expected_ids có thể giữ các mục liên quan để đối chiếu, nhưng không bắt buộc danh sách căn cứ phải có cho mọi câu clarify.

Nếu cần, dùng khung này trong tin nhắn rồi điền các phần trống; đây là hướng dẫn, không chép các chỗ trống thành dữ liệu hoàn chỉnh:

```json
{
  "id": "EV002",
  "question": "",
  "category": "knowledge",
  "expected_behavior": "answer",
  "expected_ids": [],
  "expected_points": [],
  "group_id": "",
  "review_status": "draft"
}
```

EV002 đã gắn law13-003, EV003 gắn law12-002, EV004 gắn law14-021 và hành vi clarify. Các câu đã được đối chiếu và duyệt nội dung theo yêu cầu ngày 30/11; xem chênh lệch EV002/EV004 trong báo cáo. Với EV003, đã nêu rõ mức liều lĩnh, bóng trong cuộc, tiếp xúc ở giữa sân, trọng tài dừng và không có dùng lực quá mức/DOGSO để tránh phải đoán thêm tình huống. Với EV004, chỉ hỏi dữ kiện còn thiếu theo nhánh; không mặc định mọi hai chạm đều đá lại.

## 4. Câu ngoài phạm vi và câu thiếu thông tin

Câu ngoài phạm vi có thể dùng expected_ids=[]. expected_points phải nêu cách phản hồi: nói rõ phạm vi hỗ trợ Điều 11–14, không đoán nội dung không có trong nguồn, gợi ý hỏi lại vấn đề thuộc phạm vi. Phân biệt luật liên quan nhưng dữ liệu chưa đủ với một câu không liên quan đến phạm vi; khi có nghi ngờ, đánh dấu chờ duyệt.

Các hành vi answer/clarify/out_of_scope là **mục tiêu đánh giá**, không có nghĩa app.py đã thực hiện được cả ba. Ứng dụng hiện chỉ tìm đoạn bằng TF-IDF; buổi này không thêm cơ chế hỏi lại, phân loại ngoài phạm vi hay sinh đáp án. Chưa dùng Hit@3 để chấm chất lượng các hành vi này.

## 5. Bộ 80 câu đã mở rộng

Đã lưu đủ 80 câu vào questions_draft.json, khớp bảng phân bổ dưới đây. Tổng gồm EV001–EV004 giữ nguyên, câu cũ dùng lại và câu mới; không thêm 80 câu ngoài bốn câu đầu. Tất cả đã được duyệt nội dung ngày 30/11 theo yêu cầu người dùng. Phân bổ có thể điều chỉnh về sau nếu mở rộng độ phủ.

| Nhóm | Điều 11 | Điều 12 | Điều 13 | Điều 14 | Ngoài phạm vi | Tổng đã lưu |
|---|---|---|---|---|---|---|
| knowledge | 5 | 6 | 5 | 4 | 0 | 20 |
| application | 5 | 7 | 7 | 6 | 0 | 25 |
| exception | 6 | 4 | 2 | 3 | 0 | 15 |
| insufficient_information | 2 | 3 | 3 | 4 | 0 | 12 |
| out_of_scope | 0 | 0 | 0 | 0 | 8 | 8 |
| Tổng | 18 | 20 | 17 | 17 | 8 | 80 |

Mỗi câu trong kế hoạch chỉ gán một phạm vi chính để lập ngân sách; câu thực tế có thể liên quan nhiều điều, khi thống kê từ expected_ids sẽ được tính cho từng điều liên quan. Không đánh đồng số câu với số nhóm tình huống độc lập.

Kiểm tra nội dung cần phủ sau khi mở rộng:

- Điều 11: vị trí và bộ phận cơ thể, thời điểm xét, can thiệp, chủ động chơi/cứu thua, nhận trực tiếp và xử phạt.
- Điều 12: mức độ lỗi, dùng tay/thủ môn, lỗi gián tiếp, kiểm soát bóng quá tám giây, kỷ luật, lợi thế và vị trí bắt đầu lại.
- Điều 13: loại quả phạt, tín hiệu/bàn thắng, vị trí, khoảng cách/hàng rào, đá nhanh, chạm lại và ngoại lệ.
- Điều 14: quy trình/vị trí, thêm thời gian, vào sớm và tác động, lỗi thủ môn, hai chạm, cùng vi phạm, tác nhân ngoài cuộc và các hàng bảng.

Chỉ ghép cùng group_id khi tình huống, dữ kiện quyết định và hành vi kỳ vọng tương đương; không gom mọi câu cùng điều luật vào một nhóm. Diễn đạt lại không làm tăng độ phủ kiến thức như một tình huống mới. Khi đổi điều kiện làm thay đổi kết quả, tạo nhóm khác hoặc ghi quan hệ đối chiếu rõ để bàn ở buổi 3.4.

## 6. Dùng lại câu tuần 2 và đánh dấu lịch sử

Đã đọc bảng 15 câu tuần 2 và JSON hiện có 30 câu (15 Điều 11, 15 Điều 12). Giữ nguyên hai nguồn và báo cáo lịch sử. Đã dùng lại cả 30 câu trong bản nháp sau khi bổ sung expected_behavior, expected_points và group_id; đã được trợ lý đối chiếu và duyệt theo yêu cầu người dùng; không tự lấy nhãn cũ thay cho đợt đối chiếu này. label_status=confirmed cũ không tự biến thành review_status=approved mới.

question_review_manifest.json liệt kê đủ 80 câu, ánh xạ cả 30 câu cũ sang ID mới, nguồn gốc và căn cứ bản 2026/27. EV001 dùng Q11; EV002 dùng S01 buổi 3.2; các câu EV058, EV061 dùng lại S04 và S03 buổi 3.2. Sau khi sửa rõ dữ kiện EV061, có 32 câu nguyên dạng hiện tại từng được đánh giá và một câu sửa từ nguồn đã đánh giá; vẫn giữ 35 development_candidate theo nguồn gốc và biến thể. EV061 không được ghi là câu nguyên dạng đã chạy sau khi sửa. Mỗi ứng viên có:

- previously_evaluated=true: đã xuất hiện trong đánh giá trước đây.
- used_for_tuning=null: chưa đủ bằng chứng để kết luận đã dùng điều chỉnh hệ thống. Nếu bạn xác nhận đã dùng, đổi thành true và ghi cụ thể đã chỉnh gì; không tự ghi false chỉ vì không thấy ghi chép.
- development_candidate=true: đánh dấu lịch sử đã xem kết quả để lưu ý khi chọn tập phát triển ở buổi 3.4; hiện **chưa chia tập**.

Các câu AI mới và biến thể của tình huống đã từng được dùng điều chỉnh cũng cần ghi nguồn gốc trong hồ sơ. EV002–EV004 đã có mục theo dõi tương ứng. EV002 dùng lại nguyên câu S01 đã chạy buổi 3.2, nên được đánh dấu previously_evaluated=true và development_candidate=true; lịch sử dùng điều chỉnh vẫn cần xác minh. EV003–EV004 là câu AI mới chưa được chạy đánh giá. Không chỉ đánh dấu câu gốc rồi để biến thể lọt khỏi nhóm tình huống.

## 7. Bài tập code: ba TODO

Mở `src/validate_questions.py`. Chương trình dùng lại load_rules để đọc UTF-8-sig và list[dict], validate_data để kiểm tra dữ liệu luật, filter_approved_rules để lấy căn cứ đã duyệt. Phần kiểm tra dạng trường, liệt kê giá trị hợp lệ và thống kê đã được chuẩn bị.

| Phần đã hoàn thiện | Hàm | Công việc |
|---|---|---|
| 1 | check_duplicate_ids(questions) | Dùng dict lưu ID và vị trí xuất hiện đầu; báo ID trùng cùng hai vị trí |
| 2 | check_expected_ids(questions, known_ids) | Duyệt từng câu, từng mã căn cứ; báo mã không có trong tập luật đã duyệt |
| 3 | check_answer_requirements(questions) | Với answer, báo riêng lỗi expected_ids rỗng và expected_points rỗng |

Mỗi hàm trả list[str] thông báo lỗi; không lỗi trả []. Ba phần đã được triển khai, vẫn giữ chú thích đầu vào/đầu ra/gợi ý để học. Dùng for đi qua từng dict câu hỏi, rồi question["expected_ids"] lấy danh sách mã của chính câu đó. check_duplicate_ids dùng dict seen_ids để giữ vị trí đầu; check_expected_ids dùng hai vòng for và not in; check_answer_requirements dùng hai if độc lập nên báo cả thiếu căn cứ lẫn thiếu ý đáp án.

Ngày 30/11 đã chạy 10 kiểm tra tự động: bộ câu hỏi thật hợp lệ và không bị sửa/duyệt, ID lặp nhiều lần giữ vị trí đầu, nhiều mã luật không tồn tại, answer thiếu từng danh sách hoặc cả hai, clarify/out_of_scope cho phép ID rỗng nhưng vẫn cần ý phản hồi, mục luật draft không được nhận làm căn cứ, nhiều lỗi cùng lúc, kiểu dữ liệu sai và bộ câu hỏi rỗng. Một bản sao có lỗi được kiểm tra trực tiếp và báo đủ bốn lỗi. [Kết quả thực tế](results/session_3_3_validator_20261130.json). Kiểm tra cấu trúc/tham chiếu không tự xác minh nội dung đáp án đúng luật.

## 8. Lệnh chạy và thống kê hiện tại

```powershell
cd D:\football-rules-chatbot
conda activate ml_env
python -m src.validate_questions data/evaluation/questions_draft.json --summary-only
python -m src.validate_questions data/evaluation/questions_draft.json
```

Lệnh --summary-only chỉ đếm sau khi kiểm tra dạng trường, không kiểm tra đầy đủ mã trùng/căn cứ/yêu cầu answer. Lệnh không có cờ này đã chạy thành công trên đủ 80 câu hiện có: mã 0 là hợp lệ về cấu trúc/tham chiếu, mã 1 là phát hiện lỗi hoặc không đọc được dữ liệu. Công cụ không tự đổi trạng thái duyệt. Khi bộ câu hỏi rỗng, công cụ có thể trả 0 vì không có mục sai; số câu 0 không có nghĩa đã hoàn thành bộ dự kiến 80 câu.

Hiện có **80 approved, 0 draft**: 20 knowledge, 25 application, 15 exception, 12 insufficient_information và 8 out_of_scope. Có 60 answer, 12 clarify, 8 out_of_scope; Điều 11 có 18 câu, Điều 12 có 20, Điều 13 có 17, Điều 14 có 17; 8 câu không gắn ID luật. Có 77 group_id, gồm ba cặp diễn đạt lại. Đợt duyệt do trợ lý thực hiện theo yêu cầu, không phải do validator tự duyệt. [Trạng thái từng câu và giới hạn độ phủ](QUESTION_SET_REVIEW.md), [báo cáo duyệt](results/session_3_3_content_review_20261130.md). Không khẳng định mỗi mục trong 71 mục luật đều có câu riêng.

Không truyền tệp cấu trúc mới vào evaluate_retrieval.py để chấm lúc này: chương trình cũ dùng label_status và yêu cầu khác. Buổi 3.4 trở đi mới bàn chia tập, chuyển định dạng cần thiết và đánh giá chất lượng. Đã hoàn thành soạn, mở rộng, kiểm tra và duyệt nội dung của 80 câu. Lịch sử used_for_tuning đã được rà soát và giữ phần chưa xác minh; việc xác nhận chi tiết bàn giao sang buổi 3.4, không suy null thành false. Bộ 80 câu chưa được dùng để chạy TF-IDF hoặc chấm chất lượng; từ buổi 3.4 mới bàn chia tập.

Chạy lại 10 kiểm tra liên quan bộ kiểm tra câu hỏi:

```powershell
python -m unittest discover -s tests -p test_validate_questions.py -v
```

## 9. Cách đọc kết quả duyệt bước 4

- Tên questions_draft.json được giữ để ổn định đường dẫn; trạng thái thật nằm trong từng review_status, hiện đều approved.
- expected_points là yêu cầu về ý nghĩa và các điều kiện không được làm mất, không phải đáp án cần chép nguyên từng chữ. Các nhánh chỉ được yêu cầu khi dữ kiện câu hỏi liên quan.
- EV002 thu gọn kết luận; EV004 thêm nhánh hỏi bộ phận chạm lại; EV024 bỏ yêu cầu nhắc luật cũ; EV039 thêm yếu tố chiến thuật/lợi thế và căn cứ; EV061 nêu rõ vô tình hai chân đồng thời; EV071 thêm mốc chân lúc đá; EV080 thu gọn phản hồi dự đoán ngoài phạm vi.
- used_for_tuning là lịch sử riêng, còn null. Cần xác nhận cụ thể câu/nhóm đã dùng, đã chỉnh gì trước khi chốt vai trò tập ở buổi sau. Phần này không được tự xác nhận chỉ bằng đọc nguồn IFAB.
- Chưa đánh giá chất lượng hoặc khẳng định ứng dụng đã biết hỏi lại/từ chối ngoài phạm vi. Nội dung luật và mã tìm kiếm giữ nguyên.

## 10. Trạng thái kết thúc buổi

Các đầu ra buổi 3.3 đã được chốt trong [SESSION_3_3_COMPLETION.md](SESSION_3_3_COMPLETION.md). Phần chưa xác minh về lịch sử sử dụng được ghi trong manifest cùng bằng chứng Git/báo cáo và là thông tin bàn giao sang buổi 3.4. Chưa gán tập hoặc đo chất lượng từ bộ 80 câu.
