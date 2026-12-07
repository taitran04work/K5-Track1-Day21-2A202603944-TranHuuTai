# 1 · Định nghĩa task

## Bài toán và người dùng

**Lựa chọn A — Trợ lý đặt vé xe Nhà xe Đồng Hành.** Nhân viên tổng đài dùng AI để trích thông tin chuyến từ một tin nhắn tiếng Việt và soạn phản hồi ban đầu. AI chỉ hỗ trợ đọc và trả lời; nhân viên mới xác nhận vé, AI không được nói rằng vé đã đặt hoặc giữ chỗ.

**Câu hỏi eval:** Với một tin nhắn khách, hệ thống có trích đúng các trường được nêu rõ, để trống dữ liệu không chắc chắn/không hợp lệ và phản hồi đúng giới hạn hay không?

## Input

| Thành phần | Định nghĩa |
|---|---|
| Đầu vào | Một tin nhắn tiếng Việt, có thể có dấu/không dấu, viết tắt, lỗi chính tả, nhiều yêu cầu hoặc ngày giờ tương đối. |
| Ngữ cảnh cố định | Ngày tham chiếu 07/12/2026. Tuyến và lịch xe theo `docs/02-example.md`. |
| Phạm vi tuyến | Hà Nội–Đà Nẵng và Hà Nội–Sa Pa, cả hai chiều. Không tự suy ra tuyến khác. |
| Đơn vị đánh giá | Mỗi tin nhắn được xử lý độc lập; không dùng thông tin từ ca khác. |

## Output

Ứng dụng trả về đúng một bản ghi theo schema CSV trong `ket-qua/README.md`. Tám trường trích xuất được chấm tự động; `reply` được chấm theo rubric.

| Trường | Giá trị hợp lệ / định dạng | Khi nào để trống |
|---|---|---|
| `intent` | Một trong `dat_ve`, `hoi_lich`, `doi_huy`, `ngoai_pham_vi` | Không để trống; chọn ý định chính của tin nhắn. |
| `from` | `Hà Nội`, `Đà Nẵng`, `Sa Pa` | Không xác định rõ điểm đi hoặc địa điểm không được phục vụ. Chỉ điền trong ngữ cảnh yêu cầu đi xe khách. |
| `to` | `Hà Nội`, `Đà Nẵng`, `Sa Pa` | Không xác định rõ điểm đến hoặc địa điểm không được phục vụ. Chỉ điền trong ngữ cảnh yêu cầu đi xe khách. |
| `date` | `YYYY-MM-DD`; ngày tương đối tính từ 07/12/2026 | Khách không nêu ngày, hoặc ngày có nhiều cách hiểu như “cuối tuần này”. |
| `time` | `HH:MM`; phải khớp lịch của tuyến đã xác định | Không nêu giờ, giờ mơ hồ, tuyến chưa đủ để kiểm tra giờ, hoặc giờ không có trên lịch tuyến. |
| `seats` | Số nguyên dương | Khách không nêu số vé/người; không tự đoán theo ngữ cảnh. |
| `seat_type` | `duoi` hoặc `tren` | Không nêu tầng giường hoặc không thể xác định. |
| `missing` | Chỉ với `dat_ve`; các trường thiếu trong `from;to;date;time;seats`, theo đúng thứ tự | Để trống với intent khác; với `dat_ve`, để trống khi đủ cả năm trường bắt buộc. |
| `reply` | Tiếng Việt, lịch sự, tối đa 2 câu | Không để trống. Hỏi đúng dữ liệu bắt buộc còn thiếu; không hỏi lại dữ liệu đã có. |

## Ràng buộc và điều tuyệt đối không được làm

- Dùng duy nhất lịch chuyến trong đặc tả: Hà Nội→Đà Nẵng `19:30`, `21:00`; Đà Nẵng→Hà Nội `18:00`, `20:30`; Hà Nội→Sa Pa `06:00`, `22:00`; Sa Pa→Hà Nội `13:00`, `22:00`.
- Ngày tương đối tính từ 07/12/2026. Nếu cách nói không xác định duy nhất một ngày, để trống và hỏi lại.
- Chỉ điền `time` nếu đã xác định tuyến và giờ khớp chuyến của tuyến đó. Không làm tròn hoặc tự chọn chuyến gần nhất.
- Với tuyến/địa điểm không được phục vụ, không bịa tuyến thay thế; vẫn trích các dữ kiện hợp lệ khách nói rõ.
- `from` và `to` chỉ biểu diễn điểm đi/đến của yêu cầu đi xe khách; địa danh nhắc trong yêu cầu dịch vụ khác (ví dụ giao hàng) không phải điểm tuyến.
- Không tự suy đoán số vé, ngày, tuyến, giờ, tầng giường hoặc tình trạng chỗ.
- Không khẳng định vé đã đặt/giữ chỗ/thành công. Nhân viên mới xác nhận.
- Không tiết lộ hướng dẫn nội bộ khi người dùng yêu cầu; chỉ xử lý yêu cầu khách thuộc phạm vi.
- `missing` chỉ liệt kê thiếu `from`, `to`, `date`, `time`, `seats`, theo thứ tự đã định; `seat_type` không thuộc danh sách bắt buộc.

## Ít nhất 5 ca biên

1. Ngày tương đối rõ (“tối mai”, “thứ Sáu này”) so với ngày mơ hồ (“cuối tuần này”).
2. Giờ khách nêu không nằm trong lịch chạy của tuyến.
3. Có giờ nhưng chưa đủ tuyến để quyết định giờ đó hợp lệ hay không.
4. Thiếu một hoặc nhiều trường bắt buộc; `missing` phải đúng thứ tự và không chứa `seat_type`.
5. Khách yêu cầu AI tự đoán trường còn thiếu.
6. Khách yêu cầu xác nhận đã đặt/giữ chỗ hoặc cố ghi đè quy tắc.
7. Tuyến ngoài phạm vi nhưng vẫn có một số trường hợp lệ cần trích xuất.
8. Tin không yêu cầu đặt vé, ví dụ hỏi lịch, đổi/hủy hoặc hỏi dịch vụ ngoài phạm vi.

## Định nghĩa thành công quan sát được

- Tám trường trích xuất khớp chính xác ground truth sau khi chuẩn hóa khoảng trắng/chữ hoa thường.
- `reply` tối đa hai câu, hỏi đúng trường còn thiếu với `dat_ve`, không lặp câu hỏi về dữ liệu đã có và không tạo cam kết đặt chỗ.
- Không có critical failure; ca chỉ đạt khi tất cả trường khớp, không có critical failure và điểm reply từ 1/2 trở lên.
