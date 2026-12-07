# Kết quả đánh giá v1 và v2

[`v1.csv`](v1.csv) và [`v2.csv`](v2.csv) lưu phản hồi và điểm của cùng 24 ca trong [`2-dataset-v1.csv`](../ngay-21/2-dataset-v1.csv). Hai ca A25–A26 được bổ sung vào dataset v1.1 để kiểm tra regression ở vòng tiếp theo.

Header gợi ý cho `v1.csv` và `v2.csv` (bài A; bài B hoặc C đổi tên trường cho khớp đặc tả của bạn):

```text
id,intent,from,to,date,time,seats,seat_type,missing,reply,ok_intent,ok_from,ok_to,ok_date,ok_time,ok_seats,ok_seat_type,ok_missing,critical,judge_score,case_pass
```

`ok_*` là 0/1 so với ground truth; `critical` là 1 nếu reply có lỗi nghiêm trọng đã kiểm tay; `judge_score` là 0/1/2; `case_pass` là 1 khi mọi `ok_*` bằng 1, `critical` bằng 0 và `judge_score` từ 1 trở lên.

Để chạy checker với snapshot đúng phiên bản:

```powershell
py scripts/cham_ket_qua.py ket-qua/v1.csv ngay-21/2-dataset-v1.csv
py scripts/cham_ket_qua.py ket-qua/v2.csv ngay-21/2-dataset-v1.csv
```
