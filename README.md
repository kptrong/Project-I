# Chatbot giải thích luật bóng đá bằng tiếng Việt

Dự án Project 1 cá nhân tại HUST, dự kiến thực hiện trong 8 tuần, sử dụng Python.

## Trạng thái hiện tại

Dữ liệu `data/processed/rules.json` có 35 mục đã duyệt, gồm 4 mục Điều 11 và 31 mục Điều 12, cùng phiên bản `2026/27`. Các mục Điều 12 đã được đối chiếu và chuyển sang `approved` theo yêu cầu người dùng, hoàn thành buổi 3.1 ngày 19/11/2026. Ứng dụng tra cứu TF-IDF từ các mục `approved`, hiển thị số khoản, nội dung và URL nguồn. Xem [bảng đối chiếu Điều 12](docs/LAW12_REVIEW.md) và lịch sử kiểm tra trong `docs/PROGRESS.md`.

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

Buổi 3.1 đã hoàn thành phần dữ liệu Điều 12. Tiếp theo, xây dựng bộ câu hỏi đánh giá Điều 12 và cải thiện xếp hạng khi tìm chung Điều 11–12. Lần kiểm tra sau mở rộng vẫn đạt Hit@3 = 15/15 trên bộ câu hỏi Điều 11, với 10/15 câu có khoản kỳ vọng đứng đầu. Năm câu thử Điều 12 đều trả đúng nhóm đứng đầu. Xem kết quả cụ thể trong [bảng đối chiếu và kiểm tra Điều 12](docs/LAW12_REVIEW.md).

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

[docs/RETRIEVAL_EVALUATION.md](docs/RETRIEVAL_EVALUATION.md) chứa bảng 15 câu hỏi và khoản kỳ vọng được đối chiếu từ dữ liệu đã duyệt trước khi chạy. Chương trình đọc trực tiếp bảng này. Hai hàm kiểm tra top 3 và tổng hợp Hit@3 trong `evaluate_retrieval.py` đã được triển khai và kiểm tra.

Khi các nhãn đã được xác nhận và hai TODO đã hoàn thành, dùng các lệnh dưới đây để đánh giá bộ câu hỏi.

```powershell
conda activate ml_env
python evaluate_retrieval.py
```

Kết quả thực tế sẽ được lưu trong `docs/results/`, gồm khoản kỳ vọng, khoản đứng đầu, top 3 kèm điểm/nguồn và đạt hay chưa đạt cho từng câu. Nhật ký tiến độ ghi riêng các phần đã kiểm tra và phần đang chờ người dùng.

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

Phần văn bản còn lại của Điều 12 đã được chia thành 30 mục `law12-002` đến `law12-031`, gồm các nhóm thuộc khoản 12.1–12.5. Các mục có nguyên văn, diễn giải tiếng Việt, nguồn, phiên bản và trạng thái duyệt riêng. [LAW12_REVIEW.md](docs/LAW12_REVIEW.md) ghi vị trí nguồn, điều kiện/ngoại lệ cần giữ và kết quả duyệt từng mục. Dữ liệu hiện có tổng cộng 35 mục, đều là `approved`.
