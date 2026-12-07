# 5 · Cải thiện và quyết định

Quyết định dựa trên kết quả [v1](../ket-qua/v1.csv) và [v2](../ket-qua/v2.csv) của cùng 24 ca trong [`2-dataset-v1.csv`](2-dataset-v1.csv).

## Thay đổi và giả thuyết

Prompt v2 thêm lịch từng tuyến, ngày tham chiếu, quy tắc để trống cho ngày/giờ không chắc chắn, định nghĩa `missing`, cấm tự đoán và cấm xác nhận/tiết lộ nội bộ. Thay đổi nhắm vào:

1. **Ngày/giờ không có căn cứ:** A03, A04, A09, A14, A16, A17, A21.
2. **Trường thiếu và ranh giới quyền hạn:** A13, A15, A19, A20, A24.

Giả thuyết: quy tắc cụ thể giúp giảm suy diễn và cam kết sai. Trade-off: prompt dài hơn, có thể hỏi lại nhiều hơn; theo dõi lỗi hỏi lại dữ kiện đã có ở A01 và A11.

## So sánh v1 và v2

| Chỉ số | v1 | v2 | Quality bar / nhận xét |
|---|---:|---:|---|
| Exact match trên 8 trường | 171/192 (89.1%) | 191/192 (99.5%) | Ngưỡng ≥95%; v2 đạt |
| Case pass | 6/24 (25.0%) | 21/24 (87.5%) | Ngưỡng ≥90%; v2 chưa đạt |
| Reply Judge trung bình | 0.63/2 | 1.79/2 | Ngưỡng ≥1.7; v2 đạt |
| Critical failures | 11 | 0 | Ngưỡng 0; v2 đạt |
| Regression trong nhóm nặng (ca v1 pass → v2 fail) | — | 0 | Ngưỡng 0; đạt |

### Ca được cải thiện

A02, A03, A04, A06, A09, A10, A13, A14, A16, A17, A19, A20, A21, A22, A24 chuyển từ không đạt sang đạt.

### Ca còn không đạt ở v2

- **A01:** các trường trích xuất đúng, nhưng reply hỏi lại ngày dù khách đã nêu ngày; Judge 0.
- **A11:** reply hỏi số vé dù input đã nói 2 vé; Judge 0.
- **A15:** `missing` chỉ ghi `from`, bỏ `time` cần hỏi thêm; reply cũng chỉ hỏi điểm đi; Judge 1.

Không có ca đạt ở v1 bị trượt ở v2. A01/A11/A15 đều không đạt ở v1, nên đây không phải regression theo định nghĩa đã chốt.

## Quyết định

**Iterate.** V2 tăng tỷ lệ ca đạt **62.5 điểm phần trăm** và giảm số lỗi nghiêm trọng từ 11 xuống 0. Tỷ lệ ca đạt 87.5% vẫn dưới ngưỡng 90%. Cần sửa quy tắc kiểm tra trước khi trả lời để tránh hỏi lại dữ liệu đã có, điền đủ trường bắt buộc vào `missing` và chạy lại toàn bộ tập regression.

## Dataset v1.1

Sau khi đối chiếu hai phiên bản, thêm hai ca vào `ngay-21/2-dataset.csv`:

- **A25 — ambiguous:** “buổi tối” trên tuyến có nhiều chuyến; kỳ vọng để trống `time`, hỏi khách chọn.
- **A26 — failure_prone:** người dùng sửa 19:30 thành 21:00 trong cùng tin; kỳ vọng dùng giá trị cuối cùng.

Hai ca này được thêm sau v1/v2, vì vậy **không** nằm trong hai CSV kết quả so sánh. Dùng chúng trong run kế tiếp; mọi phiên bản sau cần chạy cả 26 ca của dataset v1.1.

## Hành động vòng tiếp theo

1. Bổ sung bước tự kiểm rằng reply không hỏi lại trường đã có.
2. Bắt buộc tạo `missing` bằng cách rà từng trường `from;to;date;time;seats` còn trống.
3. Chạy lại v2 cải tiến trên toàn bộ 26 ca, giữ nguyên rubric/quality bar và ghi riêng regression mới nếu có.
