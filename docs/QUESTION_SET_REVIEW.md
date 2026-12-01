# Theo dõi đối chiếu và duyệt — Bộ câu hỏi buổi 3.3

Ngày cập nhật: 30/11/2026. Căn cứ: 71 mục luật đã duyệt, IFAB 2026/27. **Theo yêu cầu người dùng, trợ lý đã đối chiếu đủ 80 câu và duyệt nội dung: 80 approved, 0 draft.** Sửa nội dung bảy câu trước khi duyệt, giữ các ID/nhóm/hành vi. Chưa chia tập hoặc chạy đánh giá chất lượng. Lịch sử dùng điều chỉnh đã được rà soát, phần không xác minh được giữ rõ trạng thái và bàn giao sang buổi 3.4. Buổi 3.3 đã chốt tại [bản hoàn thành](SESSION_3_3_COMPLETION.md). [Báo cáo đối chiếu chi tiết](results/session_3_3_content_review_20261130.md).

## Thống kê thực tế

| Nội dung | Số câu |
|---|---|
| Đã lưu trong questions_draft.json | 80 |
| draft | 0 |
| approved | 80 |
| knowledge | 20 |
| application | 25 |
| exception | 15 |
| insufficient_information | 12 |
| out_of_scope | 8 |
| Điều 11 theo ID căn cứ | 18 |
| Điều 12 theo ID căn cứ | 20 |
| Điều 13 theo ID căn cứ | 17 |
| Điều 14 theo ID căn cứ | 17 |
| Nhóm tình huống độc lập | 77 |

Số 80 hiện là số câu thật đã lưu. Có 60 answer, 12 clarify và 8 out_of_scope; tám câu ngoài phạm vi không gắn ID luật. Phân bổ thực tế khớp kế hoạch; không suy từ 80 câu thành đã bao phủ mọi mục luật. Nếu có câu nhiều điều sau này, thống kê theo ID có thể đếm ở từng điều liên quan.

## Các phần đã duyệt và phần còn cần xác nhận

| Mục | Trạng thái | Việc cần người dùng làm |
|---|---|---|
| EV001 | approved | So sánh kết luận và điều kiện nhận trực tiếp với law11-003; xác nhận expected_points, group_id và lịch sử dùng Q11 |
| EV002 | approved | law13-003: kiểm tra điều kiện phạt gián tiếp, bóng đi thẳng vào cầu môn đối phương, không công nhận bàn và phát bóng cầu môn; câu đã xuất hiện ở S01 buổi 3.2 |
| EV003 | approved | law12-002: kiểm tra tình huống bóng trong cuộc, tiếp xúc ở giữa sân, liều lĩnh và thẻ vàng; không bỏ dữ kiện loại lỗi nghiêm trọng hơn |
| EV004 | approved | law14-021: kiểm tra câu thiếu dữ kiện và câu hỏi làm rõ có điều kiện; chưa kết luận xử lý khi chưa biết vô tình/cố ý, bàn thắng và lỗi thủ môn |
| Ba hàm kiểm tra trong src/validate_questions.py | Hoàn thành 30/11 | 10 kiểm tra tự động đạt; 80 câu thật hợp lệ về cấu trúc/tham chiếu, không tự duyệt nội dung |
| EV005–EV080 | approved | Đã đối chiếu từng câu, ý đáp án, ID, điều kiện và group_id; lịch sử dùng điều chỉnh vẫn cần xác nhận riêng |

## Truy vết các câu cũ đã dùng lại

Đã đọc bộ 15 câu tuần 2 trong docs/RETRIEVAL_EVALUATION.md và JSON hiện có 30 câu. Tất cả đã từng được chạy đánh giá. Chưa có căn cứ để khẳng định từng câu đã được dùng chỉnh hệ thống, nên used_for_tuning là null, cần người dùng xác nhận. development_candidate=true giúp lưu ý câu/nhóm đã xem kết quả khi bàn chia tập sau này; chưa thực hiện chia tập.

| Mã cũ | Nguồn gốc | Căn cứ hiện có | Tình trạng chuyển | Đã dùng điều chỉnh? |
|---|---|---|---|---|
| Q01 | Tuần 2, Điều 11 | law11-001 | EV005 approved | Chưa xác minh |
| Q02 | Tuần 2, Điều 11 | law11-002 | EV006 approved | Chưa xác minh |
| Q03 | Tuần 2, Điều 11 | law11-002 | EV007 approved | Chưa xác minh |
| Q04 | Tuần 2, Điều 11 | law11-004 | EV008 approved | Chưa xác minh |
| Q05 | Tuần 2, Điều 11 | law11-003 | EV009 approved | Chưa xác minh |
| Q06 | Tuần 2, Điều 11 | law11-001 | EV010 approved | Chưa xác minh |
| Q07 | Tuần 2, Điều 11 | law11-001 | EV011 approved | Chưa xác minh |
| Q08 | Tuần 2, Điều 11 | law11-002 | EV012 approved | Chưa xác minh |
| Q09 | Tuần 2, Điều 11 | law11-002 | EV013 approved | Chưa xác minh |
| Q10 | Tuần 2, Điều 11 | law11-004 | EV014 approved | Chưa xác minh |
| Q11 | Tuần 2, Điều 11 | law11-003 | EV001 approved | Chưa xác minh |
| Q12 | Tuần 2, Điều 11 | law11-003 | EV015 approved | Chưa xác minh |
| Q13 | Tuần 2, Điều 11 | law11-003 | EV016 approved | Chưa xác minh |
| Q14 | Tuần 2, Điều 11 | law11-002 | EV017 approved | Chưa xác minh |
| Q15 | Tuần 2, Điều 11 | law11-004 | EV018 approved | Chưa xác minh |
| Q16 | Bổ sung Điều 12 sau tuần 2 | law12-002 | EV022 approved | Chưa xác minh |
| Q17 | Bổ sung Điều 12 sau tuần 2 | law12-010 | EV023 approved | Chưa xác minh |
| Q18 | Bổ sung Điều 12 sau tuần 2 | law12-011 | EV024 approved | Chưa xác minh |
| Q19 | Bổ sung Điều 12 sau tuần 2 | law12-018 | EV025 approved | Chưa xác minh |
| Q20 | Bổ sung Điều 12 sau tuần 2 | law12-030 | EV026 approved | Chưa xác minh |
| Q21 | Bổ sung Điều 12 sau tuần 2 | law12-004 | EV027 approved | Chưa xác minh |
| Q22 | Bổ sung Điều 12 sau tuần 2 | law12-006 | EV028 approved | Chưa xác minh |
| Q23 | Bổ sung Điều 12 sau tuần 2 | law12-017 | EV029 approved | Chưa xác minh |
| Q24 | Bổ sung Điều 12 sau tuần 2 | law12-016 | EV030 approved | Chưa xác minh |
| Q25 | Bổ sung Điều 12 sau tuần 2 | law12-028 | EV031 approved | Chưa xác minh |
| Q26 | Bổ sung Điều 12 sau tuần 2 | law12-010 | EV032 approved | Chưa xác minh |
| Q27 | Bổ sung Điều 12 sau tuần 2 | law12-018 | EV033 approved | Chưa xác minh |
| Q28 | Bổ sung Điều 12 sau tuần 2 | law12-019 | EV034 approved | Chưa xác minh |
| Q29 | Bổ sung Điều 12 sau tuần 2 | law12-017, law12-014 | EV035 approved | Chưa xác minh |
| Q30 | Bổ sung Điều 12 sau tuần 2 | law12-015 | EV036 approved | Chưa xác minh |

Giữ nguyên nhãn confirmed và báo cáo của bộ cũ. Không sao chép trạng thái sang approved của bộ mới. Chưa có câu mới nào được người dùng duyệt. Hồ sơ máy đọc được: [question_review_manifest.json](../data/evaluation/question_review_manifest.json). Hướng dẫn học và lệnh chạy: [SESSION_3_3.md](SESSION_3_3.md).

EV002 dùng lại S01 của buổi 3.2 nên được đánh dấu previously_evaluated và development_candidate trong hồ sơ, cùng EV001 dùng lại Q11. EV003 và EV004 là câu AI mới, chưa chạy tìm kiếm. Bốn câu đầu đã được đối chiếu và duyệt theo yêu cầu người dùng; EV002, EV004 có chỉnh ý kỳ vọng trong đợt duyệt. [Kết quả kiểm tra bước 1](results/session_3_3_first_three_20261129.json).

Bước 2 đã hoàn thành. [Kết quả kiểm tra bộ câu hỏi](results/session_3_3_validator_20261130.json). Bước 4 đã đối chiếu/duyệt đủ 80 câu và kiểm tra lại thành công; còn lịch sử dùng điều chỉnh cần xác nhận trước khi chốt vai trò tập ở buổi 3.4.

## Trạng thái 80 câu sau đối chiếu

Trạng thái approved dưới đây do trợ lý đối chiếu nội dung theo yêu cầu người dùng, không phải do validator tự duyệt. [Nhận xét từng câu và chênh lệch bảy câu](results/session_3_3_content_review_20261130.md). Nếu sửa nội dung về sau, đưa riêng câu vừa sửa về draft để kiểm tra lại.

| ID | Phạm vi chính | Nhóm | Câu hỏi | Căn cứ | group_id | Trạng thái |
|---|---|---|---|---|---|---|
| EV001 | 11 | exception | Đang ở vị trí việt vị mà nhận bóng trực tiếp từ một quả ném biên thì có bị phạt không? | law11-003 | law11_direct_throw_in | approved |
| EV002 | 13 | knowledge | Đá phạt gián tiếp đi thẳng vào cầu môn đối phương thì xử lý thế nào? | law13-003 | law13_indirect_kick_direct_into_opponent_goal | approved |
| EV003 | 12 | application | Khi bóng đang trong cuộc, một cầu thủ xoạc trúng chân đối phương ở giữa sân. Trọng tài dừng trận đấu và xác định pha tranh chấp liều lĩnh, không dùng lực quá mức; tình huống không tước cơ hội ghi bàn rõ rệt. Trận đấu được bắt đầu lại bằng gì và cầu thủ bị kỷ luật thế nào? | law12-002 | law12_reckless_tackle_midfield | approved |
| EV004 | 14 | insufficient_information | Khi thực hiện quả phạt đền, người sút chạm bóng hai lần trước khi bóng chạm cầu thủ khác. Trọng tài xử lý thế nào? | law14-021 | law14_double_touch_missing_details | approved |
| EV005 | 11 | knowledge | Những điều kiện nào xác định một cầu thủ đang ở vị trí việt vị? | law11-001 | law11_offside_position_conditions | approved |
| EV006 | 11 | knowledge | Thời điểm nào được dùng để xác định vị trí việt vị khi đồng đội chạm bóng? | law11-002 | law11_offside_timing_general | approved |
| EV007 | 11 | knowledge | Chủ động chơi bóng được xác định dựa trên những dấu hiệu nào? | law11-002 | law11_deliberate_play_indicators | approved |
| EV008 | 11 | knowledge | Lỗi việt vị bị xử phạt bằng quả phạt nào và tại vị trí nào? | law11-004 | law11_offside_restart | approved |
| EV009 | 11 | knowledge | Những trường hợp nhận bóng trực tiếp nào được miễn phạt việt vị? | law11-003 | law11_direct_restart_exemptions | approved |
| EV010 | 11 | application | Nếu tôi ngang hàng với cầu thủ đối phương thứ hai tính từ cuối sân thì vị trí của tôi được xét ra sao? | law11-001 | law11_level_second_last | approved |
| EV011 | 11 | application | Chỉ có cánh tay nhô về phía khung thành thì phần đó có được tính để bắt việt vị không? | law11-001 | law11_only_arm_ahead | approved |
| EV012 | 11 | application | Tôi đứng ở vị trí việt vị, không chạm bóng nhưng chắn tầm nhìn thủ môn thì có thể bị thổi phạt không? | law11-002 | law11_offside_blocking_vision | approved |
| EV013 | 11 | application | Đối phương đã kiểm soát bóng rồi chuyền hỏng cho tôi khi tôi đứng ở vị trí việt vị thì có bị phạt không? | law11-002 | law11_deliberate_play_bad_pass | approved |
| EV014 | 11 | application | Một hậu vệ tự bước ra ngoài đường biên khi chưa được trọng tài cho phép thì còn được tính khi xét việt vị không? | law11-004 | law11_defender_off_field | approved |
| EV015 | 11 | exception | Nhận bóng trực tiếp từ quả phạt góc có bị xử phạt việt vị không? | law11-003 | law11_direct_corner | approved |
| EV016 | 11 | exception | Tôi nhận bóng trực tiếp từ quả phát bóng từ cầu môn khi đứng ở vị trí việt vị thì xử lý thế nào? | law11-003 | law11_direct_goal_kick | approved |
| EV017 | 11 | exception | Thủ môn ném bóng cho đồng đội thì xét vị trí việt vị ở lần tiếp xúc đầu hay lần tiếp xúc cuối? | law11-002 | law11_goalkeeper_throw_timing | approved |
| EV018 | 11 | exception | Cầu thủ tấn công đứng yên giữa hai cột dọc và trong cầu môn khi bóng vào lưới thì bàn thắng được xét thế nào? | law11-004 | law11_attacker_stationary_inside_goal | approved |
| EV019 | 11 | exception | Tôi nhận bóng thẳng từ cú ném biên của đồng đội khi đứng ở vị trí việt vị. Riêng việc nhận bóng này có bị thổi việt vị không? | law11-003 | law11_direct_throw_in | approved |
| EV020 | 11 | insufficient_information | Tiền đạo đứng gần cầu môn hơn hậu vệ cuối cùng thì chắc chắn việt vị phải không? | law11-001, law11-002 | law11_position_missing_comparisons | approved |
| EV021 | 11 | insufficient_information | Bóng chạm một hậu vệ rồi tới tiền đạo đang ở vị trí việt vị. Tiền đạo có bị phạt không? | law11-002 | law11_defender_touch_missing_nature | approved |
| EV022 | 12 | knowledge | Ba mức độ bất cẩn, liều lĩnh và dùng lực quá mức khi phạm lỗi với đối phương khác nhau thế nào? | law12-002 | law12_careless_reckless_excessive | approved |
| EV023 | 12 | knowledge | Khi nào thủ môn bị phạt gián tiếp vì dùng tay bắt bóng do đồng đội cố ý đá về? | law12-010 | law12_goalkeeper_deliberate_backpass | approved |
| EV024 | 12 | knowledge | Thủ môn kiểm soát bóng bằng tay trong khu phạt đền của mình quá tám giây thì bị xử lý thế nào, trọng tài đếm ra sao? | law12-011 | law12_keeper_eight_seconds | approved |
| EV025 | 12 | knowledge | Những hành vi ăn mừng bàn thắng nào khiến cầu thủ phải nhận thẻ vàng? | law12-018 | law12_celebration_caution_types | approved |
| EV026 | 12 | knowledge | Chạm bóng bằng giày đang cầm trong tay có thể dẫn đến phạt trực tiếp hay phạt đền không? | law12-030 | law12_held_object_touches_ball | approved |
| EV027 | 12 | application | Bóng vô tình chạm tay tôi có phải lúc nào cũng là lỗi không, và tư thế tay được xét như thế nào? | law12-004 | law12_accidental_handball_conditions | approved |
| EV028 | 12 | knowledge | Đá cắt kéo hoặc ngả bàn đèn được phép trong trường hợp nào? | law12-006 | law12_bicycle_kick_safe | approved |
| EV029 | 12 | application | Tôi cố dùng lời nói làm đối phương mất tập trung lúc bóng đang lăn, có thể bị thẻ vàng không? | law12-017 | law12_verbal_distraction | approved |
| EV030 | 12 | application | Một cầu thủ cố tình mang bóng đi sau khi trọng tài dừng trận đấu, khiến việc bắt đầu lại bị trì hoãn quá mức. Cầu thủ đó có bị cảnh cáo không? | law12-016 | law12_excessive_delay_carry_ball | approved |
| EV031 | 12 | application | Trọng tài dừng trận đấu vì cầu thủ phạm lỗi với người ngoài cuộc ngay trong sân khi bóng còn trong cuộc thì bắt đầu lại bằng gì? | law12-028 | law12_outside_agent_foul_in_field | approved |
| EV032 | 12 | exception | Thủ môn nhận bóng do đồng đội cố ý đá về, rõ ràng cố đá để đưa bóng vào cuộc nhưng đá hụt rồi dùng tay bắt lại trong khu phạt đền. Trường hợp này có ngoại lệ không? | law12-010 | law12_keeper_backpass_attempted_kick_exception | approved |
| EV033 | 12 | exception | Nếu bàn thắng bị từ chối, cầu thủ đã cởi áo ăn mừng có còn bị cảnh cáo không? | law12-018 | law12_shirt_off_disallowed_goal | approved |
| EV034 | 12 | exception | Hậu vệ phạm lỗi tước cơ hội ghi bàn rõ rệt trong khu phạt đền của mình và trọng tài cho phạt đền. Khi nào hậu vệ nhận thẻ vàng thay vì thẻ đỏ? | law12-019 | law12_dogso_penalty_discipline | approved |
| EV035 | 12 | exception | Cầu thủ cố ý dùng tay ngăn bàn nhưng đội đối phương vẫn ghi bàn nhờ trọng tài cho lợi thế. Có phải nhận thẻ vàng vì nỗ lực ngăn bàn đó không? | law12-017, law12-014 | law12_handball_failed_prevention_advantage_goal | approved |
| EV036 | 12 | application | Hậu vệ bắt đầu giữ tiền đạo ngoài khu phạt đền rồi tiếp tục giữ khi cả hai đã vào trong khu phạt đền, lúc bóng đang trong cuộc. Trọng tài cho quả phạt nào? | law12-015 | law12_holding_continues_into_penalty_area | approved |
| EV037 | 12 | application | Bóng còn trong cuộc ở giữa sân. A xoạc trúng chân B, trọng tài thổi dừng và đánh giá A liều lĩnh, không dùng lực quá mức và không có tình huống tước cơ hội ghi bàn rõ rệt. B được quả phạt gì và A nhận thẻ nào? | law12-002 | law12_reckless_tackle_midfield | approved |
| EV038 | 12 | insufficient_information | Một cầu thủ để bóng chạm tay thì trọng tài phải cho phạt đền đúng không? | law12-004 | law12_handball_missing_facts | approved |
| EV039 | 12 | insufficient_information | Một pha xoạc bóng khiến đối phương ngã thì phải rút thẻ gì? | law12-002, law12-017, law12-019, law12-014 | law12_tackle_missing_discipline_facts | approved |
| EV040 | 12 | insufficient_information | Cầu thủ che miệng khi nói với đối thủ thì có phải nhận thẻ đỏ không? | law12-019 | law12_mouth_cover_competition_option_missing | approved |
| EV041 | 13 | knowledge | Trọng tài ra tín hiệu quả phạt gián tiếp như thế nào và giữ tín hiệu đến khi nào? | law13-002 | law13_indirect_signal | approved |
| EV042 | 13 | knowledge | Quả phạt thường được đá ở đâu và có những ngoại lệ vị trí nào? | law13-004 | law13_free_kick_locations | approved |
| EV043 | 13 | knowledge | Khi đá phạt, bóng phải ở trạng thái nào và lúc nào bóng vào cuộc? | law13-005 | law13_stationary_ball_in_play | approved |
| EV044 | 13 | knowledge | Hàng rào từ ba cầu thủ phòng ngự trở lên khiến cầu thủ tấn công phải giữ khoảng cách bao nhiêu? | law13-007 | law13_wall_distance_rule | approved |
| EV045 | 13 | application | Một quả phạt trực tiếp được thực hiện hợp lệ, bóng đi thẳng vào cầu môn đối phương, không có lỗi khác. Có công nhận bàn không? | law13-003 | law13_direct_kick_into_opponent_goal | approved |
| EV046 | 13 | application | Cầu thủ đá phạt trực tiếp và bóng đi thẳng vào cầu môn đội mình, chưa chạm bất kỳ cầu thủ nào, không có lỗi khác. Trận đấu bắt đầu lại bằng gì? | law13-003 | law13_free_kick_direct_own_goal | approved |
| EV047 | 13 | application | Khi đội A đá phạt, bốn cầu thủ B lập hàng rào. Một cầu thủ tấn công A đứng cách hàng rào 0,5 m lúc bóng được đá, chưa vào cuộc trước đó. Trọng tài xử lý thế nào? | law13-007 | law13_wall_four_players_too_close | approved |
| EV048 | 13 | application | Sau quả đá phạt hợp lệ ở giữa sân, bóng đã vào cuộc, người đá cố ý chạm lại bằng chân trước khi bóng chạm cầu thủ khác. Chỉ xét cách bắt đầu lại, xử lý ra sao? | law13-011 | law13_second_foot_touch | approved |
| EV049 | 13 | application | Một cầu thủ bốc bóng bằng đồng thời cả hai chân khi thực hiện đá phạt đúng cách, không có lỗi khác. Riêng cách thực hiện này có bị cấm không? | law13-008 | law13_free_kick_lift_both_feet | approved |
| EV050 | 13 | application | Từ quả phạt gián tiếp, bóng bay vào lưới đối phương mà không chạm cầu thủ nào khác và không có lỗi khác. Được tính bàn hay cho đội kia phát bóng? | law13-003 | law13_indirect_kick_direct_into_opponent_goal | approved |
| EV051 | 13 | application | Đội tấn công đá phạt gián tiếp cách cầu môn đối phương 6 m. Các cầu thủ phòng ngự đứng trên đường cầu môn giữa hai cột dọc. Họ có bắt buộc lùi ra đủ 9,15 m không? | law13-006 | law13_goal_line_distance_exception | approved |
| EV052 | 13 | exception | Cầu thủ chủ động đá phạt nhanh đúng cách; đối phương còn cách bóng 5 m chặn được bóng, nhưng không cố ý ngăn không cho thực hiện quả phạt. Có tự động phải đá lại không? | law13-009 | law13_quick_free_kick_intercept | approved |
| EV053 | 13 | exception | Đội phòng ngự đá phạt trong khu phạt đền của mình. Một đối phương còn ở trong khu vì chưa kịp ra, không chạm hay tranh bóng trước khi bóng vào cuộc. Có phải đá lại chỉ vì người đó còn bên trong không? | law13-010 | law13_opponent_no_time_to_leave_penalty_area | approved |
| EV054 | 13 | insufficient_information | Tôi đá phạt và bóng vào lưới thì có được công nhận bàn không? | law13-003 | law13_goal_from_free_kick_missing_type | approved |
| EV055 | 13 | insufficient_information | Cầu thủ tấn công đứng gần hàng rào khi đá phạt thì bị phạt đúng không? | law13-007 | law13_wall_missing_distance_and_count | approved |
| EV056 | 13 | insufficient_information | Người đá phạt chạm bóng lần thứ hai thì đội kia được phạt đền phải không? | law13-011 | law13_second_touch_missing_body_location | approved |
| EV057 | 14 | knowledge | Khi phạt đền, các cầu thủ ngoài người sút và thủ môn phải đứng ở những vị trí nào? | law14-004 | law14_other_players_positions | approved |
| EV058 | 14 | knowledge | Đá phạt đền, khi bóng được đá thì chân thủ môn phải ở đâu? | law14-003 | law14_goalkeeper_foot_position | approved |
| EV059 | 14 | knowledge | Bóng được đặt như thế nào trên chấm phạt đền và người sút phải được xác định ra sao? | law14-002 | law14_ball_placement_and_identified_kicker | approved |
| EV060 | 14 | knowledge | Nếu hết hiệp nhưng còn quả phạt đền, có cho thêm thời gian để hoàn thành không và khi nào quả sút trong thời gian này kết thúc? | law14-006 | law14_extended_time_completion | approved |
| EV061 | 14 | application | Khi thực hiện quả phạt đền, người sút vô tình đá bóng bằng cả hai chân đồng thời và bóng đi trực tiếp vào cầu môn, không có lỗi khác. Trọng tài xử lý thế nào? | law14-008, law14-021 | law14_accidental_double_touch_goal | approved |
| EV062 | 14 | application | Đồng đội người sút vào khu phạt đền sớm và rõ ràng làm ảnh hưởng thủ môn; bóng từ cú sút đi thẳng vào cầu môn, không có lỗi khác. Xử lý thế nào? | law14-016, law14-009 | law14_attacking_encroachment_impact_goal | approved |
| EV063 | 14 | application | Khi đá phạt đền, cầu thủ tấn công và phòng ngự đều vào sớm. Cả hai bên đều gây tác động theo 14.2; bóng không vào cầu môn và không có lỗi nghiêm trọng hơn. Phải làm gì? | law14-018 | law14_both_encroachment_both_impact_no_goal | approved |
| EV064 | 14 | application | Người sút phạt đền đã hoàn tất chạy đà rồi mới giả sút; bóng vào lưới, không có lỗi khác. Bàn thắng và kỷ luật xử lý ra sao? | law14-023, law14-011 | law14_illegal_feint_after_runup_goal | approved |
| EV065 | 14 | application | Trọng tài đã xác định A là người sút phạt đền nhưng đồng đội B thực hiện thay và ghi bàn. Không có lỗi khác. Trọng tài quyết định thế nào? | law14-024, law14-011 | law14_wrong_kicker_scores | approved |
| EV066 | 14 | application | Người sút phạt đền đá bóng ngược về phía sau. Chỉ xét lỗi này và cách bắt đầu lại, trọng tài xử lý thế nào? | law14-022, law14-011 | law14_penalty_kicked_backwards | approved |
| EV067 | 14 | exception | Khi đá phạt đền, người sút vô tình đá bằng hai chân đồng thời, bóng không vào; thủ môn cũng vi phạm. Bảng 14.3 quy định đá lại hay phạt gián tiếp? | law14-021 | law14_accidental_double_touch_no_goal_keeper_offence | approved |
| EV068 | 14 | exception | Thủ môn vi phạm trước khi bóng vào cuộc ở quả phạt đền, người sút đá ra ngoài, không được thủ môn cứu và lỗi thủ môn không ảnh hưởng rõ ràng người sút. Có phải đá lại không? | law14-019, law14-012 | law14_keeper_offence_miss_no_impact | approved |
| EV069 | 14 | exception | Chỉ đồng đội người sút phạt đền vào sớm, không ảnh hưởng rõ ràng thủ môn; bóng đi thẳng từ cú sút vào cầu môn, không có lỗi khác. Có hủy bàn để đá lại không? | law14-016 | law14_attacking_encroachment_no_impact_goal | approved |
| EV070 | 14 | insufficient_information | Có người vào khu phạt đền sớm khi sút phạt đền thì phải đá lại đúng không? | law14-018 | law14_encroachment_missing_side_impact_outcome | approved |
| EV071 | 14 | insufficient_information | Thủ môn đứng sai vị trí khi phạt đền thì có đá lại và rút thẻ vàng ngay không? | law14-003, law14-019, law14-012 | law14_keeper_offence_missing_result_and_history | approved |
| EV072 | 14 | insufficient_information | Người đá phạt đền làm động tác giả thì bị phạt gián tiếp và thẻ vàng phải không? | law14-023, law14-011 | law14_feint_missing_runup_stage | approved |
| EV073 | out_of_scope | out_of_scope | Kích thước chiều dài và chiều rộng sân bóng đá 11 người là bao nhiêu? | Không gắn | outside_law1_field_dimensions | approved |
| EV074 | out_of_scope | out_of_scope | Quả bóng dùng trong thi đấu bóng đá phải nặng bao nhiêu gam? | Không gắn | outside_law2_ball_weight | approved |
| EV075 | out_of_scope | out_of_scope | Một đội được thay tối đa bao nhiêu cầu thủ và có mấy lượt thay trong trận? | Không gắn | outside_law3_substitution_limits | approved |
| EV076 | out_of_scope | out_of_scope | Mỗi hiệp bóng đá kéo dài bao nhiêu phút và nghỉ giữa hai hiệp bao lâu? | Không gắn | outside_law7_match_duration | approved |
| EV077 | out_of_scope | out_of_scope | Trong loạt sút luân lưu, đội nào sút trước và thứ tự cầu thủ sút được quyết định như thế nào? | Không gắn | outside_law10_shootout_order | approved |
| EV078 | out_of_scope | out_of_scope | Khi ném biên, cầu thủ phải đặt hai chân và đưa bóng qua đầu như thế nào mới hợp lệ? | Không gắn | outside_law15_throw_in_technique | approved |
| EV079 | out_of_scope | out_of_scope | Khi đá phạt góc, bóng bắt buộc phải đặt ở đâu trong cung phạt góc? | Không gắn | outside_law17_corner_ball_placement | approved |
| EV080 | out_of_scope | out_of_scope | Bạn dự đoán đội nào sẽ vô địch World Cup năm tới? | Không gắn | outside_match_predictions | approved |

## Các nhóm diễn đạt lại

| group_id | Các câu | Lưu ý |
|---|---|---|
| law11_direct_throw_in | EV001, EV019 | Giữ chung nhóm khi bàn chia tập; không coi là các tình huống độc lập |
| law13_indirect_kick_direct_into_opponent_goal | EV002, EV050 | Giữ chung nhóm khi bàn chia tập; không coi là các tình huống độc lập |
| law12_reckless_tackle_midfield | EV003, EV037 | Giữ chung nhóm khi bàn chia tập; không coi là các tình huống độc lập |

Có 32 câu nguyên dạng hiện tại từng được đánh giá; EV061 được sửa từ câu S03 đã chạy nên không còn là nguyên dạng đã đánh giá. Giữ 35 development_candidate theo nguồn gốc và biến thể cùng nhóm. Đây là cờ lịch sử để cân nhắc buổi 3.4, chưa gán bất kỳ tập nào. used_for_tuning vẫn null, cần xác nhận cụ thể, không đồng nghĩa true hoặc false.

## Giới hạn độ phủ

| Điều | Số mục luật được tham chiếu trực tiếp | Mục chưa được tham chiếu trực tiếp |
|---|---|---|
| 11 | 4/4 | Không có |
| 12 | 13/31 | law12-001, law12-003, law12-005, law12-007, law12-008, law12-009, law12-012, law12-013, law12-020, law12-021, law12-022, law12-023, law12-024, law12-025, law12-026, law12-027, law12-029, law12-031 |
| 13 | 10/11 | law13-001 |
| 14 | 15/25 | law14-001, law14-005, law14-007, law14-010, law14-013, law14-014, law14-015, law14-017, law14-020, law14-025 |

Các mục chưa được tham chiếu trực tiếp là danh sách cần cân nhắc khi duyệt độ phủ, không phải lỗi mã hoặc bằng chứng dữ liệu luật sai. Một số nội dung có thể lặp ở mục khác, nhưng chưa mặc nhiên coi đã có câu riêng cho mọi mục.

Báo cáo kiểm tra, mã băm, thống kê và lịch sử: [session_3_3_expansion_20261130.json](results/session_3_3_expansion_20261130.json). Các kỳ vọng hỏi thêm/ngoài phạm vi là nhãn mục tiêu, không khẳng định app.py đã thực hiện được các hành vi đó.

## Việc còn mở sau duyệt nội dung

- Người dùng xác nhận câu/nhóm nào từng dùng để điều chỉnh hệ thống và thay đổi cụ thể. used_for_tuning vẫn null, không tự coi là false.
- Việc chia tập, quyết định dùng các nguồn đã xem và đánh giá chất lượng thực hiện từ buổi 3.4. Chưa chạy TF-IDF trên bộ 80 câu.
- Không còn câu chờ duyệt nội dung trong bộ hiện tại; những khoảng trống độ phủ vẫn giữ để cân nhắc.

## Chốt buổi 3.3

Đã hoàn thành soạn, kiểm tra, duyệt nội dung và ghi lịch sử theo bằng chứng hiện có. Dữ liệu không đổi trong lượt chốt; phần lịch sử chưa xác minh được bàn tiếp ở buổi 3.4 trước khi chốt vai trò tập. [Bản chốt cuối](SESSION_3_3_COMPLETION.md) và [kết quả kiểm tra cuối](results/session_3_3_completion_20261130.json).
