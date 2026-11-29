# Đối chiếu dữ liệu Điều 12 — phiên bản 2026/27

Ngày 20/11/2026, trợ lý đã đối chiếu và duyệt lại `law12-016`, `law12-017` theo yêu cầu người dùng. [rules.json](../data/processed/rules.json) hiện có 35 mục `approved`. Lịch sử duyệt ngày 19/11/2026 và các cập nhật sau đó được ghi ở cuối tài liệu.

Nguồn là bản IFAB tiếng Anh thu thập ngày 18/11/2026. Thông tin phiên bản, bản HTML và mã băm nằm trong [hồ sơ nguồn](../data/raw/IFAB_LAW12_SOURCE.md).

## Quy ước trích nguyên văn và vị trí

- `original_text` giữ câu chữ, dấu câu của các đoạn văn trong bản HTML, sau khi giải mã ký tự HTML và chuẩn hóa khoảng trắng. Các đoạn và tiêu đề phụ được nối bằng một dòng trống. Danh sách trong HTML được thể hiện thành các đoạn liên tiếp, giữ nguyên thứ tự các ý.
- Nội dung trong thẻ `addedexplanation` được giữ lại. Nội dung trong `deletedexplanation` là phần bị gạch bỏ của đợt sửa luật và được loại khi trích văn bản có hiệu lực. Chú giải khi rê chuột trong thuộc tính `data-explanation` được dùng để xem trên bản nguồn.
- Các mã P001, P002… dưới đây đánh số các đoạn `<p>` có văn bản còn hiệu lực, bắt đầu lại trong từng `article`. Các dòng tiêu đề và đoạn chỉ chứa hình ảnh được bỏ qua khi đếm. P001 là vị trí đoạn trong bản lưu, còn `section` trong JSON là số khoản chính thức của IFAB.
- Dùng Ctrl+F để tìm `id="direct-free-kick"`, `id="indirect-free-kick"` hoặc tên khối tương ứng trong bản HTML. Đếm các đoạn `<p>` có chữ theo quy ước trên. Mỗi mục còn có URL trỏ tới đúng khối nguồn.
- Ngữ cảnh Introduction/P001 được ghép vào các nhóm có trường hợp bắt đầu lại khi bóng đang trong cuộc. Một số nhóm ghép thêm đoạn liên quan ở khoản khác để giữ đủ ngoại lệ hoặc hình thức kỷ luật, được ghi trong bảng.
- Phần văn bản gồm 181 đoạn nguồn có hiệu lực đã được bao phủ bởi các nhóm Điều 12. Ảnh minh họa ranh giới cánh tay vẫn được xem trong bản HTML ở phần Handling the ball.

## Bảng chia nhóm và đối chiếu

| Mã | Khoản | Nội dung | Đoạn nguồn chính và ngữ cảnh | Điều kiện cần giữ cùng nhau | Trạng thái |
|---|---|---|---|---|---|
| `law12-001` | 12.2 | Cản trở đối phương khi không có tiếp xúc | `indirect-free-kick` P001, P003, P015–P017; `introduction` P001 | Giữ định nghĩa, vị trí, che bóng và tì người hợp lệ. | approved |
| `law12-002` | 12.1 | Phạt trực tiếp và ba mức độ của hành vi phạm lỗi | `direct-free-kick` P001–P012; `introduction` P001 | Giữ danh sách hành vi cùng ba mức độ và hình thức kỷ luật. | approved |
| `law12-003` | 12.1 | Các lỗi phạt trực tiếp khác, gồm giữ người và cản trở có tiếp xúc | `direct-free-kick` P013–P019; `introduction` P001 | Giữ ngoại lệ thủ môn trong khu phạt đền; đọc nhóm dùng tay kèm theo. | approved |
| `law12-004` | 12.1 | Dùng tay chơi bóng và ghi bàn sau khi bóng chạm tay | `direct-free-kick` P013–P014, P020–P026; `introduction` P001 | Giữ ranh giới cánh tay, tư thế làm cơ thể lớn bất thường và hai trường hợp ghi bàn. | approved |
| `law12-005` | 12.1 | Dùng tay của thủ môn và ngoại lệ kỷ luật khi chạm bóng lần hai | `direct-free-kick` P027; `introduction` P001 | Giữ ngoại lệ chạm lần hai và điều kiện SPA/DOGSO với quy tắc thủ môn. | approved |
| `law12-006` | 12.2 | Chơi bóng nguy hiểm và điều kiện cho phép đá cắt kéo, xe đạp chổng ngược | `indirect-free-kick` P001–P002, P013–P014; `introduction` P001; `direct-free-kick` P009 | Giữ định nghĩa nguy hiểm, điều kiện đá cắt kéo và liên hệ lỗi có tiếp xúc. | approved |
| `law12-007` | 12.2 | Phạt gián tiếp vì phản đối, lời nói và các lỗi khác phải dừng trận đấu | `indirect-free-kick` P001, P004, P007; `introduction` P001 | Giữ điều kiện dừng trận đấu để kỷ luật đối với các lỗi khác. | approved |
| `law12-008` | 12.2 | Ngăn thủ môn thả bóng hoặc đá bóng trong lúc thủ môn đang thả | `indirect-free-kick` P001, P005; `introduction` P001; `corner-kick` P007 | Giữ cả giai đoạn thủ môn đang thả bóng và quyền được bảo vệ khi kiểm soát bằng tay. | approved |
| `law12-009` | 12.2 | Cố ý dùng mẹo chuyền bóng cho thủ môn để lách luật | `indirect-free-kick` P001, P006; `introduction` P001; `disciplinary-action` P027, P039 | Giữ cả trường hợp thủ môn khởi xướng, dù có chạm tay hay không, cùng thẻ vàng. | approved |
| `law12-010` | 12.2 | Thủ môn chạm tay lần nữa, nhận bóng đồng đội đá về hoặc ném biên | `indirect-free-kick` P008–P012; `introduction` P001; `direct-free-kick` P027 | Giữ ngoại lệ đã rõ ràng đá/cố đá bóng; kèm ngoại lệ kỷ luật do chơi bóng lần hai. | approved |
| `law12-011` | 12.3 | Thủ môn giữ bóng quá tám giây và cách xác định kiểm soát bóng | `corner-kick` P001–P007; `introduction` P001 | Giữ vị trí thủ môn, thời lượng hơn tám giây, cách tính và đếm năm giây cuối. | approved |
| `law12-012` | 12.4 | Thẩm quyền kỷ luật của trọng tài và ý nghĩa thẻ vàng, thẻ đỏ | `disciplinary-action` P001–P005 | Giữ thời điểm bắt đầu/kết thúc thẩm quyền và các đối tượng có thể nhận thẻ. | approved |
| `law12-013` | 12.4 | Đá phạt nhanh khi trọng tài định rút thẻ | `disciplinary-action` P006 | Giữ đủ ba điều kiện đá phạt nhanh và cách xử lý DOGSO/SPA ở lần dừng kế tiếp. | approved |
| `law12-014` | 12.4 | Áp dụng lợi thế và xử lý thẻ ở lần bóng ngoài cuộc tiếp theo | `disciplinary-action` P007–P008 | Giữ ngoại lệ ghi bàn sau lợi thế, thẻ vàng thứ hai và lỗi nghiêm trọng hơn. | approved |
| `law12-015` | 12.4 | Giữ đối phương từ ngoài vào trong khu phạt đền | `disciplinary-action` P009; `introduction` P001 | Giữ sự liên tục của hành vi giữ từ ngoài vào trong khu phạt đền. | approved |
| `law12-016` | 12.4 | Các lỗi thẻ vàng và trì hoãn bắt đầu lại trận đấu | `disciplinary-action` P010–P026, P048–P050 và ghi chú sửa luật | Giữ danh sách riêng, điều kiện trì hoãn quá mức và quy định 2026/27. | approved |
| `law12-017` | 12.4 | Thẻ vàng vì hành vi phi thể thao và các ngoại lệ | `disciplinary-action` P027–P040, đoạn Advantage và ghi chú sửa luật | Giữ các ngoại lệ phạt đền, lợi thế dẫn đến bàn thắng và quy định 2026/27. | approved |
| `law12-018` | 12.4 | Ăn mừng bàn thắng và các trường hợp phải nhận thẻ vàng | `disciplinary-action` P041–P047 | Giữ điều kiện dù bàn thắng bị từ chối và việc rời sân ăn mừng tự nó không bị thẻ. | approved |
| `law12-019` | 12.4 | Các lỗi thẻ đỏ và điều kiện tước cơ hội ghi bàn rõ rệt (DOGSO) | `disciplinary-action` P051–P073 | Giữ toàn bộ ngoại lệ DOGSO, các yếu tố đánh giá và nhãn tùy chọn theo giải đấu. | approved |
| `law12-020` | 12.4 | Phạm lỗi nghiêm trọng khi xoạc hoặc tranh chấp bóng | `disciplinary-action` P051, P055, P074–P075 | Giữ bối cảnh tranh chấp bóng, lực quá mức hoặc nguy hiểm và hình thức thẻ đỏ. | approved |
| `law12-021` | 12.4 | Hành vi bạo lực và ngoại lệ đối với lực không đáng kể | `disciplinary-action` P051, P057, P076–P077 | Giữ bối cảnh không tranh chấp bóng, có/không tiếp xúc và ngoại lệ lực không đáng kể. | approved |
| `law12-022` | 12.4 | Không xác định được người phạm lỗi trong khu kỹ thuật | `disciplinary-action` P078 | Giữ điều kiện không xác định được người phạm lỗi và huấn luyện viên đang có mặt. | approved |
| `law12-023` | 12.4 | Nhắc nhở quan chức đội và trường hợp cần tăng mức kỷ luật | `disciplinary-action` P079–P083 | Giữ việc lặp lại hoặc vi phạm rõ ràng có thể nâng mức từ nhắc nhở lên thẻ. | approved |
| `law12-024` | 12.4 | Các hành vi thẻ vàng của quan chức đội | `disciplinary-action` P084–P096 | Giữ các ví dụ phản đối và tính chất danh sách không đầy đủ. | approved |
| `law12-025` | 12.4 | Các hành vi truất quyền thi đấu của quan chức đội | `disciplinary-action` P097–P113 | Giữ điều kiện giải đấu lựa chọn và trường hợp cầu thủ thực tế không rời sân. | approved |
| `law12-026` | 12.4 | Kỷ luật khi ném đồ vật hoặc bóng | `disciplinary-action` P114–P116 | Giữ phân biệt liều lĩnh/thẻ vàng và lực quá mức/thẻ đỏ. | approved |
| `law12-027` | 12.5 | Bắt đầu lại trận đấu khi bóng ngoài cuộc, lỗi trong sân và lỗi bằng lời nói | `restart-of-play-after-fouls-and-misconduct` P001–P004 | Giữ trạng thái bóng, đối tượng bị phạm lỗi và quy định lỗi bằng lời nói. | approved |
| `law12-028` | 12.5 | Phạm lỗi với tác nhân ngoài cuộc và ngoại lệ tự ý rời sân | `restart-of-play-after-fouls-and-misconduct` P005; `introduction` P001 | Giữ ngoại lệ tự ý rời sân cùng vị trí phạt gián tiếp. | approved |
| `law12-029` | 12.5 | Lỗi ngoài sân và vị trí đá phạt trên đường biên | `restart-of-play-after-fouls-and-misconduct` P006–P010; `introduction` P001 | Giữ đối tượng đối phương/đội mình, điểm trên đường biên và điều kiện phạt đền. | approved |
| `law12-030` | 12.5 | Chạm bóng bằng đồ vật đang cầm trong tay | `restart-of-play-after-fouls-and-misconduct` P011; `introduction` P001 | Giữ việc đồ vật đang được cầm trong tay cùng kiểu bắt đầu lại. | approved |
| `law12-031` | 12.5 | Ném hoặc đá đồ vật và vị trí bắt đầu lại trận đấu | `restart-of-play-after-fouls-and-misconduct` P012–P013; `introduction` P001; `disciplinary-action` P114–P116 | Giữ ngoại lệ đối với bóng thi đấu, đối tượng, điểm bắt đầu lại và kỷ luật ném đồ vật. | approved |

## Cách duyệt từng mục

1. Tìm ID trong `rules.json`, đọc `original_text` và tìm các đoạn tương ứng trong bản HTML theo bảng. Đọc cả phần ngữ cảnh ghép thêm.
2. Đối chiếu từng ý trong `explanation_vi`, đặc biệt các từ chỉ điều kiện như “trong khu phạt đền”, “khi bóng đang trong cuộc”, “trừ khi” và “tùy chọn theo giải đấu”.
3. Sửa bản diễn giải nếu bạn thấy cần làm rõ, rồi chuyển riêng `review_status` của mục đã kiểm tra sang `approved`. Mỗi mục được duyệt độc lập.
4. Lưu tệp, chạy bộ kiểm tra và khởi động lại ứng dụng để chỉ mục được tạo lại từ các mục đã duyệt.

```powershell
conda activate ml_env
python src/validate_data.py data/processed/rules.json
python app.py
```

## Ví dụ đối chiếu nhóm thủ môn giữ bóng

Với `law12-011`, mở khối `corner-kick` và đọc P001–P007 cùng Introduction/P001. Kiểm tra đủ các ý thủ môn ở trong khu phạt đền của mình, kiểm soát bằng bàn tay/cánh tay hơn tám giây, các cách xác định kiểm soát bóng, trọng tài quyết định lúc bắt đầu tính và đếm năm giây cuối, cùng việc đối phương không được tranh chấp khi thủ môn đang kiểm soát bóng bằng tay. Giữ toàn bộ nhóm này khi sửa bản diễn giải.

Ngày 19/11/2026, trợ lý đã đối chiếu đủ các ý trên theo yêu cầu người dùng. Nguyên văn khớp tám đoạn nguồn, gồm một đoạn Introduction và bảy đoạn khoản 12.3. Bản diễn giải giữ đủ điều kiện, thời lượng, các dạng kiểm soát bóng và trách nhiệm đếm của trọng tài. Mục này được chuyển sang `approved` sau khi đối chiếu.

## Phạm vi kiểm tra

Bộ kiểm tra cấu trúc phát hiện trường thiếu, mã trùng, trạng thái sai và phiên bản khác nhau. Đối chiếu tự động câu chữ nguồn kiểm tra việc trích nguyên văn và độ bao phủ các đoạn. Việc người dùng duyệt bản diễn giải được ghi tại `review_status` của từng mục.

Các kiểm tra sau khi duyệt xác nhận bộ tìm kiếm nhận đủ 35 mục và giữ đúng nội dung cùng nguồn. Kết quả chạy thử được ghi trong phần tiếp theo.

## Đối chiếu và duyệt các mục còn lại ngày 19/11/2026

Theo yêu cầu người dùng, trợ lý đã đối chiếu 29 mục còn lại với bản nguồn IFAB 2026/27 và chuyển từng mục đạt kiểm tra sang `approved`. Tổng dữ liệu hiện có 35 mục `approved`, gồm 4 mục Điều 11 và 31 mục Điều 12. Các trạng thái hiện tại được ghi trong bảng trên và trong JSON.

Đã kiểm tra số khoản, URL có anchor, phiên bản và từng đoạn nguyên văn, bao phủ đủ 181 đoạn văn có hiệu lực của bản nguồn Điều 12. Đối chiếu bản diễn giải theo từng nhóm về loại lỗi, người thực hiện, trạng thái bóng, vị trí, hình thức bắt đầu lại, mức kỷ luật và các ngoại lệ liên quan. Các tùy chọn theo giải đấu vẫn được ghi rõ trong nhóm thẻ đỏ của cầu thủ và quan chức đội.

Trong lần duyệt này, đã làm rõ tám mục trước khi duyệt.

- `law12-002` ghi rõ trọng tài đánh giá mức độ hành vi.
- `law12-003` tách các lỗi phạt trực tiếp, giữ ngoại lệ thủ môn gắn với lỗi dùng tay.
- `law12-004` sửa quan hệ điều kiện về tư thế tay. Tư thế ấy vừa không phải hệ quả của chuyển động trong tình huống cụ thể, vừa không thể được biện minh bởi chuyển động đó.
- `law12-016` tách danh sách thẻ vàng và làm rõ ví dụ có hai hành vi phạm lỗi riêng.
- `law12-017` tách các trường hợp phi thể thao và ngoại lệ phạt đền thành từng ý.
- `law12-019` tách các lỗi DOGSO và ba quy định tùy chọn theo giải đấu.
- `law12-023` tách bốn nhóm hành vi thường bị nhắc nhở.
- `law12-027` dùng cụm “hành động thể chất (physical offence)” để giữ nghĩa của nguồn.

Phần nguyên văn, ID, số khoản, nguồn và phiên bản của các mục được duyệt giữ đúng dữ liệu đã đối chiếu. Sáu mục được duyệt từ trước khớp dữ liệu trước lần duyệt này.

### Kiểm tra thực tế sau khi duyệt

`validate_data.py` báo 35 mục hợp lệ, mã thoát 0. Bộ lọc trả đủ 35 mục, ma trận TF-IDF có kích thước `(35, 543)`. Câu trắng và câu ngoài từ vựng trả danh sách rỗng. Kiểm tra bản sao với toàn bộ trạng thái `draft` cho bộ lọc trả danh sách rỗng.

| Khoản kỳ vọng | Câu thử | Mục đứng đầu | Ba mã đầu theo thứ tự | Có mục kỳ vọng trong top 3 |
|---|---|---|---|---|
| 12.1 | Ranh giới phía trên của cánh tay để xác định lỗi dùng tay chơi bóng ở đâu? | `law12-004` | law12-004, law12-005, law12-011 | Đạt |
| 12.2 | Thủ môn bắt bóng trực tiếp từ ném biên của đồng đội có bị phạt không? | `law12-010` | law12-010, law11-003, law12-027 | Đạt |
| 12.3 | Thủ môn giữ bóng quá tám giây thì bị xử phạt thế nào? | `law12-011` | law12-011, law12-009, law12-008 | Đạt |
| 12.4 | Ăn mừng bàn thắng bằng cách cởi áo có bị thẻ vàng không? | `law12-018` | law12-018, law12-019, law12-017 | Đạt |
| 12.5 | Chạm bóng bằng giày đang cầm trong tay thì bắt đầu lại thế nào? | `law12-030` | law12-030, law12-004, law12-010 | Đạt |

Đã đối chiếu nội dung, số khoản, URL và phiên bản của các kết quả với JSON. Thử trực tiếp `app.py` với hai câu hợp lệ liên tiếp, câu trắng, câu ngoài từ vựng, `0` về menu và `0` thoát đều đạt, mã thoát 0.

Đánh giá lại 15 câu Điều 11 trên tập 35 mục đạt Hit@3 = 15/15. Khoản kỳ vọng đứng đầu ở 10/15 câu, tương đương 66.67%. Lần đo trước trên bốn mục Điều 11 có 14/15 câu đúng ở vị trí đầu. Mở rộng dữ liệu đã ảnh hưởng thứ hạng. Đây là kết quả đo trên bộ câu hỏi hiện có, cần tiếp tục đánh giá và cải thiện tìm kiếm ở buổi sau.

## Cập nhật ngày 20/11/2026 — hai mục chờ duyệt lại

Người dùng yêu cầu kiểm tra ba ví dụ trì hoãn ở `law12-016` và tình huống dùng tay ngăn bàn không thành công ở `law12-017`. Cả bốn nội dung đều xuất hiện trong `deletedexplanation` của IFAB 2026/27. Bản văn đọc qua công cụ web có thể hiển thị chữ đã gạch bỏ. Căn cứ thẻ HTML và các ghi chú sửa luật được ghi trong [hồ sơ nguồn](../data/raw/IFAB_LAW12_SOURCE.md).

`law12-016` được bổ sung nguyên văn ghi chú IFAB về việc xử lý trì hoãn, đồng thời diễn giải rõ ba ví dụ đã gạch bỏ và điều kiện trì hoãn quá mức còn hiệu lực. `law12-017` được bổ sung nguyên văn đoạn lợi thế cùng ghi chú sửa luật và diễn giải ngoại lệ khi lợi thế dẫn đến bàn thắng sau nỗ lực dùng tay ngăn bàn không thành công. Phần `original_text` mới của hai mục này có cả nguyên văn khoản và ghi chú `data-explanation` của IFAB trên cùng trang, với xuất xứ ghi trong hồ sơ nguồn.

Hai mục được giữ đúng ID và phiên bản 2026/27, chuyển về `draft` để người dùng đối chiếu. Các mục còn lại có trạng thái như trước lần sửa này. Chương trình kiểm tra báo 35 mục hợp lệ, chỉ mục tìm kiếm nhận 33 mục approved và loại hai mục nháp.

Bộ đánh giá hiện tại đã chuyển sang `expected_ids`. Các kết quả theo số khoản ở phần kiểm tra ngày 19/11 là mốc lịch sử. Xem [hướng dẫn theo ID](RETRIEVAL_EVALUATION_BY_ID.md) và [báo cáo mới](results/by_id/hit_at_3_ids_20261120_review.md).

## Duyệt lại theo yêu cầu tự đối chiếu ngày 20/11/2026

Người dùng giao trợ lý tự đối chiếu hai mục. Đã kiểm tra nguyên văn, ghi chú IFAB và bản diễn giải với nguồn 2026/27, gồm dấu thêm/xóa, điều kiện trì hoãn quá mức và ngoại lệ lợi thế dẫn tới bàn thắng. Nội dung hai mục khớp nguồn và được duyệt lại thành `approved`.

Trong JSON, chỉ hai trường `review_status` của `law12-016`, `law12-017` thay đổi. Kiểm tra dữ liệu đạt 35 mục hợp lệ, toàn bộ là `approved`. Khi thử tìm kiếm, câu hỏi trì hoãn quá mức trả `law12-016` đứng đầu và câu hỏi thẻ vàng phi thể thao kèm ngoại lệ phạt đền trả `law12-017` đứng thứ hai. Mã, khoản, nội dung và URL được đối chiếu với dữ liệu. Lịch sử draft ở phần trước mô tả trạng thái trước lần duyệt lại này.

