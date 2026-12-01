# Buổi 3.4 — Người dùng duyệt nhãn và học cách chia theo nhóm

Ngày bắt đầu: 30/11/2026. Nguồn: 80 câu hiện có, dữ liệu luật IFAB 2026/27 gồm 71 mục đã duyệt.

**Bước 1 đã chốt theo yêu cầu giúp hoàn thành:** giữ bộ 80, mục tiêu 40/40, giữ nhóm và đưa 35 câu có lịch sử đã biết vào phát triển. [Quyết định, dự báo và giới hạn](SESSION_3_4_POLICY.md). Bước 2 đã chốt theo ủy quyền ở lượt tiếp theo; ba hàm chia đã hoàn thiện ở bước 3; bước 4 đã lưu và kiểm tra bộ tệp v1.

**Bước 2 đã hoàn thành:** theo yêu cầu tiếp theo giao trợ lý chốt, đã duyệt 80 nhãn/ý đáp án và 77 nhóm. [Kết luận và hồ sơ ủy quyền](SESSION_3_4_LABEL_REVIEW.md). Kế hoạch ghi rõ người duyệt là trợ lý; không ghi như người dùng đã tự đọc từng câu. Bước 3 đã được trợ lý hoàn thiện theo yêu cầu tiếp theo; 13 kiểm tra đạt. Bước 4 đã lưu và kiểm tra hai tập; bước 5 đã chạy riêng phát triển, Hit@3 answer 36/37 = 97,30%. [Bản chốt buổi 3.4](SESSION_3_4_COMPLETION.md).

**Bước 3 đã hoàn thành:** group_questions dùng dict để gom nguyên câu; assign_groups dùng extend để phân nguyên nhóm, sorted giữ thứ tự có thể lặp lại; check_disjoint dùng giao set để phát hiện trùng ID và nhóm. [Báo cáo thực tế](results/session_3_4_step3_20261130.json).

| Chia thử trong bộ nhớ | Phát triển | Kiểm tra cuối kỳ |
|---|---:|---:|
| Tổng câu | 40 | 40 |
| Nhóm tình huống | 38 | 39 |
| answer | 37 | 23 |
| clarify | 2 | 10 |
| ngoài phạm vi | 1 | 7 |

Không trùng ID hoặc group_id, đủ 80 câu đúng một lần, 33 nhóm/35 câu có lịch sử đã biết đều ở phát triển. Bảng này ban đầu là kết quả trong bộ nhớ của bước 3. Bước 4 đã lưu và đọc lại bộ tệp, khớp các con số trên; [kết quả và mã băm](SESSION_3_4_SAVED_SPLIT.md). Bước 5 sau đó đã chạy riêng tập phát triển: 37 answer được chấm, ba câu còn lại ghi chưa chấm hành vi; tập cuối kỳ chưa truy vấn. Giới hạn Điều 11 và lịch sử chưa xác minh vẫn giữ như bên dưới.

## 1. Kết quả rà soát hiện tại

- Chạy công cụ hiện có: 80 câu hợp lệ về cấu trúc/tham chiếu; 60 answer, 12 clarify, 8 out_of_scope. Mã luật tồn tại trong tập approved cùng phiên bản.
- Bộ câu hỏi và nguyên văn các mục được tham chiếu khớp mã băm của đợt đối chiếu nội dung buổi 3.3. Các ghi chú về điều kiện/ngoại lệ của đủ 80 câu đã được truy lại; chưa phát hiện thay đổi mới hoặc đề xuất đổi nhãn trong lượt chuẩn bị này.
- Bộ gốc đang có 80 approved từ đợt trước trợ lý đối chiếu theo yêu cầu. Giữ nguyên trạng thái và dữ liệu. Bước 2 đã có hồ sơ trợ lý đối chiếu và chốt theo ủy quyền tiếp theo; giữ đúng nguồn gốc phê duyệt, không coi trạng thái cũ là xác nhận cá nhân của bạn.
- [Bảng đọc và xác nhận 80 câu](SESSION_3_4_REVIEW.md) chứa câu hỏi, toàn bộ expected_points, ID/khoản/URL, nhóm và lịch sử. Đủ 80 câu đã được trợ lý đối chiếu và chốt theo ủy quyền; bạn vẫn có thể gửi đúng ID nếu phát hiện cần sửa về sau.
- Ba cặp diễn đạt lại hiện có: EV001/EV019, EV002/EV050, EV003/EV037. Không tách cặp giữa hai tập. Nếu nhận thấy thêm cặp cùng tình huống, cần sửa group_id và rà lại kế hoạch trước khi chia.

Với answer, từng ID trong expected_ids là căn cứ đủ cho câu đó; kiểm tra nội dung thay vì chỉ số khoản. Với clarify, cần đọc các dữ kiện hỏi thêm theo nhánh, không ép ra đáp án ngay. Với ngoài phạm vi, đối chiếu phạm vi dự án và cách phản hồi, không tạo căn cứ luật giả.

## 2. Vì sao chưa chốt 30/50

Đã biết có **35 câu trong 33 nhóm** thuộc câu từng chạy/xem kết quả, câu sửa từ nguồn đã chạy hoặc biến thể liên quan. Toàn bộ nhóm này được đề xuất vào phát triển. Những câu khác bạn xác nhận từng dùng để sửa hệ thống cũng phải đưa cả nhóm vào phát triển.

Mục tiêu 30 phát triển/50 kiểm tra không chứa đủ 35 câu bắt buộc. Phương án đã được trợ lý chọn theo yêu cầu hoàn thành bước 1 là **40/40**:

| Thành phần đề xuất phát triển | Số câu |
|---|---:|
| Nhóm có lịch sử đã biết | 35 |
| Năm nhóm bổ sung, mỗi nhóm hiện một câu | 5 |
| Tổng dự kiến | 40 |

Năm nhóm bổ sung đang đề xuất tương ứng EV020, EV038, EV041, EV057, EV073, để thêm câu hỏi thiếu thông tin/ngoài phạm vi và kiến thức Điều 13–14 vào phát triển. Danh sách nhóm, lý do và mục tiêu ghi trong [split_plan.json](../data/evaluation/split_plan.json). Phương án đã chọn, **chưa phải hai tập đã tạo**. Nếu bổ sung dữ liệu hoặc lịch sử mới, cần tính lại kế hoạch trước khi ghi hai tập.

Giới hạn cần chốt trước:

- Câu trả lời được về Điều 11 hiện đều nằm trong phần đã dùng; câu Điều 11 còn lại ngoài phần đó chỉ là clarify. Nếu giữ 80 và đưa hết nhóm đã xem vào phát triển, tập kiểm tra không có answer mới về Điều 11. Có thể bổ sung tình huống answer Điều 11 mới rồi duyệt và tính lại phương án nếu muốn đo phần này.
- Phân bố mỗi điều ở hai tập chưa có nghĩa mỗi loại câu trong từng điều đều có ở cả hai. Bảng thống kê sau chia phải phản ánh đúng điều đó.
- used_for_tuning còn null ở hồ sơ: chưa đủ căn cứ cho từng câu có được dùng điều chỉnh hay không. Chưa tự ghi false. Câu đã từng chạy vẫn được đưa phát triển theo phương án thận trọng, dù bạn chỉ dùng để xem kết quả.

Đã chọn giữ 80 theo phương án 40/40 trong bước 1. Trợ lý không ghi thay lịch sử chưa biết của người dùng: used_for_tuning vẫn null, dùng chính sách nhóm đã xem vào phát triển. Nếu bạn cung cấp thêm nhóm từng dùng điều chỉnh, cần bổ sung và tính lại trước khi lưu.

## 3. Các tệp của bài học

| Tệp | Vai trò |
|---|---|
| data/evaluation/questions_draft.json | Bộ gốc, giữ để truy vết |
| data/evaluation/question_review_manifest.json | Lịch sử dùng lại, căn cứ và nhóm đã được ghi từ buổi trước |
| data/evaluation/split_plan.json | Kế hoạch đề xuất, mã băm nguồn, nhóm bắt buộc/bổ sung, danh sách bạn xác nhận |
| docs/SESSION_3_4_REVIEW.md | Bảng đọc trước khi xác nhận nhãn và nhóm |
| split_questions_exercise.py | Bài tập ba TODO; có kiểm tra và phần lưu sau khi code/xác nhận xong |
| dev_retrieval_demo.py | Chỉ chạy development.json của bản chia hợp lệ; không có lựa chọn chạy tập cuối kỳ |

Kế hoạch giữ tên trường `user_confirmation.question_ids`, `group_ids`, `split_policy` để tương thích công cụ. Sau bước 2, đã ghi đủ 80 ID và 77 nhóm theo ủy quyền chốt của người dùng; approval_mode=delegated_assistant_review và hồ sơ nguồn phân biệt việc trợ lý duyệt với việc người dùng tự đọc từng câu. Cờ phương án true đã có nguồn gốc trong policy_selection. Chỉ ghi phê duyệt khi có đối chiếu và quyền thực hiện, không điền chỉ để vượt kiểm tra. Nếu sửa nội dung một câu, đưa riêng câu đó về draft, đối chiếu lại trước khi approved; giữ ghi chú sửa đổi. Nếu nguồn hoặc lịch sử đổi, cần rà soát và cập nhật mã băm/kế hoạch.

## 4. Hàm 1 — Gom câu hỏi bằng dict

Mở `split_questions_exercise.py`, hàm `group_questions(questions)`.

- Đầu vào: list các dict câu hỏi.
- Đầu ra: dict có khóa là group_id, giá trị là list các câu trong nhóm.
- Trong dự án, lấy `question["group_id"]` để biết câu hiện tại thuộc tình huống nào. Nếu khóa chưa có trong dict nhóm, tạo list rỗng, rồi append cả dict câu hỏi vào list ấy.

Ví dụ bố cục cần đạt:

```text
{
  "law11_direct_throw_in": [dict của EV001, dict của EV019],
  ...
}
```

Hàm đã được trợ lý hoàn thiện theo yêu cầu ở bước 3. Bạn có thể đọc vòng for để thấy từng dict câu hỏi được append vào đúng list nhóm; nguồn không bị sửa.

## 5. Hàm 2 — Phân nguyên nhóm

Hàm `assign_groups(groups, forced_dev_groups, extra_dev_groups)` nhận dict từ TODO 1 và hai set tên nhóm. Trả về hai list câu hỏi: development, test_final.

- Duyệt các tên nhóm bằng `sorted(groups)` để thứ tự không phụ thuộc vào cách nhập dict/set.
- Nhóm nằm trong forced_dev_groups hoặc extra_dev_groups thì đưa **cả nhóm** vào phát triển, nhóm khác đưa cả nhóm vào tập cuối kỳ.
- Dùng extend để thêm từng câu của list nhóm; dùng append(list_nhom) sẽ tạo list lồng nhau, không đúng list[dict] cần lưu.
- Sắp các câu trong nhóm theo id để kết quả có thể lặp lại. Không cắt một nhóm hai câu thành hai phần để cố đạt số lượng.

Đây là cách chia bằng danh sách nhóm tường minh theo kế hoạch đã xác nhận, không chọn ngẫu nhiên. Cùng nguồn, cùng kế hoạch, cùng thứ tự sắp xếp sẽ cho cùng danh sách ID ở hai tập. Nếu muốn đổi sang ngẫu nhiên sau này, phải thống nhất lại cách cân bằng và dùng random.Random(seed), lưu seed. Một seed riêng không bảo đảm đúng nhóm và phân bố.

## 6. Hàm 3 — Kiểm tra bằng set

Hàm `check_disjoint(development, test_final)` trả list thông báo lỗi.

- Tạo set id cho từng tập. Giao hai set phải rỗng.
- Tạo set group_id cho từng tập. Giao hai set cũng phải rỗng.
- Phép `&` lấy các giá trị xuất hiện ở cả hai set. Cần báo tên mã/nhóm cụ thể khi có giao.

Hai câu khác id vẫn có thể rò tình huống nếu cùng group_id. Kiểm tra ID riêng không phát hiện được điều này. Phần chạy đã chuẩn bị còn dùng Counter so sánh số lần xuất hiện của mọi ID với nguồn, để bắt mất câu/lặp câu trong cùng tập; đồng thời kiểm tra nội dung giữ nguyên, approved, mã luật, nhóm bắt buộc phát triển, số lượng và phân bố.

## 7. Kết quả kiểm tra bước 3

Người dùng yêu cầu trợ lý hoàn thiện code. Đã chạy 13 kiểm tra trong tests/test_split_questions.py bằng Conda ml_env, tất cả đạt, bao gồm:

1. Một nhóm hai câu và một nhóm một câu được gom đúng, không mất câu.
2. Một câu từng dùng điều chỉnh kéo theo mọi biến thể cùng nhóm vào phát triển.
3. Hai tập có cùng ID: báo lỗi.
4. Hai ID khác nhau nhưng cùng group ở hai tập: vẫn báo lỗi.
5. Câu bị bỏ sót hoặc lặp trong một tập: Counter phát hiện.
6. Câu draft hoặc mã luật không hợp lệ: không ghi bản chia.
7. Chạy hai lần với cùng nguồn/kế hoạch: cùng thứ tự ID. Thời gian trong manifest có thể khác; cách phân câu phải giống nhau.

Lệnh `python split_questions_exercise.py` đã chạy thành công (mã 0): 40 phát triển/40 kiểm tra, không mất/lặp câu, không trùng ID/nhóm. Dữ liệu, luật và lịch sử không đổi. Các mẫu lỗi chỉ được tạo trong bộ nhớ; không sửa bộ gốc. Lượt bước 3 chưa kiểm tra lưu tệp. Sau đó bước 4 bổ sung kiểm tra lưu/đọc lại và chống ghi đè, tổng 17 kiểm tra đạt; bộ tệp v1 đã được lưu và kiểm tra. Chưa chạy tìm kiếm.

## 8. Lệnh chạy hiện tại và sau khi hoàn thành

Chạy được ngay:

```powershell
cd D:\football-rules-chatbot
conda activate ml_env
python -m src.validate_questions data/evaluation/questions_draft.json
python split_questions_exercise.py --inspect
python split_questions_exercise.py
```

Lệnh cuối đã chạy thành công, mã 0: chia thử 40/40 trong bộ nhớ và kiểm tra tính toàn vẹn. Các lệnh trên không chạy TF-IDF hoặc ghi hai tập ra tệp. Kiểm tra hồi quy phần chia bằng `python -m unittest discover -s tests -p test_split_questions.py -v`.

Bước 4 đã dùng --write để lưu bản v1. Hiện kiểm tra lại bằng --verify; lệnh --write sẽ từ chối thư mục v1 đã có:

```powershell
python split_questions_exercise.py
python split_questions_exercise.py --verify
```

Lệnh không có --write chỉ tạo bản chia thử trong bộ nhớ và thống kê. Lệnh --write chỉ ghi khi đã vượt mọi kiểm tra và có hồ sơ duyệt theo ủy quyền trong kế hoạch; từ chối thư mục đã tồn tại. Nếu cần lượt mới, dùng `--output data/evaluation/splits/session_3_4_v2` để giữ lượt cũ.

Thư mục kết quả đã lưu:

```text
data/evaluation/splits/session_3_4_v1/
  source_questions.json  # bản chụp nguyên byte bộ gốc
  development.json      # tập phát triển
  test_final.json       # tập cuối kỳ, dành tuần 7
  split_manifest.json   # phương pháp, kế hoạch, mã băm, số lượng/phân bố
```

Các tệp này **đã tồn tại và được kiểm tra**. Bộ gốc được giữ nguyên byte. Kế hoạch split_plan.json đã cố định để còn khớp mã băm và plan_snapshot trong manifest; trạng thái hoàn thành ghi ở [báo cáo bước 4](results/session_3_4_step4_20261130.json) và PROGRESS. Không sửa kế hoạch hoặc bộ tệp v1 để cập nhật tiến độ; nếu cần thay đổi dữ liệu/phương án thì tạo phiên bản mới có truy vết.

## 9. Chỉ chạy tập phát triển trong buổi này

Bản chia đã được kiểm tra và lưu; bước 5 đã chạy thành công bằng lệnh:

```powershell
python dev_retrieval_demo.py
```

Lệnh cố định đọc development.json qua split_manifest.json, kiểm tra mã băm và xác nhận nhãn, dùng lại bộ tìm kiếm và hàm đánh giá hiện có. Không có tham số chọn test_final. Nếu thư mục chưa có, chương trình dừng trước khi chạy tìm kiếm.

Trong lượt chạy thử, chỉ câu answer được dùng để tính Hit@3 theo expected_ids. Các câu clarify/out_of_scope được ghi là chưa chấm hành vi bằng metric này; không giả định TF-IDF đã biết hỏi lại/từ chối. Kết quả phát triển đã lưu riêng trong docs/results/development/. Lượt 30/11/2026 đạt 36/37 answer (97,30%); EV008 chưa đạt vì law11-004 nằm hạng 4. Đã kiểm tra độc lập 37 dòng/111 kết quả về thứ tự, điểm dương, ID, nội dung, số khoản, nguồn và phiên bản; vết chạy xác nhận chỉ 37 câu answer phát triển được gọi. [Bảng kết quả và phân tích](SESSION_3_4_COMPLETION.md).

Không chạy `python evaluate_retrieval.py` theo mặc định trong buổi 3.4 vì mặc định dùng bộ 30 câu cũ, không phải tập phát triển vừa chia. Không truyền thẳng bộ câu hỏi mới vào chương trình cũ rồi coi là đã xác nhận nhãn. Dành lượt đánh giá test_final cho **tuần 7**.

## 10. Trạng thái thực tế

- Đã rà cấu trúc/tham chiếu 80 câu và đối chiếu với báo cáo nội dung đã lưu; chưa thay đổi nhãn hoặc trạng thái nguồn.
- Đã chốt 80 câu và 77 nhóm theo yêu cầu người dùng giao trợ lý duyệt; phương án 40/40 được ghi có truy vết, ba hàm chia đã hoàn thiện.
- Bước 1–3 đã hoàn thành theo yêu cầu; thuật toán chia đã kiểm tra với dữ liệu thật trong bộ nhớ, 13 kiểm tra đạt. Bước 4 đã lưu/kiểm tra bộ tệp v1, 17 kiểm tra đạt. Bước 5 đã chạy chỉ phát triển, Hit@3 answer 36/37. Buổi 3.4 hoàn thành; kết quả và giới hạn ghi trong bản chốt. Lịch sử chưa rõ vẫn được ghi nhận; tập cuối kỳ chưa truy vấn.
- [Báo cáo chuẩn bị](results/session_3_4_pre_split_review_20261130.json) lưu kết quả kiểm tra khung và các giới hạn nêu trên.
