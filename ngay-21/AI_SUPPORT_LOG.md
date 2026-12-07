# Nhật ký hỗ trợ AI

| Việc | AI hỗ trợ | Quyết định / kiểm soát của người biên soạn |
|---|---|---|
| Task definition và prompt | Hỗ trợ cấu trúc task, schema và prompt theo đề bài A trong repo. | Đối chiếu tuyến, lịch, mốc ngày và giới hạn với `docs/02-example.md`. |
| Dataset và ground truth | Hỗ trợ tổ chức các ca đánh giá, giải thích ground truth và bổ sung hai ca regression. | Kiểm quy tắc ngày/giờ, tuyến và `missing`. |
| Rubric và Judge | Hỗ trợ diễn đạt tiêu chí 0–2, quality bar và luật Ship/Iterate/Revert. | Giữ grader exact-match cho trường có đáp án xác định; tách critical failure khỏi điểm trung bình. |
| Kết quả v1/v2 | Hỗ trợ xuất bảng kết quả từ phản hồi, điểm và các sai khác so với ground truth đã lưu trong `scripts/ket_qua.py`. | Cả hai bảng dùng cùng 24 ca. Các cột `ok_*` và `case_pass` được tính theo ground truth và rubric. |
| Phân tích lỗi và quyết định | Hỗ trợ tổng hợp lỗi trong kết quả và đối chiếu với quality bar. | Chọn Iterate vì tỷ lệ ca đạt 87.5% thấp hơn ngưỡng 90%. |
