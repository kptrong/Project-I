# Chatbot giải thích luật bóng đá bằng tiếng Việt

Dự án Project 1 cá nhân tại HUST, dự kiến thực hiện trong 8 tuần, sử dụng Python.

## Trạng thái hiện tại

Dữ liệu `data/processed/rules.json` có **71 mục `approved`, không còn `draft`**, cùng phiên bản `2026/27`: 4 mục Điều 11, 31 mục Điều 12, 11 mục Điều 13 và 25 mục Điều 14. Theo yêu cầu người dùng, trợ lý đã đối chiếu và duyệt 35 mục cuối của Điều 13–14 ngày **29/11/2026**; giữ nguyên nguyên văn và chỉnh rõ ba diễn giải. Ứng dụng chỉ tra cứu TF-IDF từ các mục `approved`, hiển thị số khoản, nội dung và URL nguồn. Bộ đánh giá hiện có 15 câu Điều 11 và 15 câu Điều 12, chấm theo `expected_ids`. Xem [hướng dẫn buổi 3.2 và lệnh chạy](docs/SESSION_3_2.md), [bảng đối chiếu Điều 13–14](docs/LAW13_14_REVIEW.md), [bảng Điều 12](docs/LAW12_REVIEW.md) và [hướng dẫn chấm theo ID](docs/RETRIEVAL_EVALUATION_BY_ID.md).

Phạm vi dự án: giải thích bằng tiếng Việt Điều 11–14 của luật bóng đá 11 người. Bộ dữ liệu đầu tiên chỉ gồm Điều 11 về việt vị; nguồn IFAB đã lưu là phiên bản **2026/27**, thu thập ngày **11/11/2026**. Xem mục tiêu và quy ước dữ liệu tại [docs/PROJECT_BRIEF.md](docs/PROJECT_BRIEF.md).

## Cài đặt trên Windows (PowerShell)

Môi trường sử dụng từ nay là Conda `ml_env`. Mở PowerShell đã có lệnh `conda` (hoặc Anaconda PowerShell Prompt):

```powershell
cd D:\football-rules-chatbot
conda activate ml_env
python --version
python -c "import sys; print(sys.executable)"
```

Dự án đã chạy thành công với Python 3.11.16 trong `ml_env` trên máy hiện tại. Các phần đọc/kiểm tra dữ liệu dùng thư viện chuẩn; bài tập TF-IDF tuần 2 dùng thêm `scikit-learn` trong `requirements.txt`.

Khi chuyển sang máy khác chưa có `ml_env`, sau khi cài Conda có thể tạo môi trường cho phần chương trình hiện tại bằng:

```powershell
conda create -n ml_env python=3.11
conda activate ml_env
```

Lệnh tạo môi trường trên chỉ phục vụ chương trình hiện tại, không sao chép các gói khác trong `ml_env` của máy cũ. `.venv` được tạo ở lần khởi tạo vẫn được giữ lại nhưng không cần dùng hoặc kích hoạt khi chạy bằng Conda.

## Chạy chương trình

Sau khi kích hoạt `ml_env`, chạy:

```powershell
python app.py
```

Ở menu, chọn `1` để Tra cứu luật. Nhập câu hỏi rồi nhấn Enter, tiếp tục nhập câu tiếp theo sau khi xem kết quả. Nhập `0` trong màn hình tra cứu để về menu, rồi nhập `0` ở menu để thoát.

Ở menu cũng có thể dùng `thoat`, `thoát`, `exit`, `quit`, `q` hoặc nhấn `Ctrl+C` để thoát. Câu chỉ có khoảng trắng trong màn hình tra cứu sẽ yêu cầu nhập lại; câu có danh sách kết quả rỗng sẽ hiện thông báo để hỏi lại.

## Kiểm tra nhanh

```powershell
conda activate ml_env
python --version
python -c "import sys; print(sys.executable)"
'exit' | python app.py
```

Đường dẫn Python phải thuộc môi trường `ml_env`. Lệnh cuối cần in tên chương trình, phạm vi dự kiến, hướng dẫn thoát và lời chào kết thúc; không trả lời câu hỏi về luật.

## Cấu trúc và nhiệm vụ

```text
football-rules-chatbot/
├── app.py                  # Điểm chạy chương trình dòng lệnh
├── src/
│   ├── data_loader.py      # Đọc JSON và khung bài tập lọc mục đã duyệt
│   └── validate_data.py    # Kiểm tra cấu trúc dữ liệu JSON
├── data/
│   ├── examples/           # JSON minh họa, tách riêng khỏi dữ liệu luật thật
│   ├── raw/                # Tài liệu nguồn gốc và thông tin nguồn/phiên bản
│   └── processed/          # Dữ liệu sau xử lý từ tài liệu nguồn
├── docs/
│   ├── PROJECT_BRIEF.md    # Mục tiêu, phạm vi và quy ước dữ liệu
│   └── PROGRESS.md         # Tiến độ, kiểm tra và bước tiếp theo
├── tests/                  # Kiểm tra tự động cho bộ kiểm tra dữ liệu
├── AGENTS.md               # Quy tắc dành cho trợ lý khi sửa dự án
├── README.md               # Hướng dẫn cài đặt và chạy
├── .gitignore              # Bỏ qua môi trường và tệp Python sinh tự động
├── .venv/                  # Môi trường cũ được giữ lại, hiện không dùng
└── .vscode/settings.json   # Cấu hình VS Code đã có, được giữ nguyên
```

Các tệp `.gitkeep` giữ những thư mục chưa có nội dung trong Git, không chứa dữ liệu luật.

VS Code hiện được cấu hình dùng Conda. Dùng **Python: Select Interpreter** và chọn **ml_env**. Với terminal đang mở, chạy `conda activate ml_env` trước khi chạy chương trình. Môi trường Conda thường nằm ngoài thư mục dự án; không sao chép thư mục môi trường vào Git.

## Bước tiếp theo

Đang thực hiện **buổi 3.4**: [hướng dẫn](docs/SESSION_3_4.md), [bảng 80 câu để người dùng xác nhận](docs/SESSION_3_4_REVIEW.md), [kế hoạch chia](data/evaluation/split_plan.json). Bước 1 đã chọn giữ 80 câu với mục tiêu 40/40 theo yêu cầu người dùng: 35 câu thuộc nhóm đã dùng/xem hoặc biến thể vào phát triển, thêm năm nhóm để bổ sung phân bố. [Quyết định bước 1](docs/SESSION_3_4_POLICY.md) ghi rõ kiểm tra còn thiếu answer Điều 11 mới. **Bước 2 đã hoàn thành theo yêu cầu người dùng giao trợ lý chốt: 80 nhãn/ý đáp án và 77 nhóm được duyệt, có ghi nguồn ủy quyền trong kế hoạch** theo [bảng kết luận bước 2](docs/SESSION_3_4_LABEL_REVIEW.md). **Bước 3 đã hoàn thiện ba hàm theo yêu cầu người dùng, 13 kiểm tra đạt; chạy chia thử trong bộ nhớ được 40/40, không mất/lặp câu hoặc trùng nhóm.** **Bước 4 đã lưu và kiểm tra bộ tệp v1: 40/40 câu, đủ 80 câu approved, không mất/lặp câu hoặc trùng nhóm.** Xem [bản chia đã lưu và cách kiểm tra](docs/SESSION_3_4_SAVED_SPLIT.md). **Bước 5 đã hoàn thành: Hit@3 phát triển 36/37 = 97,30% trên các câu answer; EV008 chưa đạt.** Ba câu clarify/ngoài phạm vi chưa chấm hành vi, tập cuối kỳ chưa truy vấn. Xem [bản chốt buổi 3.4 và bảng kết quả](docs/SESSION_3_4_COMPLETION.md).

```powershell
python split_questions_exercise.py --inspect
python split_questions_exercise.py
```

Lệnh đầu rà nguồn và kế hoạch; lệnh thứ hai chạy chia thử trong bộ nhớ và kiểm tra toàn bộ 80 câu, mã thoát 0. Kiểm tra bản đã lưu bằng `python split_questions_exercise.py --verify`; chạy kiểm tra phần chia/lưu bằng `python -m unittest discover -s tests -p test_split_questions.py -v` (17 kiểm tra đạt). Bản v1 đã tồn tại, không chạy --write để ghi đè. Kế hoạch đã cố định để mã băm khớp manifest. Đã chạy bước 5 bằng `python dev_retrieval_demo.py`, chỉ dùng tập phát triển; bạn có thể chạy lại và nhận báo cáo mới trong docs/results/development. **Buổi 3.4 đã hoàn thành.** Đây là kết quả truy hồi phát triển, chưa đo chất lượng giải thích hay khả năng hỏi thêm/từ chối. Tập cuối kỳ dành tuần 7.

**Buổi 3.3 đã hoàn thành ngày 30/11/2026.** [Bản chốt và lệnh chạy](docs/SESSION_3_3_COMPLETION.md) ghi đủ các đầu ra: 80 câu approved, 0 draft, 77 nhóm, bộ kiểm tra hoàn thiện, báo cáo đối chiếu từng câu và thống kê. Phạm vi gồm 18 câu Điều 11, 20 Điều 12, 17 Điều 13, 17 Điều 14 và 8 ngoài phạm vi. [Bộ câu hỏi](data/evaluation/questions_draft.json), [bảng theo dõi](docs/QUESTION_SET_REVIEW.md), [hướng dẫn](docs/SESSION_3_3.md). Lịch sử sử dụng đã được rà soát và ghi rõ phần chưa xác minh; giữ 35 cờ ứng viên phát triển để bàn ở buổi 3.4. Chưa chia tập hoặc đánh giá chất lượng. Bước tiếp theo là buổi 3.4.

```powershell
python -m src.validate_questions data/evaluation/questions_draft.json --summary-only
python -m src.validate_questions data/evaluation/questions_draft.json
```

Lệnh đầu chỉ thống kê, không xác nhận bộ câu hỏi hợp lệ đầy đủ. Lệnh thứ hai kiểm tra dạng trường, mã trùng, căn cứ luật đã duyệt và các ý đáp án của câu answer; hiện 80 câu đều hợp lệ, mã thoát 0. Validator không tự duyệt nội dung; trạng thái approved hiện có là kết quả đợt trợ lý đối chiếu theo yêu cầu người dùng. Bộ `retrieval_questions.json` cũ và lệnh đánh giá cũ giữ nguyên, chưa chuyển sang dùng bản nháp này. Chạy kiểm tra hồi quy phần mới: `python -m unittest discover -s tests -p test_validate_questions.py -v`.

**Buổi 3.2 hoàn thành ngày 29/11/2026:** hai TODO đã được kiểm tra; dữ liệu Điều 13–14 đã đối chiếu và duyệt; ứng dụng đã tạo chỉ mục từ 71 mục và chạy năm câu Điều 13/14/11. Cả năm câu đạt top 3, bốn câu đúng ở vị trí đầu. Câu hỏi vị trí chân thủ môn có law14-003 ở hạng 3, cần cải thiện xếp hạng sau này. Xem [kết quả thực tế](docs/results/session_3_2_after_approval_20261129_153247_533044.md) và [hướng dẫn chạy lại](docs/SESSION_3_2.md). Bộ năm câu chỉ là kiểm tra nhỏ, chưa đại diện chất lượng tổng thể.

```powershell
python src/validate_data.py data/processed/rules.json
python law13_14_draft_exercise.py
python app.py
```

Hai TODO đã có code. Chương trình bài tập chỉ tạo bản ghép thử mới trong `data/drafts/`, không sửa dữ liệu chính và từ chối ghi đè preview đã tồn tại. Lệnh kiểm tra bản ghép và đổi tên đầu ra nằm trong hướng dẫn buổi 3.2. Preview là bản chụp tại lúc tạo, có thể khác trạng thái duyệt của dữ liệu chính sau này.

Mốc trước khi thêm draft: bộ 30 câu Điều 11–12 ngày 24/11 đạt Hit@3 theo ID 30/30, mã đúng đứng đầu 25/30. Xem [báo cáo lịch sử](docs/RETRIEVAL_EVALUATION_BY_ID.md). Các kết quả tuần 2 vẫn được giữ nguyên.

## Buổi 2: kiểm tra dữ liệu JSON

Hai tệp trong `data/examples/` là **dữ liệu minh họa**, không chứa luật thật và không dùng để trả lời câu hỏi. Văn bản, URL miền `.invalid` và phiên bản `ILLUSTRATION-ONLY-v1` chỉ là giá trị giữ chỗ. Tệp có hậu tố `invalid` cố ý chứa lỗi; lỗi trạng thái và phiên bản trong đó cũng phục vụ kiểm tra.

Chạy từ thư mục gốc của dự án trong PowerShell:

```powershell
conda activate ml_env
python src/validate_data.py data/examples/law11_illustration_valid.json
python src/validate_data.py data/examples/law11_illustration_invalid.json
```

- Tệp thứ nhất: 2 mục hợp lệ về cấu trúc, đều là `draft`, mã thoát `0`.
- Tệp thứ hai: 5 lỗi gồm 2 trường thiếu, 1 mã trùng, 1 trạng thái sai và 1 phiên bản khác mốc; mã thoát `1` là kết quả dự kiến.
- Không đọc được tệp hoặc JSON sai cú pháp: báo lỗi và trả mã thoát `2`.
- Có thể thay đường dẫn bằng tệp khác; đặt đường dẫn trong dấu ngoặc kép nếu có khoảng trắng. Tệp phải là danh sách JSON không rỗng với các trường nêu trong `docs/PROJECT_BRIEF.md`.

`draft` nghĩa là chờ đối chiếu và duyệt. Chỉ đặt `approved` sau khi nội dung đã được kiểm tra với nguồn. Người dùng có thể tự duyệt hoặc yêu cầu trợ lý đối chiếu và duyệt các mục cụ thể. Chương trình kiểm tra tên trạng thái, còn việc đối chiếu nội dung được ghi trong nhật ký tiến độ.

Để phát hiện mã trùng, chương trình lưu từng `id` cùng vị trí đầu tiên vào một từ điển Python. Khi gặp lại cùng mã, nó báo mục hiện tại và mục đã dùng mã đó. Phiên bản được đối chiếu với mục đầu tiên có `edition` là chuỗi không rỗng.

Chạy các kiểm tra tự động bằng thư viện chuẩn (không cần cài thêm gói):

```powershell
python -m unittest discover -s tests -v
```

## Bước 3: bản nguồn Điều 11

Nguồn chính thức: [IFAB — Điều 11](https://www.theifab.com/laws/latest/offside/). Bản HTML thu thập ngày 11/11/2026 hiển thị phiên bản **2026/27**.

Mở [data/raw/IFAB_LAW11_SOURCE.md](data/raw/IFAB_LAW11_SOURCE.md) để xem tên tài liệu, URL, ngày thu thập, mã băm, bảng tiêu đề/vị trí bốn khoản 11.1–11.4 và cách tự đối chiếu khoản 11.3. Hồ sơ cũng ghi rõ cách xác minh phiên bản và những phần chưa xác minh. Chưa tạo diễn giải tiếng Việt hoặc JSON luật thật ở bước này.

## Bước 4: dữ liệu Điều 11 và duyệt nội dung

[data/processed/rules.json](data/processed/rules.json) chứa 4 mục tương ứng khoản 11.1–11.4, phiên bản `2026/27`. Mỗi mục giữ nguyên văn nguồn trong `original_text`, có diễn giải tiếng Việt trong `explanation_vi`, nguồn trỏ đến từng khoản và mã riêng `law11-001` đến `law11-004`. Các mục mới đều là `draft`.

```powershell
conda activate ml_env
python src/validate_data.py data/processed/rules.json
```

Xem [docs/LAW11_REVIEW.md](docs/LAW11_REVIEW.md) để hiểu cách chia đoạn, đối chiếu bản gốc và chuyển riêng các mục đã kiểm tra sang `approved`. Kiểm tra cấu trúc thành công không tự xác nhận nội dung luật hoặc duyệt thay người dùng.

## Bài tập đọc dữ liệu bằng Python

Trong `src/data_loader.py`, `load_rules(path)` đọc JSON bằng UTF-8 và trả về danh sách từ điển; `filter_approved_rules(records)` hiện đã hoàn thành vòng lặp lọc mục `approved`. `app.py` đã gọi hai hàm để liệt kê mục đã duyệt. Lệnh chạy riêng `data_loader.py` dưới đây chỉ đọc dữ liệu, chưa gọi hàm lọc.

```powershell
conda activate ml_env
python src/data_loader.py data/processed/rules.json
python -m unittest discover -s tests -p test_data_loader.py -v
```

Đọc lại bài học ban đầu, ví dụ nhỏ và các lệnh thử JSON lỗi tại [docs/DATA_LOADING_EXERCISE.md](docs/DATA_LOADING_EXERCISE.md). Tài liệu đó mô tả bài tập ở thời điểm tạo khung; mã hiện tại và tiến độ ghi nhận phần đã hoàn thành.

## Tuần 2, buổi 1: chuẩn bị văn bản

Làm theo [docs/TEXT_PREPARATION_EXERCISE.md](docs/TEXT_PREPARATION_EXERCISE.md): xem luồng đọc/lọc, đầu vào thật, kết quả ghép mong đợi và cách đối chiếu. Phần một mục người dùng viết đã chạy đúng; tài liệu có mẫu vòng lặp để tự áp dụng cho toàn bộ mục. Chưa triển khai TF-IDF.

```powershell
conda activate ml_env
python abc.py
```

`abc.py` là tệp thực hành hiện có; lệnh chạy nội dung bạn đã lưu trong tệp. Khi bắt đầu buổi này, tệp đang dùng một mẫu minh họa; bài tập hướng dẫn thay đầu vào bằng một mục đã duyệt từ dữ liệu thật.

## Tuần 2, buổi 2: khung tìm kiếm TF-IDF

Đọc lại [docs/TFIDF_EXERCISE.md](docs/TFIDF_EXERCISE.md). `src/text_preparation.py` dùng lại vòng lặp chuẩn bị văn bản; các hàm tạo ma trận, tính điểm và xếp hạng trong `src/tfidf_search.py` đã được triển khai. `tfidf_demo.py` chạy một câu hỏi từ dòng lệnh; `app.py` gọi bộ tìm kiếm qua menu Tra cứu luật.

```powershell
conda activate ml_env
python -m pip install -r requirements.txt
python -c "import sklearn; print(sklearn.__version__)"
```

Sau khi tự viết các TODO:

```powershell
python tfidf_demo.py "Nhận bóng trực tiếp từ ném biên có bị việt vị không?"
```

Khung còn TODO sẽ báo chưa hoàn thành; chưa thể coi đó là kết quả kiểm tra tìm kiếm.

## Tuần 2, buổi 4: đánh giá Hit@3

[docs/RETRIEVAL_EVALUATION.md](docs/RETRIEVAL_EVALUATION.md) giữ bảng 15 câu hỏi và khoản kỳ vọng của tuần 2. Từ ngày 20/11/2026, `evaluate_retrieval.py` đọc mặc định [data/evaluation/retrieval_questions.json](data/evaluation/retrieval_questions.json), chấm theo danh sách `expected_ids` của các nhãn `confirmed`. `expected_section` được giữ để đối chiếu ngữ cảnh. Chi tiết tại [hướng dẫn đánh giá theo ID](docs/RETRIEVAL_EVALUATION_BY_ID.md).

Ngày 24/11/2026, bộ JSON được mở rộng thành 30 câu, gồm Q01–Q15 Điều 11 và Q16–Q30 Điều 12. Theo yêu cầu người dùng, trợ lý đã đối chiếu toàn bộ các mã đáp án với dữ liệu luật đã duyệt, xác nhận 15 nhãn mới và ghi kết quả trong label_note. Cả 30 câu hiện có label_status là confirmed. [Báo cáo chấm đủ 30 câu](docs/results/by_id/hit_at_3_ids_20261124_150225_120880.md).

Sau khi đối chiếu mã mục cho một câu, sửa riêng `label_status` của câu đó thành `confirmed`. Chạy các lệnh dưới đây để đánh giá bộ nhãn hiện có.

```powershell
conda activate ml_env
python evaluate_retrieval.py
```

Kết quả theo ID được tạo riêng trong `docs/results/by_id/`, gồm `expected_ids`, trạng thái nhãn, mã đứng đầu, top 3 kèm điểm/nguồn và đạt/chưa đạt hoặc lý do chờ xác nhận. Báo cáo ghi rõ số câu đủ điều kiện làm mẫu số. Khi mẫu số bằng 0, chương trình ghi chưa công bố tỷ lệ. `summarize_hits([])` trả tỷ lệ nội bộ 0.0 để tránh chia cho 0.

Lần chạy ngày 15/11/2026 đạt **Hit@3 = 15/15 = 100%**. Khoản kỳ vọng đứng đầu ở **14/15 câu**; Q14 có khoản 11.2 đứng thứ hai. [Báo cáo và phân tích Q14](docs/results/law11_hit_at_3_20261115_175822_191323.md).

## Buổi 3.1: bắt đầu dữ liệu Điều 12

Đã chuẩn bị nguồn IFAB phiên bản 2026/27 và bản diễn giải nháp cho nhóm cản trở đối phương khi không có tiếp xúc, thuộc khoản 12.2. Xem [hồ sơ nguồn](data/raw/IFAB_LAW12_SOURCE.md) và [bài tập ánh xạ dict](docs/LAW12_DRAFT_EXERCISE.md).

Hoàn thành TODO trong `to_rule_record()` của `law12_draft_exercise.py`, đặt mục mới là `draft`, rồi chạy:

```powershell
conda activate ml_env
python law12_draft_exercise.py
python src/validate_data.py data/drafts/rules_law12_preview.json
```

Tệp đầu vào nằm tại `data/drafts/law12_starter_input.json`. Sau khi ánh xạ và kiểm tra đạt, chương trình tạo bản ghép thử `data/drafts/rules_law12_preview.json` để đối chiếu cùng dữ liệu Điều 11. Người dùng xác nhận nội dung từng mục trước khi chuyển trạng thái sang `approved`.

Ngày 18/11/2026, người dùng đã xác nhận mục `law12-001`. Mục này đã được đưa vào `data/processed/rules.json` với trạng thái `approved`. Chạy lại bài tập với cùng nội dung sẽ báo mục đã được tích hợp. Bản preview lưu giai đoạn ghép thử có mục Điều 12 ở trạng thái `draft`.

Để dùng dữ liệu đã duyệt, chạy lại `python app.py` để ứng dụng khởi tạo chỉ mục từ 35 mục đã duyệt. Có thể thử câu “Cản trở đối phương không có tiếp xúc” hoặc “Thủ môn giữ bóng quá tám giây thì bị xử phạt thế nào?”. Kiểm tra dữ liệu chính thức bằng `python src/validate_data.py data/processed/rules.json`.

Phần văn bản còn lại của Điều 12 đã được chia thành 30 mục `law12-002` đến `law12-031`, gồm các nhóm thuộc khoản 12.1–12.5. Các mục có nguyên văn, diễn giải tiếng Việt, nguồn, phiên bản và trạng thái duyệt riêng. [LAW12_REVIEW.md](docs/LAW12_REVIEW.md) ghi vị trí nguồn, điều kiện/ngoại lệ cần giữ và kết quả duyệt từng mục. Hai mục `law12-016`, `law12-017` đã được đối chiếu và duyệt lại ngày 20/11/2026 theo yêu cầu người dùng.
