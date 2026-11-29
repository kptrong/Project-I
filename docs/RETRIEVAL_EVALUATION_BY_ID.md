# Đánh giá Hit@3 theo mã mục luật

Ngày cập nhật 24/11/2026. Chương trình `evaluate_retrieval.py` đọc mặc định [retrieval_questions.json](../data/evaluation/retrieval_questions.json). Bảng [tuần 2](RETRIEVAL_EVALUATION.md) và các báo cáo tuần 2 là mốc đánh giá theo số khoản.

## Nhãn của một câu hỏi

`expected_ids` là danh sách các mã mục được chấp nhận để trả lời câu hỏi. Ví dụ một câu có thể chấp nhận cả hai mục nếu mỗi mục đều cung cấp đủ nội dung cần thiết. Một câu chỉ được tính một lần đạt dù có nhiều mã đúng trong top 3.

`label_status` nhận `pending` khi nhãn đang chờ đối chiếu và `confirmed` sau khi người dùng tự kiểm tra hoặc giao trợ lý đối chiếu câu hỏi với từng mục được chấp nhận. Trạng thái nhãn đánh giá tách khỏi `review_status` của dữ liệu luật.

`expected_section` được giữ làm ngữ cảnh từ bảng cũ. Phép tính sử dụng `expected_ids`. Các đề xuất dưới đây được đối chiếu với dữ liệu, trước khi chạy tìm kiếm.

| Câu | expected_ids | Căn cứ | Trạng thái |
|---|---|---|---|
| Q01 | `["law11-001"]` | Các điều kiện vị trí và bộ phận cơ thể được xét nằm trong law11-001. | confirmed |
| Q02 | `["law11-002"]` | Thời điểm đồng đội chơi/chạm bóng và mốc tiếp xúc được nêu trong law11-002. | confirmed |
| Q03 | `["law11-002"]` | Các dấu hiệu kiểm soát bóng để xác định chủ động chơi bóng nằm trong law11-002. | confirmed |
| Q04 | `["law11-004"]` | Phạt gián tiếp và nơi thực hiện khi có lỗi việt vị nằm trong law11-004. | confirmed |
| Q05 | `["law11-003"]` | Ba ngoại lệ nhận bóng trực tiếp được liệt kê trong law11-003. | confirmed |
| Q06 | `["law11-001"]` | Ngoại lệ vị trí khi ngang hàng cầu thủ đối phương thứ hai nằm trong law11-001. | confirmed |
| Q07 | `["law11-001"]` | Loại bàn tay/cánh tay khỏi việc xác định vị trí nằm trong law11-001. | confirmed |
| Q08 | `["law11-002"]` | Can thiệp đối phương bằng che chắn rõ ràng tầm nhìn nằm trong law11-002. | confirmed |
| Q09 | `["law11-002"]` | Chủ động chơi bóng không mất tính chất vì chuyền hỏng, cùng ngoại lệ cố ý cứu thua, nằm trong law11-002. | confirmed |
| Q10 | `["law11-004"]` | Cầu thủ phòng ngự rời sân và khoảng thời gian vẫn được tính nằm trong law11-004. | confirmed |
| Q11 | `["law11-003"]` | Nhận bóng trực tiếp từ ném biên nằm trong law11-003. | confirmed |
| Q12 | `["law11-003"]` | Nhận bóng trực tiếp từ phạt góc nằm trong law11-003. | confirmed |
| Q13 | `["law11-003"]` | Nhận bóng trực tiếp từ phát bóng cầu môn nằm trong law11-003. | confirmed |
| Q14 | `["law11-002"]` | Ngoại lệ dùng lần tiếp xúc cuối khi thủ môn ném bóng nằm trong law11-002. | confirmed |
| Q15 | `["law11-004"]` | Cầu thủ tấn công đứng trong cầu môn khi bóng vào lưới cùng ngoại lệ lỗi nằm trong law11-004. | confirmed |

Bộ câu hỏi hiện có **30 câu**, gồm Q01–Q15 về Điều 11 và Q16–Q30 về Điều 12. Ngày 24/11/2026, theo yêu cầu người dùng, trợ lý đã đối chiếu toàn bộ nhãn với dữ liệu luật và xác nhận thêm 15 nhãn Điều 12. Hiện có **30/30 câu đủ điều kiện chấm**, toàn bộ label_status là confirmed. Căn cứ và thông tin đối chiếu nằm trong label_note của từng câu ở JSON.

## Câu hỏi Điều 12 bổ sung ngày 24/11/2026

Q16–Q30 gồm 5 câu trực tiếp, 5 câu diễn đạt lại và 5 câu về ngoại lệ, được đối chiếu với dữ liệu IFAB 2026/27 đã duyệt. Các câu phủ khoản 12.1–12.5 và là bộ khởi đầu cho Điều 12. Cả 15 nhãn đã được trợ lý đối chiếu và chuyển sang confirmed theo yêu cầu người dùng.

| Câu | Nhóm | Câu hỏi | expected_ids | Khoản |
|---|---|---|---|---|
| Q16 | Trực tiếp | Ba mức độ bất cẩn, liều lĩnh và dùng lực quá mức khi phạm lỗi với đối phương khác nhau thế nào? | `law12-002` | 12.1 |
| Q17 | Trực tiếp | Khi nào thủ môn bị phạt gián tiếp vì dùng tay bắt bóng do đồng đội cố ý đá về? | `law12-010` | 12.2 |
| Q18 | Trực tiếp | Thủ môn kiểm soát bóng bằng tay trong khu phạt đền của mình quá tám giây thì bị xử lý thế nào, trọng tài đếm ra sao? | `law12-011` | 12.3 |
| Q19 | Trực tiếp | Những hành vi ăn mừng bàn thắng nào khiến cầu thủ phải nhận thẻ vàng? | `law12-018` | 12.4 |
| Q20 | Trực tiếp | Chạm bóng bằng giày đang cầm trong tay có thể dẫn đến phạt trực tiếp hay phạt đền không? | `law12-030` | 12.5 |
| Q21 | Diễn đạt lại | Bóng vô tình chạm tay tôi có phải lúc nào cũng là lỗi không, và tư thế tay được xét như thế nào? | `law12-004` | 12.1 |
| Q22 | Diễn đạt lại | Đá cắt kéo hoặc ngả bàn đèn được phép trong trường hợp nào? | `law12-006` | 12.2 |
| Q23 | Diễn đạt lại | Tôi cố dùng lời nói làm đối phương mất tập trung lúc bóng đang lăn, có thể bị thẻ vàng không? | `law12-017` | 12.4 |
| Q24 | Diễn đạt lại | Một cầu thủ cố tình mang bóng đi sau khi trọng tài dừng trận đấu, khiến việc bắt đầu lại bị trì hoãn quá mức. Cầu thủ đó có bị cảnh cáo không? | `law12-016` | 12.4 |
| Q25 | Diễn đạt lại | Trọng tài dừng trận đấu vì cầu thủ phạm lỗi với người ngoài cuộc ngay trong sân khi bóng còn trong cuộc thì bắt đầu lại bằng gì? | `law12-028` | 12.5 |
| Q26 | Ngoại lệ | Thủ môn nhận bóng do đồng đội cố ý đá về, rõ ràng cố đá để đưa bóng vào cuộc nhưng đá hụt rồi dùng tay bắt lại trong khu phạt đền. Trường hợp này có ngoại lệ không? | `law12-010` | 12.2 |
| Q27 | Ngoại lệ | Nếu bàn thắng bị từ chối, cầu thủ đã cởi áo ăn mừng có còn bị cảnh cáo không? | `law12-018` | 12.4 |
| Q28 | Ngoại lệ | Hậu vệ phạm lỗi tước cơ hội ghi bàn rõ rệt trong khu phạt đền của mình và trọng tài cho phạt đền. Khi nào hậu vệ nhận thẻ vàng thay vì thẻ đỏ? | `law12-019` | 12.4 |
| Q29 | Ngoại lệ | Cầu thủ cố ý dùng tay ngăn bàn nhưng đội đối phương vẫn ghi bàn nhờ trọng tài cho lợi thế. Có phải nhận thẻ vàng vì nỗ lực ngăn bàn đó không? | `law12-017`, `law12-014` | 12.4 |
| Q30 | Ngoại lệ | Hậu vệ bắt đầu giữ tiền đạo ngoài khu phạt đền rồi tiếp tục giữ khi cả hai đã vào trong khu phạt đền, lúc bóng đang trong cuộc. Trọng tài cho quả phạt nào? | `law12-015` | 12.4 |

Q29 chấp nhận hai mã vì law12-017 và law12-014 đều chứa đủ căn cứ về lợi thế dẫn đến bàn thắng. Mỗi câu vẫn chỉ được tính một lần đạt.

Lần chạy trước khi xác nhận các nhãn Điều 12 được giữ trong [báo cáo 15/30 câu](results/by_id/hit_at_3_ids_20261124_145208_022519.md). Sau khi đối chiếu và xác nhận, [báo cáo chấm đủ bộ](results/by_id/hit_at_3_ids_20261124_150225_120880.md) ghi đủ điều kiện 30/30 câu, Hit@3 theo ID bằng 30/30 = 100%. Điều 11 đạt 15/15 và Điều 12 đạt 15/15.

Mã được chấp nhận đứng đầu ở 25/30 câu, gồm 10/15 câu Điều 11 và 15/15 câu Điều 12. Q02, Q04, Q08, Q09, Q14 có mã đúng ở vị trí thứ hai hoặc thứ ba. Kết quả này áp dụng cho bộ 30 câu đã đối chiếu.

## Cách chấm và mẫu số

```python
accepted_ids = set(expected_ids)
for result in results[:3]:
    if result["id"] in accepted_ids:
        return True
return False
```

Với mỗi câu đủ điều kiện, chương trình lấy tối đa ba kết quả theo thứ tự tìm kiếm. Gặp một mã thuộc danh sách được chấp nhận thì câu đạt. Mục khác mã dù cùng `section` vẫn có thể chứa nội dung khác và được tính chưa đạt.

```text
Hit@3 = số câu đạt / số câu đủ điều kiện chấm
```

Các điều kiện đưa một câu vào mẫu số gồm nhãn `confirmed` và danh sách `expected_ids` có mã hợp lệ trong dữ liệu. Câu được chấm nhưng kết quả rỗng được tính là chưa đạt. Nhãn pending có lý do bỏ qua riêng trong báo cáo. Nếu mục kỳ vọng đang là draft và chưa có trong chỉ mục approved, câu đã xác nhận vẫn nằm trong mẫu số và có ghi chú về mã chưa được lập chỉ mục. Mã không tồn tại trong dữ liệu được báo lỗi để sửa nhãn.

Với danh sách câu hỏi rỗng, chương trình tạo báo cáo tổng 0 câu và 0 câu đủ điều kiện. Hàm tổng hợp trả tỷ lệ nội bộ 0.0 để tránh chia cho 0. Báo cáo ghi “chưa công bố tỷ lệ” khi mẫu số bằng 0.

## Xác nhận và chạy

Mở JSON, kiểm tra nội dung câu hỏi và các mục trong `expected_ids`. Sau khi đồng ý với mã của một câu, sửa riêng `label_status` của câu đó thành `confirmed`. Những nhãn chưa đối chiếu giữ `pending`. Có thể sửa danh sách mã trước khi xác nhận.

```powershell
conda activate ml_env
python src/validate_data.py data/processed/rules.json
python -m unittest discover -s tests -v
python evaluate_retrieval.py
```

Báo cáo mặc định được tạo trong `docs/results/by_id/`, tên bắt đầu bằng `hit_at_3_ids_`. Các báo cáo được tạo mới theo thời gian chạy. Đường dẫn `--output` đã tồn tại sẽ bị từ chối để bảo toàn kết quả.

```powershell
python evaluate_retrieval.py --questions data/evaluation/retrieval_questions.json
python evaluate_retrieval.py --output docs/results/by_id/lan_chay_moi.md
```

Chương trình vẫn đọc được bảng Markdown bốn cột cũ qua `--questions`. Các dòng chỉ có khoản được chuyển thành `expected_ids: []` và `label_status: "pending"`, để người dùng bổ sung nhãn ID trong JSON trước khi chấm.

## Kiểm tra hồi quy

| Trường hợp | expected_ids | ID trả về theo thứ tự | Mong đợi |
|---|---|---|---|
| Mã đúng đứng đầu | law12-017 | law12-017, law12-018 | True |
| Mã đúng đứng thứ hai | law12-017 | law12-018, law12-017 | True |
| Kết quả rỗng | law12-017 | [] | False |
| Sai mục dù cùng khoản 12.4 | law12-017 | law12-018 | False |

Hai trường hợp đạt trên bốn trường hợp đủ điều kiện cho tỷ lệ kiểm tra 2/4 = 50%. Đây là kiểm tra logic bằng đầu vào mô phỏng. Các kiểm tra tự động còn kiểm tra giới hạn top 3, nhiều mã được chấp nhận, mẫu số bỏ qua pending, tập rỗng, mục chưa được duyệt vẫn nằm trong mẫu số khi nhãn đã xác nhận, nguồn kết quả không khớp, đọc nhãn cũ, mã không tồn tại và bảo vệ tệp báo cáo.

