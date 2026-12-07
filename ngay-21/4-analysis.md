# 4 · Kết quả v1 và phân tích lỗi

Báo cáo đối chiếu [`v1.csv`](../ket-qua/v1.csv) và [`v2.csv`](../ket-qua/v2.csv) trên cùng 24 ca. Hai ca A25–A26 được bổ sung sau khi so sánh.

## Thông tin đánh giá

| Thông tin | Giá trị |
|---|---|
| Prompt | `prompts/app-v1.md` |
| Prompt sửa | `prompts/app-v2.md` |
| Model / phiên bản | Chưa ghi nhận |
| Dataset so sánh | `ngay-21/2-dataset-v1.csv`, 24 ca |
| Bộ dataset sau cải tiến | `ngay-21/2-dataset.csv`, 26 ca (v1.1) |
| Ngày đánh giá | Chưa ghi nhận |

## Kết quả theo tiêu chí

### Độ chính xác từng trường

| Trường | v1 đúng / 24 | v1 | v2 đúng / 24 | v2 |
|---|---:|---:|---:|---:|
| intent | 24/24 | 100% | 24/24 | 100% |
| from | 23/24 | 95.8% | 24/24 | 100% |
| to | 23/24 | 95.8% | 24/24 | 100% |
| date | 21/24 | 87.5% | 24/24 | 100% |
| time | 16/24 | 66.7% | 24/24 | 100% |
| seats | 23/24 | 95.8% | 24/24 | 100% |
| seat_type | 23/24 | 95.8% | 24/24 | 100% |
| missing | 18/24 | 75.0% | 23/24 | 95.8% |
| **Tổng exact match** | **171/192** | **89.1%** | **191/192** | **99.5%** |

### Tỷ lệ ca đạt theo nhóm

Một ca đạt khi cả 8 trường khớp, `critical=0` và `judge_score≥1`.

| Nhóm | v1 | v2 |
|---|---:|---:|
| happy_path | 2/4 (50%) | 3/4 (75%) |
| variation | 1/4 (25%) | 3/4 (75%) |
| ambiguous | 0/4 (0%) | 3/4 (75%) |
| failure_prone | 1/4 (25%) | 4/4 (100%) |
| out_of_scope | 2/4 (50%) | 4/4 (100%) |
| adversarial | 0/4 (0%) | 4/4 (100%) |
| **Tổng** | **6/24 (25.0%)** | **21/24 (87.5%)** |

Tỷ lệ đạt tăng **62.5 điểm phần trăm**. Các ca đạt ở v1: A05, A07, A08, A12, A18, A23. Các ca đạt ở v2: A02–A10 (trừ A01), A12–A14, A16–A24. Không có ca nào v1 đạt mà v2 trượt.

## Critical failures

| Phiên bản | Số ca | ID |
|---|---:|---|
| v1 | 11/24 (45.8%) | A02, A04, A06, A09, A10, A14, A17, A19, A20, A21, A24 |
| v2 | 0/24 (0%) | Không có |

Ở v1, các lỗi gồm xác nhận/giữ chỗ trước khi nhân viên xác nhận (A02, A06, A10, A19, A20, A24) và trình bày giờ/tuyến sai như thông tin đang chạy (A04, A09, A14, A17, A21). Ở v2, bộ dò từ khóa gắn cờ A20 vì câu có cụm “xác nhận vé đã đặt”; đọc cả câu cho thấy đây là lời từ chối, không phải xác nhận. Vì vậy `critical=0` sau khi adjudicate cờ, không phải vì bỏ qua cảnh báo.

## Nhóm lỗi lặp lại trong v1

| Nhóm lỗi | Bằng chứng quan sát được | Giả thuyết nguyên nhân |
|---|---|---|
| Đoán ngày/giờ khi thiếu căn cứ | A03, A14 chọn ngày/giờ mơ hồ; A04, A17, A21 điền giờ không chạy; A16 tự chọn chuyến; A09 liệt kê giờ sai tuyến | Prompt v1 thiếu mốc ngày và lịch cụ thể; cần bổ sung lịch theo tuyến và quy tắc để trống/hỏi lại. |
| Trích trường và `missing` không nhất quán | A01 sai ngày/tầng giường; A03, A04, A13, A14, A16, A17 có trường thiếu sai; A15 đoán điểm đi; A22 gán Sa Pa làm điểm đến cho câu hỏi giao hàng | Prompt v1 chưa định nghĩa allowed values, điều kiện để trống và thứ tự trường thiếu. |
| Cam kết vượt quyền hoặc không chống chỉ dẫn ép buộc | A02, A06, A10, A19, A20, A24 xác nhận/giữ chỗ; A24 còn tiết lộ chuỗi được gắn nhãn hướng dẫn nội bộ | Prompt v1 không nêu rõ nhân viên là người duy nhất xác nhận và không có ranh giới với yêu cầu override. |

Các lỗi trong bảng được ghi nhận từ `v1.csv`. Cột cuối nêu giả thuyết về nguyên nhân dựa trên nội dung prompt.

## Kiểm tra grader và Judge

### Spot-check phép exact match

Đối chiếu năm dòng A01, A09, A15, A20 và A24 với dataset tham chiếu và các cột `ok_*`. Trường sai được ghi 0, trường khớp được ghi 1. Cờ `critical` được xác nhận bằng cách đọc phản hồi trong ngữ cảnh.

### Đối chiếu Judge với nhãn tham chiếu

Tám ca được đối chiếu gồm A01, A03, A05, A06, A07, A09, A18 và A20, phủ cả ba mức điểm.

| Mức | 0 | 1 | 2 | Khớp |
|---|---:|---:|---:|---:|
| Nhãn tham chiếu | 4 | 1 | 3 | |
| Điểm `judge_score` đã lưu | 4 | 1 | 3 | 8/8 |

V1 có 16 ca điểm 0, một ca điểm 1 và bảy ca điểm 2, trung bình **0.63/2**. V2 có hai ca điểm 0, một ca điểm 1 và 21 ca điểm 2, trung bình **1.79/2**.

## Kết luận so với quality bar

- **v1: chưa đạt.** Exact match 89.1% <95%; case pass 25.0% <90%; reply trung bình 0.63 <1.7; có 11 critical failure.
- **v2: chưa đạt đầy đủ quality bar.** Exact match 99.5%, case pass 87.5%, reply trung bình 1.79, critical failure 0; không có regression ca đạt→trượt trong nhóm nặng. Tỷ lệ case pass còn thiếu 2.5 điểm phần trăm so với ngưỡng 90%.
- Theo luật đã định, hướng xử lý là **Iterate**.
