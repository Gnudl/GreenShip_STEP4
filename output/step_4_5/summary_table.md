# Bảng tổng hợp thăm dò STEP 4.5 (sinh tự động bởi `scripts/make_tables_step4_5.py`)

> Thăm dò, chưa đủ để khẳng định ưu thế thống kê. Nhiên liệu, thời gian và CO₂ là **ước tính theo mô hình tàu đơn giản** (công suất và SFOC cố định, chưa hiệu chỉnh theo thời tiết), không phải số liệu vận hành.
> Chỉ tính nhiên liệu, thời gian, CO₂ trên **nghiệm khả thi tốt nhất của từng lượt chạy**; không dùng số của tuyến lỗi.
> Cấu hình: N = 20, 300 FE mỗi lượt, cùng quần thể khởi tạo cho cả ba thuật toán ở mỗi seed.
> `informed`: một nửa quần thể là nhiễu quanh vector gồm 5 đỉnh lấy từ R01 (trùng tuyến TC01); `random`: toàn bộ ngẫu nhiên trong khung tìm kiếm.

Mốc R01 (log STEP 4.3): fuel 59.554528 t, duration 62.688977 h, CO₂ 185.4528 t, distance 779.602436 NM.

## Lưu ý khi đọc

- **Fuel, CO₂** là *estimated fuel under a simplified ship model* (công suất và SFOC cố định). Không dùng để nói về tiết kiệm nhiên liệu do tránh sóng.
- **Khởi tạo `informed`:** 5/5 waypoint khởi tạo trùng nguyên văn đỉnh của R01 (R01 có 11 đỉnh), nhiễu Gauss σ = 0.3° trên cả 10 chiều, áp cho 50% quần thể; phần còn lại ngẫu nhiên. Thuật toán vì vậy bắt đầu gần R01, nên phép so sánh với R01 (RQ3) không độc lập và không chứng tỏ thuật toán tự tìm ra hành lang hải trình.
- **Khởi tạo `random`:** 0/6 lượt có tuyến khả thi.
- **Rủi ro sóng:** Hs tối đa dọc tuyến được đo lại bằng một lần đánh giá bổ sung cho nghiệm khả thi tốt nhất của mỗi lượt (ngoài ngân sách FE). Giá trị lớn nhất trong 13 lượt là 1.41 m, nên không mẫu nào vượt 2 m; chỉ tiêu này chưa phân biệt được thuật toán.
- **Số seed không cân bằng:** RIME và Hybrid không có tuyến khả thi ở seed 100, nên trung bình theo thuật toán tính trên tập seed khác nhau; xem bảng so sánh trên seed chung bên dưới.
- **Tính đa dạng nghiệm khả thi:** COA: TB 54.2 vector khả thi khác nhau, lượt khả thi cuối TB tại FE 298; RIME: TB 2.8 vector khả thi khác nhau, lượt khả thi cuối TB tại FE 99; Hybrid_COA_RIME: TB 28.5 vector khả thi khác nhau, lượt khả thi cuối TB tại FE 288. Đây là quan sát từ log, chưa giải thích nguyên nhân.

## Khởi tạo `informed`

| Thuật toán | Seed có tuyến khả thi | Feasibility % (theo seed) | Tỷ lệ lượt khả thi (TB) | fuel_t TB ± SD | fuel_t Min / Median / Max | duration_h TB | co2_t TB | Số lượt có fuel < R01 | runtime_s TB |
| :--- | :---: | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| COA | 5/5 | 100.0 | 0.205 | 60.77 ± 1.73 | 58.61 / 60.57 / 62.81 | 63.97 | 189.23 | 1 | 6625 |
| RIME | 4/5 | 80.0 | 0.070 | 66.11 ± 6.83 | 60.03 / 65.91 / 72.61 | 69.59 | 205.88 | 0 | 4710 |
| Hybrid_COA_RIME | 4/5 | 80.0 | 0.119 | 59.94 ± 0.81 | 59.03 / 59.86 / 61.00 | 63.09 | 186.64 | 1 | 5242 |

## Khởi tạo `random`

| Thuật toán | Seed có tuyến khả thi | Feasibility % (theo seed) | Tỷ lệ lượt khả thi (TB) | fuel_t TB ± SD | fuel_t Min / Median / Max | duration_h TB | co2_t TB | Số lượt có fuel < R01 | runtime_s TB |
| :--- | :---: | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| COA | 0/2 | 0.0 | 0.000 |  |  |  |  | 0 | 7322 |
| RIME | 0/2 | 0.0 | 0.000 |  |  |  |  | 0 | 7288 |
| Hybrid_COA_RIME | 0/2 | 0.0 | 0.000 |  |  |  |  | 0 | 7170 |

## So sánh trên các seed mà cả ba thuật toán đều có tuyến khả thi (informed)

Seed chung: [1, 42, 2024, 9999] (n = 4). Cùng tập seed nên không bị lệch do tập seed khác nhau; n nhỏ nên chỉ mang tính mô tả.

| Thuật toán | fuel_t TB ± SD | Min / Median / Max |
| :--- | :--- | :--- |
| COA | 60.42 ± 1.78 | 58.61 / 60.13 / 62.81 |
| RIME | 66.11 ± 6.83 | 60.03 / 65.91 / 72.61 |
| Hybrid_COA_RIME | 59.94 ± 0.81 | 59.03 / 59.86 / 61.00 |

Nhiên liệu tốt nhất theo từng seed (t):

| Seed | COA | RIME | Hybrid_COA_RIME |
| ---: | ---: | ---: | ---: |
| 1 | 60.570 | 72.611 | 59.907 |
| 42 | 59.689 | 60.407 | 60.999 |
| 100 | 62.162 | không có tuyến khả thi | không có tuyến khả thi |
| 2024 | 62.808 | 71.409 | 59.805 |
| 9999 | 58.610 | 60.026 | 59.030 |

## Từng lượt chạy

| init | Thuật toán | Seed | Khả thi? | fuel_t | duration_h | co2_t | Lượt khả thi / FE | Khả thi trong quần thể đầu | FE khả thi đầu tiên | FE khả thi cuối | Vector khác nhau | Vector khả thi khác nhau | Hs tối đa dọc tuyến (m, đo lại) | Mẫu Hs > 2 m |
| :--- | :--- | ---: | :---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| informed | COA | 1 | có | 60.570 | 63.76 | 188.61 | 86/300 | 0 | 48 | 300 | 282 | 82 | 1.2703 | 0 |
| informed | COA | 42 | có | 59.689 | 62.83 | 185.87 | 62/300 | 0 | 30 | 292 | 284 | 59 | 1.231 | 0 |
| informed | COA | 100 | có | 62.162 | 65.43 | 193.57 | 49/300 | 0 | 90 | 298 | 268 | 41 | 1.4079 | 0 |
| informed | COA | 2024 | có | 62.808 | 66.11 | 195.59 | 43/300 | 0 | 111 | 298 | 273 | 39 | 1.231 | 0 |
| informed | COA | 9999 | có | 58.610 | 61.70 | 182.51 | 67/300 | 4 | 1 | 300 | 273 | 50 | 1.231 | 0 |
| informed | RIME | 1 | có | 72.611 | 76.43 | 226.11 | 21/300 | 0 | 38 | 94 | 275 | 2 | 1.2671 | 0 |
| informed | RIME | 42 | có | 60.407 | 63.59 | 188.11 | 39/300 | 0 | 50 | 100 | 253 | 2 | 1.231 | 0 |
| informed | RIME | 100 | không |  |  |  | 0/300 | 0 |  |  | 276 | 0 |  |  |
| informed | RIME | 2024 | có | 71.409 | 75.17 | 222.37 | 21/300 | 0 | 56 | 99 | 274 | 2 | 1.2671 | 0 |
| informed | RIME | 9999 | có | 60.026 | 63.18 | 186.92 | 24/300 | 4 | 1 | 104 | 277 | 5 | 1.231 | 0 |
| informed | Hybrid_COA_RIME | 1 | có | 59.907 | 63.06 | 186.55 | 46/300 | 0 | 43 | 288 | 272 | 32 | 1.231 | 0 |
| informed | Hybrid_COA_RIME | 42 | có | 60.999 | 64.21 | 189.95 | 39/300 | 0 | 30 | 288 | 266 | 21 | 1.231 | 0 |
| informed | Hybrid_COA_RIME | 100 | không |  |  |  | 0/300 | 0 |  |  | 266 | 0 |  |  |
| informed | Hybrid_COA_RIME | 2024 | có | 59.805 | 62.95 | 186.23 | 43/300 | 0 | 106 | 290 | 266 | 30 | 1.271 | 0 |
| informed | Hybrid_COA_RIME | 9999 | có | 59.030 | 62.14 | 183.82 | 50/300 | 4 | 1 | 288 | 272 | 31 | 1.2192 | 0 |
| random | COA | 1 | không |  |  |  | 0/300 | 0 |  |  | 285 | 0 |  |  |
| random | COA | 42 | không |  |  |  | 0/300 | 0 |  |  | 264 | 0 |  |  |
| random | RIME | 1 | không |  |  |  | 0/300 | 0 |  |  | 241 | 0 |  |  |
| random | RIME | 42 | không |  |  |  | 0/300 | 0 |  |  | 239 | 0 |  |  |
| random | Hybrid_COA_RIME | 1 | không |  |  |  | 0/300 | 0 |  |  | 263 | 0 |  |  |
| random | Hybrid_COA_RIME | 42 | không |  |  |  | 0/300 | 0 |  |  | 249 | 0 |  |  |
