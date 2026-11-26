# Bảng tổng hợp thăm dò STEP 4.5 (sinh tự động bởi `scripts/make_tables_step4_5.py`)

> Thăm dò, chưa đủ để khẳng định ưu thế thống kê. Nhiên liệu, thời gian và CO₂ là **ước tính theo mô hình tàu đơn giản** (công suất và SFOC cố định, chưa hiệu chỉnh theo thời tiết), không phải số liệu vận hành.
> Chỉ tính nhiên liệu, thời gian, CO₂ trên **nghiệm khả thi tốt nhất của từng lượt chạy**; không dùng số của tuyến lỗi.
> Cấu hình: N = 20, 300 FE mỗi lượt, cùng quần thể khởi tạo cho cả ba thuật toán ở mỗi seed.
> `informed`: một nửa quần thể là nhiễu quanh tuyến khả thi TC01; `random`: toàn bộ ngẫu nhiên trong khung tìm kiếm.

Mốc R01 (log STEP 4.3): fuel 59.554528 t, duration 62.688977 h, CO₂ 185.4528 t, distance 779.602436 NM.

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

## Từng lượt chạy

| init | Thuật toán | Seed | Khả thi? | fuel_t | duration_h | co2_t | Lượt khả thi / FE | Khả thi trong quần thể đầu | FE khả thi đầu tiên | Vector khác nhau | Sóng > 2 m (số mẫu) |
| :--- | :--- | ---: | :---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: | ---: |
| informed | COA | 1 | có | 60.570 | 63.76 | 188.61 | 86/300 | 0 | 48 | 282 | 0 |
| informed | COA | 42 | có | 59.689 | 62.83 | 185.87 | 62/300 | 0 | 30 | 284 | 0 |
| informed | COA | 100 | có | 62.162 | 65.43 | 193.57 | 49/300 | 0 | 90 | 268 | 0 |
| informed | COA | 2024 | có | 62.808 | 66.11 | 195.59 | 43/300 | 0 | 111 | 273 | 0 |
| informed | COA | 9999 | có | 58.610 | 61.70 | 182.51 | 67/300 | 4 | 1 | 273 | 0 |
| informed | RIME | 1 | có | 72.611 | 76.43 | 226.11 | 21/300 | 0 | 38 | 275 | 0 |
| informed | RIME | 42 | có | 60.407 | 63.59 | 188.11 | 39/300 | 0 | 50 | 253 | 0 |
| informed | RIME | 100 | không |  |  |  | 0/300 | 0 |  | 276 |  |
| informed | RIME | 2024 | có | 71.409 | 75.17 | 222.37 | 21/300 | 0 | 56 | 274 | 0 |
| informed | RIME | 9999 | có | 60.026 | 63.18 | 186.92 | 24/300 | 4 | 1 | 277 | 0 |
| informed | Hybrid_COA_RIME | 1 | có | 59.907 | 63.06 | 186.55 | 46/300 | 0 | 43 | 272 | 0 |
| informed | Hybrid_COA_RIME | 42 | có | 60.999 | 64.21 | 189.95 | 39/300 | 0 | 30 | 266 | 0 |
| informed | Hybrid_COA_RIME | 100 | không |  |  |  | 0/300 | 0 |  | 266 |  |
| informed | Hybrid_COA_RIME | 2024 | có | 59.805 | 62.95 | 186.23 | 43/300 | 0 | 106 | 266 | 0 |
| informed | Hybrid_COA_RIME | 9999 | có | 59.030 | 62.14 | 183.82 | 50/300 | 4 | 1 | 272 | 0 |
| random | COA | 1 | không |  |  |  | 0/300 | 0 |  | 285 |  |
| random | COA | 42 | không |  |  |  | 0/300 | 0 |  | 264 |  |
| random | RIME | 1 | không |  |  |  | 0/300 | 0 |  | 241 |  |
| random | RIME | 42 | không |  |  |  | 0/300 | 0 |  | 239 |  |
| random | Hybrid_COA_RIME | 1 | không |  |  |  | 0/300 | 0 |  | 263 |  |
| random | Hybrid_COA_RIME | 42 | không |  |  |  | 0/300 | 0 |  | 249 |  |
