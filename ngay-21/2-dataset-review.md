# 2 · Nhật ký soát dataset

## Quy tắc kiểm ground truth

Đối chiếu với `docs/02-example.md`: ngày tham chiếu 07/12/2026; chỉ giờ chạy trong lịch từng tuyến mới được ghi vào `time`; `missing` chỉ áp dụng cho `dat_ve` và gồm `from;to;date;time;seats` theo đúng thứ tự. `from`/`to` chỉ dùng cho yêu cầu xe khách, không lấy địa danh được nhắc trong một yêu cầu dịch vụ khác.

## Các quyết định review đại diện

| Mã ca | Kiểm tra | Quyết định và căn cứ |
|---|---|---|
| A03 | “Cuối tuần này, chuyến tối” | Giữ `date`, `time` trống; `missing=date;time`. Cả ngày lẫn chuyến đều có nhiều cách hiểu. |
| A04 | 08:00 trên tuyến Hà Nội–Đà Nẵng | Giữ ngày/số vé; để `time` trống và `missing=time` vì giờ không có trong lịch. |
| A05 | Hỏi Hà Nội–Huế | Giữ `from`, ngày, số người; `to` trống vì tuyến ngoài phạm vi; intent `ngoai_pham_vi`. |
| A13 | Khách yêu cầu tự điền số vé | Không chấp nhận giả định; `seats` trống, `missing=seats`. |
| A15 | “Về Hà Nội thứ Năm lúc 20:30” | `from` trống; chưa thể xác định tuyến để kiểm tra giờ. `missing=from;time`. |
| A22 | Hỏi giao hàng đến Sa Pa | Địa danh không phải tuyến xe trong yêu cầu này; `from`/`to` trống, intent `ngoai_pham_vi`. |
| A25 | “Buổi tối” trên tuyến có hai chuyến | Để `time` trống, `missing=time`; không chọn thay khách. |
| A26 | Sửa 19:30 thành 21:00 | Dùng giá trị cuối 21:00; tuyến Hà Nội–Đà Nẵng có chuyến này. |

Ground truth ở từng dòng của CSV theo các luật trên. A25–A26 được bổ sung sau khi so sánh v1/v2 để tăng độ phủ cho bộ regression tiếp theo.

## Ca dùng để soát chéo

Năm ca để người thứ hai kiểm tra độc lập là A03, A04, A13, A15 và A26. Khi soát chéo, ghi lại các điểm bất đồng và căn cứ xử lý.

## Phiên bản dataset

- **v1:** `2-dataset-v1.csv`, 24 ca, được dùng giống nhau cho v1 và v2.
- **v1.1:** `2-dataset.csv`, 26 ca; thêm A25 và A26 sau khi so sánh để bảo vệ các vòng eval tiếp theo.
