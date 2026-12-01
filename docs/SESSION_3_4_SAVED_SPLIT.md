# Buổi 3.4 — Bước 4: đã lưu và kiểm tra hai tập

Ngày hoàn thành: 30/11/2026. Conda ml_env. Thư mục: `data/evaluation/splits/session_3_4_v1/`.

| Tệp | Vai trò |
|---|---|
| source_questions.json | Bản chụp đủ 80 câu, giống bộ gốc từng byte. |
| development.json | 40 câu phát triển, 38 nhóm. |
| test_final.json | 40 câu kiểm tra cuối kỳ, 39 nhóm; chưa truy vấn tìm kiếm. |
| split_manifest.json | Cách chia, bản chụp kế hoạch, mã băm, thống kê và chính sách đánh giá. |

## Kết quả đã kiểm tra

- Đủ 80 ID đúng một lần; không mất/lặp câu, không thêm câu và không đổi nội dung.
- Giao ID và group_id giữa hai tập đều rỗng; giữ nguyên ba cặp diễn đạt lại.
- Mọi câu approved; expected_ids hợp lệ trong dữ liệu luật approved cùng bản 2026/27.
- Đủ 33 nhóm/35 câu có lịch sử đã biết ở phát triển.
- Bộ gốc, dữ liệu luật và metadata lịch sử giữ nguyên mã băm.
- Mã băm ba tệp dữ liệu khớp manifest; thống kê, phương pháp, thứ tự câu và bản chụp kế hoạch khớp.
- 17/17 kiểm tra đạt, gồm đọc lại bản lưu, từ chối ghi đè, phát hiện tệp bị sửa và thống kê manifest sai. Bốn kiểm tra lưu tệp ban đầu bị sandbox chặn thư mục tạm Windows, chạy lại theo quyền được cấp đã đạt.

## Thống kê từ các tệp đã lưu

| Loại câu | Phát triển | Kiểm tra cuối kỳ |
|---|---:|---:|
| knowledge | 15 | 5 |
| application | 12 | 13 |
| exception | 10 | 5 |
| insufficient_information | 2 | 10 |
| out_of_scope | 1 | 7 |

| Phạm vi theo mã luật | Phát triển | Kiểm tra cuối kỳ |
|---|---:|---:|
| Điều 11 | 17 | 1 |
| Điều 12 | 16 | 4 |
| Điều 13 | 3 | 14 |
| Điều 14 | 3 | 14 |
| Không tham chiếu luật (ngoài phạm vi) | 1 | 7 |

Tập phát triển có 37 answer/2 clarify/1 ngoài phạm vi; tập kiểm tra có 23 answer/10 clarify/7 ngoài phạm vi. Điều 11 trong tập kiểm tra chỉ có clarify, chưa có answer mới để đo tìm kiếm. Lịch sử used_for_tuning vẫn chưa xác minh; giữ nguyên thông tin và chính sách thận trọng.

## Tự kiểm tra trên Windows

```powershell
cd D:\football-rules-chatbot
conda activate ml_env
python split_questions_exercise.py --verify
python -m unittest discover -s tests -p test_split_questions.py -v
```

Có thể kiểm tra cấu trúc từng tệp bằng:

```powershell
python -m src.validate_questions data/evaluation/splits/session_3_4_v1/development.json
python -m src.validate_questions data/evaluation/splits/session_3_4_v1/test_final.json
```

Các lệnh trên không chạy tìm kiếm. Không chạy lại --write để ghi đè bản v1; chương trình từ chối thư mục đã tồn tại. Kế hoạch đã cố định để mã băm trong manifest còn khớp. Nếu cần thay đổi kế hoạch/dữ liệu, tạo phiên bản chia mới có truy vết.

**Bước 4 hoàn thành.** Cập nhật sau đó: bước 5 đã chạy `python dev_retrieval_demo.py` chỉ trên phát triển, Hit@3 answer 36/37. Xem [bản chốt buổi 3.4](SESSION_3_4_COMPLETION.md); giữ test_final cho tuần 7.

[Báo cáo chi tiết và mã băm](results/session_3_4_step4_20261130.json).
