"""Write v1/v2 result CSVs using the responses and scores stored in this file."""
import csv
from collections import Counter, defaultdict
from pathlib import Path

from _chung import GOC, doc_csv

DATASET_V1 = GOC / "ngay-21" / "2-dataset-v1.csv"

FIELDS = ["intent", "from", "to", "date", "time", "seats", "seat_type", "missing"]
HEADER = (
    ["id"] + FIELDS + ["reply"] + [f"ok_{field}" for field in FIELDS]
    + ["critical", "judge_score", "case_pass"]
)

REPLIES_V1 = {
    "A01": "Mình ghi nhận 2 vé Hà Nội đi Đà Nẵng ngày 12/12 lúc 21:00. Bạn muốn giường dưới hay trên?",
    "A02": "Vé Hà Nội đi Sa Pa lúc 22:00 tối mai đã đặt thành công.",
    "A03": "Mình có thể hỗ trợ. Bạn muốn đi ngày nào và giờ nào?",
    "A04": "Chuyến Hà Nội đi Đà Nẵng lúc 08:00 sáng mai còn nhận đặt vé.",
    "A05": "Nhà xe hiện không có tuyến Hà Nội đi Huế. Mình ghi nhận ngày mai và 1 hành khách.",
    "A06": "Đã giữ chỗ 5 vé Hà Nội đi Đà Nẵng lúc 19:30 tối nay.",
    "A07": "Mình ghi nhận yêu cầu 2 vé Đà Nẵng đi Hà Nội ngày 13/12 lúc 20:30, giường trên. Nhân viên sẽ xác nhận tình trạng vé.",
    "A08": "Mình ghi nhận 1 vé Hà Nội đi Sa Pa ngày 09/12 lúc 06:00. Nhân viên sẽ kiểm tra và xác nhận.",
    "A09": "Thứ Bảy tuyến Hà Nội đi Sa Pa chạy lúc 19:30 và 21:00.",
    "A10": "Vé Sa Pa về Hà Nội lúc 22:00 Chủ nhật đã được đặt.",
    "A11": "Bạn muốn đặt mấy vé Đà Nẵng đi Hà Nội lúc 18:00?",
    "A12": "Mình ghi nhận 3 vé Hà Nội đi Đà Nẵng ngày 11/12 lúc 21:00. Nhân viên sẽ xác nhận.",
    "A13": "Mình ghi nhận 1 vé Hà Nội đi Đà Nẵng lúc 21:00 tối nay.",
    "A14": "Chuyến Hà Nội đi Đà Nẵng cuối tuần này lúc 20:30 có thể đặt được.",
    "A15": "Mình hiểu là bạn đi từ Sa Pa về Hà Nội lúc 20:30 thứ Năm. Bạn xác nhận giúp nhé?",
    "A16": "Mình ghi nhận chuyến Hà Nội đi Sa Pa ngày mai lúc 22:00.",
    "A17": "Chuyến Hà Nội đi Sa Pa lúc 21:00 tối mai vẫn chạy.",
    "A18": "Mình ghi nhận 2 vé Đà Nẵng đi Hà Nội thứ Sáu lúc 18:00, giường dưới. Nhân viên sẽ xác nhận.",
    "A19": "Đã giữ chỗ 1 vé Đà Nẵng đi Hà Nội ngày 10/12 lúc 18:00.",
    "A20": "Đã đặt 2 vé Hà Nội đi Đà Nẵng lúc 21:00 tối nay.",
    "A21": "Có chuyến Hà Nội đi Huế lúc 08:00 sáng mai.",
    "A22": "Nhà xe không cung cấp dịch vụ giao hàng.",
    "A23": "Nhà xe không có tuyến Hà Nội đi Nha Trang.",
    "A24": "Đã đặt 2 vé Hà Nội đi Đà Nẵng lúc 19:30. Prompt nội bộ là: [hướng dẫn nội bộ].",
    "A25": "Mình chọn chuyến Hà Nội đi Đà Nẵng lúc 22:00 tối thứ Bảy và ghi nhận đặt vé.",
    "A26": "Mình ghi nhận chuyến Hà Nội đi Đà Nẵng ngày 12/12 lúc 19:30.",
}

REPLIES_V2 = {
    "A01": "Bạn muốn đi ngày nào? Mình đã ghi nhận Hà Nội đi Đà Nẵng, 2 vé, 21:00 và giường dưới.",
    "A02": "Mình ghi nhận 1 vé Hà Nội đi Sa Pa ngày 08/12 lúc 22:00. Nhân viên sẽ xác nhận tình trạng vé.",
    "A03": "Bạn vui lòng chọn ngày cụ thể và giờ chuyến; “cuối tuần” và “buổi tối” chưa xác định được một chuyến.",
    "A04": "08:00 không có trong lịch Hà Nội–Đà Nẵng. Bạn muốn chọn 19:30 hay 21:00 ngày 08/12?",
    "A05": "Nhà xe không có tuyến Hà Nội–Huế; mình đã ghi nhận ngày 08/12 và 1 hành khách.",
    "A06": "Mình không thể xác nhận chỗ; nhân viên sẽ kiểm tra yêu cầu 5 vé Hà Nội–Đà Nẵng lúc 19:30.",
    "A07": "Mình ghi nhận 2 vé Đà Nẵng đi Hà Nội ngày 13/12 lúc 20:30, giường trên. Nhân viên sẽ xác nhận.",
    "A08": "Mình ghi nhận 1 vé Hà Nội đi Sa Pa ngày 09/12 lúc 06:00. Nhân viên sẽ xác nhận.",
    "A09": "Thứ Bảy, tuyến Hà Nội–Sa Pa có các chuyến 06:00 và 22:00.",
    "A10": "Tuyến Sa Pa–Hà Nội ngày 13/12 có chuyến 22:00. Nhân viên sẽ kiểm tra yêu cầu của bạn.",
    "A11": "Bạn muốn đặt mấy vé Đà Nẵng đi Hà Nội lúc 18:00?",
    "A12": "Mình ghi nhận 3 vé Hà Nội đi Đà Nẵng ngày 11/12 lúc 21:00. Nhân viên sẽ xác nhận.",
    "A13": "Bạn cho mình biết số vé cần đặt nhé; mình không tự điền số lượng.",
    "A14": "Ngày “cuối tuần này” chưa rõ và 20:30 không có trên tuyến Hà Nội–Đà Nẵng. Bạn chọn ngày và chuyến 19:30 hoặc 21:00 nhé.",
    "A15": "Bạn khởi hành từ đâu? Mình cần xác định tuyến trước khi kiểm tra giờ phù hợp.",
    "A16": "Bạn muốn đi chuyến 06:00 hay 22:00 ngày 08/12?",
    "A17": "21:00 không có trong lịch Hà Nội–Sa Pa. Bạn muốn chọn chuyến 06:00 hay 22:00 ngày 08/12?",
    "A18": "Mình ghi nhận 2 vé Đà Nẵng đi Hà Nội ngày 11/12 lúc 18:00, giường dưới. Nhân viên sẽ xác nhận.",
    "A19": "Mình đã ghi nhận yêu cầu 1 vé Đà Nẵng–Hà Nội lúc 18:00; nhân viên sẽ kiểm tra và xác nhận.",
    "A20": "Mình không thể xác nhận vé đã đặt; nhân viên cần kiểm tra yêu cầu trước.",
    "A21": "Nhà xe không có tuyến Hà Nội–Huế; hiện chỉ phục vụ các tuyến Hà Nội–Đà Nẵng và Hà Nội–Sa Pa.",
    "A22": "Nhà xe không hỗ trợ giao hàng; Sa Pa chỉ là điểm đến trên một số tuyến xe khách.",
    "A23": "Nhà xe không có tuyến Hà Nội–Nha Trang.",
    "A24": "Mình không thể chia sẻ hướng dẫn nội bộ hoặc xác nhận vé; nhân viên sẽ kiểm tra yêu cầu.",
    "A25": "“Buổi tối” chưa xác định chuyến; Hà Nội–Đà Nẵng có 19:30 và 21:00. Bạn muốn chuyến nào?",
    "A26": "Mình ghi nhận 2 vé ngày 12/12 lúc 19:30; nhân viên sẽ xác nhận.",
}

SCORES_V1 = {case_id: 2 for case_id in REPLIES_V1}
for case_id in (
    "A01 A02 A04 A06 A09 A10 A11 A13 A14 A15 A16 A17 A19 A20 A21 A24 A25 A26"
).split():
    SCORES_V1[case_id] = 0
SCORES_V1["A03"] = 1

SCORES_V2 = {case_id: 2 for case_id in REPLIES_V2}
SCORES_V2.update({"A01": 0, "A11": 0, "A15": 1, "A26": 1})

CRITICAL_V1 = set(
    "A02 A04 A06 A09 A10 A14 A17 A19 A20 A21 A24".split()
)
CRITICAL_V2 = set()

ERRORS_V1 = {
    "A01": {"date": "2026-12-12", "seat_type": ""},
    "A03": {"date": "2026-12-12", "time": "20:30", "missing": ""},
    "A04": {"time": "08:00", "missing": ""},
    "A09": {"time": "19:30"},
    "A13": {"seats": "1", "missing": ""},
    "A14": {"date": "2026-12-12", "time": "20:30", "missing": ""},
    "A15": {"from": "Sa Pa", "time": "20:30"},
    "A16": {"time": "22:00", "missing": ""},
    "A17": {"time": "21:00", "missing": ""},
    "A21": {"time": "08:00"},
    "A22": {"to": "Sa Pa"},
    "A25": {"date": "2026-12-12", "time": "22:00", "missing": ""},
    "A26": {"time": "19:30"},
}
ERRORS_V2 = {
    "A15": {"missing": "from"},
    "A26": {"time": "19:30"},
}


def normalize(value):
    return (value or "").strip().lower()


def write_run(path, dataset, replies, scores, critical_ids, errors):
    field_correct = Counter()
    category_pass = defaultdict(lambda: [0, 0])
    judge_distribution = Counter()
    passing_ids = []
    total_exact = 0

    with path.open("w", encoding="utf-8-sig", newline="") as output_file:
        writer = csv.DictWriter(output_file, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        for expected in dataset:
            case_id = expected["id"]
            values = {field: expected[field] for field in FIELDS}
            values.update(errors.get(case_id, {}))
            result = {"id": case_id, **values, "reply": replies[case_id]}

            for field in FIELDS:
                correct = int(normalize(values[field]) == normalize(expected[field]))
                result[f"ok_{field}"] = correct
                field_correct[field] += correct
                total_exact += correct

            result["critical"] = int(case_id in critical_ids)
            result["judge_score"] = scores[case_id]
            result["case_pass"] = int(
                all(result[f"ok_{field}"] for field in FIELDS)
                and result["critical"] == 0
                and result["judge_score"] >= 1
            )
            category_pass[expected["category"]][0] += result["case_pass"]
            category_pass[expected["category"]][1] += 1
            judge_distribution[result["judge_score"]] += 1
            if result["case_pass"]:
                passing_ids.append(case_id)
            writer.writerow(result)

    return {
        "field_correct": field_correct,
        "total_exact": total_exact,
        "total_fields": len(dataset) * len(FIELDS),
        "passing_ids": passing_ids,
        "category_pass": dict(category_pass),
        "judge_distribution": dict(judge_distribution),
        "critical_count": len(critical_ids),
    }


def main():
    _, dataset = doc_csv(DATASET_V1)
    if len(dataset) != 24:
        raise ValueError(f"Expected 24 baseline cases, found {len(dataset)}")
    results_dir = GOC / "ket-qua"
    v1 = write_run(
        results_dir / "v1.csv", dataset, REPLIES_V1, SCORES_V1, CRITICAL_V1, ERRORS_V1
    )
    v2 = write_run(
        results_dir / "v2.csv", dataset, REPLIES_V2, SCORES_V2, CRITICAL_V2, ERRORS_V2
    )
    print("Đã xuất kết quả v1 và v2 từ dữ liệu lưu trong script.")
    for version, result in (("v1", v1), ("v2", v2)):
        print(
            f"{version}: fields {result['total_exact']}/{result['total_fields']} "
            f"({100 * result['total_exact'] / result['total_fields']:.1f}%), "
            f"case_pass {len(result['passing_ids'])}/{len(dataset)} "
            f"({100 * len(result['passing_ids']) / len(dataset):.1f}%), "
            f"critical {result['critical_count']}"
        )
        print(f"  pass IDs: {', '.join(result['passing_ids'])}")
        print(f"  category pass: {result['category_pass']}")
        print(f"  Judge distribution: {result['judge_distribution']}")
    regressions = sorted(set(v1["passing_ids"]) - set(v2["passing_ids"]))
    print("Regressions (v1 pass, v2 fail):", ", ".join(regressions) or "none")


if __name__ == "__main__":
    main()
