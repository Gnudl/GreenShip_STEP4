# Bảng tổng hợp thăm dò STEP 4.5 (sinh tự động bởi `scripts/make_tables_step4_5.py`)

> Thăm dò, chưa đủ để khẳng định ưu thế thống kê. Nhiên liệu, thời gian và CO₂ là **ước tính theo mô hình tàu đơn giản** (công suất và SFOC cố định, chưa hiệu chỉnh theo thời tiết), không phải số liệu vận hành.
> Chỉ tính nhiên liệu, thời gian, CO₂ trên **nghiệm khả thi tốt nhất của từng lượt chạy**; không dùng số của tuyến lỗi.
> Cấu hình: N = 20, 300 FE mỗi lượt, miền tìm kiếm chuẩn hóa [-1, 1]^10 (giải mã về tọa độ địa lý trong RouteAdapter), cùng quần thể khởi tạo cho cả ba thuật toán ở mỗi seed.
> Phạm vi thời tiết: đánh giá trên một thời điểm khởi hành cố định (`departure_utc = 2024-10-10T00:00:00Z`, cửa sổ dữ liệu ERA5 10–14/10/2024); chưa khái quát cho mùa gió hoặc ngày khởi hành khác.
> `informed`: một nửa quần thể là nhiễu quanh vector gồm 5 đỉnh lấy từ R01 (trùng tuyến TC01); `random`: toàn bộ ngẫu nhiên trong khung tìm kiếm.

Mốc R01 (log STEP 4.3): fuel 59.554528 t, duration 62.688977 h, CO₂ 185.4528 t, distance 779.602436 NM.

## Lưu ý khi đọc

- **Fuel, CO₂** là *estimated fuel under a simplified ship model* (công suất và SFOC cố định). Không dùng để nói về tiết kiệm nhiên liệu do tránh sóng.
- **Khởi tạo `informed`:** 5/5 waypoint khởi tạo trùng nguyên văn đỉnh của R01 (R01 có 11 đỉnh), nhiễu Gauss σ = 0.3° trên cả 10 chiều, áp cho 50% quần thể; phần còn lại ngẫu nhiên. Thuật toán vì vậy bắt đầu gần R01, nên phép so sánh với R01 (RQ3) không độc lập và không cho thấy thuật toán tự tìm ra hành lang hải trình từ đầu.
- **Khởi tạo `random`:** 2/6 lượt có tuyến khả thi.
- **Rủi ro sóng:** Hs tối đa dọc tuyến được ghi trực tiếp từ evaluator cho nghiệm khả thi tốt nhất của mỗi lượt. Giá trị lớn nhất trong 17 lượt khả thi là 1.42 m, không mẫu nào vượt ngưỡng 2 m; chỉ tiêu này chưa phân biệt được thuật toán.
- **Tập seed cân bằng (`informed`):** Cả ba thuật toán đều có tuyến khả thi trên đủ 5/5 seed [1, 42, 100, 2024, 9999].
- **Tính đa dạng nghiệm khả thi (`informed`):** COA: TB 24.8 vector khả thi khác nhau, lượt khả thi cuối TB tại FE 297; RIME: TB 22.8 vector khả thi khác nhau, lượt khả thi cuối TB tại FE 300; Hybrid_COA_RIME: TB 34.4 vector khả thi khác nhau, lượt khả thi cuối TB tại FE 298.

## Khởi tạo `informed`

| Thuật toán | Seed có tuyến khả thi | Feasibility % (theo seed) | Tỷ lệ lượt khả thi (TB) | fuel_t TB ± SD | fuel_t Min / Median / Max | duration_h TB | co2_t TB | Số lượt có fuel < R01 | runtime_s TB |
| :--- | :---: | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| COA | 5/5 | 100.0 | 0.105 | 60.24 ± 1.58 | 58.91 / 59.49 / 62.60 | 63.41 | 187.59 | 3 | 3334 |
| RIME | 5/5 | 100.0 | 0.260 | 61.34 ± 2.55 | 58.41 / 60.34 / 64.66 | 64.57 | 191.02 | 1 | 4212 |
| Hybrid_COA_RIME | 5/5 | 100.0 | 0.235 | 58.98 ± 0.87 | 58.29 / 58.88 / 60.43 | 62.08 | 183.65 | 4 | 4048 |

## Khởi tạo `random`

| Thuật toán | Seed có tuyến khả thi | Feasibility % (theo seed) | Tỷ lệ lượt khả thi (TB) | fuel_t TB ± SD | fuel_t Min / Median / Max | duration_h TB | co2_t TB | Số lượt có fuel < R01 | runtime_s TB |
| :--- | :---: | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| COA | 1/2 | 50.0 | 0.015 | 76.24 | 76.24 / 76.24 / 76.24 | 80.25 | 237.40 | 0 | 3365 |
| RIME | 1/2 | 50.0 | 0.052 | 70.87 | 70.87 / 70.87 / 70.87 | 74.60 | 220.70 | 0 | 4180 |
| Hybrid_COA_RIME | 0/2 | 0.0 | 0.000 |  |  |  |  | 0 | 3337 |

## So sánh trên các seed mà cả ba thuật toán đều có tuyến khả thi (informed)

Seed chung: [1, 42, 100, 2024, 9999] (n = 5). Cùng tập seed nên không bị lệch do tập seed khác nhau; n nhỏ nên chỉ mang tính mô tả.

| Thuật toán | fuel_t TB ± SD | Min / Median / Max |
| :--- | :--- | :--- |
| COA | 60.24 ± 1.58 | 58.91 / 59.49 / 62.60 |
| RIME | 61.34 ± 2.55 | 58.41 / 60.34 / 64.66 |
| Hybrid_COA_RIME | 58.98 ± 0.87 | 58.29 / 58.88 / 60.43 |

Nhiên liệu tốt nhất theo từng seed (t):

| Seed | COA | RIME | Hybrid_COA_RIME |
| ---: | ---: | ---: | ---: |
| 1 | 58.908 | 60.344 | 58.310 |
| 42 | 59.492 | 64.658 | 58.882 |
| 100 | 61.102 | 60.050 | 60.428 |
| 2024 | 62.602 | 63.253 | 58.968 |
| 9999 | 59.099 | 58.410 | 58.289 |

## Từng lượt chạy

| init | Thuật toán | Seed | Khả thi? | fuel_t | duration_h | co2_t | Lượt khả thi / FE | Khả thi trong quần thể đầu | FE khả thi đầu tiên | FE khả thi cuối | Vector khác nhau | Vector khả thi khác nhau | Hs tối đa dọc tuyến (m) | Tỷ lệ kẹp biên (FE 101-300) |
| :--- | :--- | ---: | :---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| informed | COA | 1 | có | 58.908 | 62.01 | 183.44 | 12/300 | 0 | 108 | 298 | 297 | 10 | 1.23 | 0.0700 |
| informed | COA | 42 | có | 59.492 | 62.62 | 185.26 | 41/300 | 0 | 30 | 296 | 295 | 38 | 1.23 | 0.0910 |
| informed | COA | 100 | có | 61.102 | 64.32 | 190.27 | 35/300 | 0 | 89 | 298 | 282 | 26 | 1.41 | 0.0660 |
| informed | COA | 2024 | có | 62.602 | 65.90 | 194.94 | 17/300 | 0 | 184 | 297 | 282 | 13 | 1.27 | 0.0505 |
| informed | COA | 9999 | có | 59.099 | 62.21 | 184.03 | 53/300 | 4 | 1 | 297 | 279 | 37 | 1.23 | 0.0730 |
| informed | RIME | 1 | có | 60.344 | 63.52 | 187.91 | 91/300 | 0 | 23 | 300 | 223 | 19 | 1.23 | 0.0305 |
| informed | RIME | 42 | có | 64.658 | 68.06 | 201.35 | 70/300 | 0 | 51 | 300 | 237 | 14 | 1.23 | 0.0660 |
| informed | RIME | 100 | có | 60.050 | 63.21 | 186.99 | 104/300 | 0 | 44 | 299 | 220 | 29 | 1.31 | 0.0205 |
| informed | RIME | 2024 | có | 63.253 | 66.58 | 196.97 | 68/300 | 0 | 56 | 299 | 258 | 31 | 1.23 | 0.0360 |
| informed | RIME | 9999 | có | 58.410 | 61.48 | 181.89 | 57/300 | 4 | 1 | 300 | 264 | 21 | 1.23 | 0.0455 |
| informed | Hybrid_COA_RIME | 1 | có | 58.310 | 61.38 | 181.58 | 60/300 | 0 | 43 | 295 | 263 | 33 | 1.23 | 0.0375 |
| informed | Hybrid_COA_RIME | 42 | có | 58.882 | 61.98 | 183.36 | 68/300 | 0 | 30 | 300 | 261 | 38 | 1.22 | 0.0490 |
| informed | Hybrid_COA_RIME | 100 | có | 60.428 | 63.61 | 188.17 | 91/300 | 0 | 45 | 300 | 239 | 41 | 1.23 | 0.0570 |
| informed | Hybrid_COA_RIME | 2024 | có | 58.968 | 62.07 | 183.63 | 64/300 | 0 | 112 | 293 | 246 | 26 | 1.23 | 0.0370 |
| informed | Hybrid_COA_RIME | 9999 | có | 58.289 | 61.36 | 181.51 | 69/300 | 4 | 1 | 300 | 265 | 34 | 1.23 | 0.0415 |
| random | COA | 1 | có | 76.237 | 80.25 | 237.40 | 9/300 | 0 | 173 | 295 | 296 | 8 | 1.26 | 0.1135 |
| random | COA | 42 | không |  |  |  | 0/300 | 0 |  |  | 297 | 0 |  | 0.0805 |
| random | RIME | 1 | có | 70.874 | 74.60 | 220.70 | 31/300 | 0 | 255 | 297 | 196 | 12 | 1.42 | 0.0665 |
| random | RIME | 42 | không |  |  |  | 0/300 | 0 |  |  | 211 | 0 |  | 0.0195 |
| random | Hybrid_COA_RIME | 1 | không |  |  |  | 0/300 | 0 |  |  | 245 | 0 |  | 0.0425 |
| random | Hybrid_COA_RIME | 42 | không |  |  |  | 0/300 | 0 |  |  | 256 | 0 |  | 0.0850 |

## Đối chiếu trước và sau chuẩn hóa miền tìm kiếm (`informed`, 5 seed)

So sánh trực tiếp giữa đợt chạy trên tọa độ địa lý gốc (`raw_logs/main`) và đợt chạy trên miền chuẩn hóa `[-1, 1]^10` (`raw_logs/main_norm`) cùng cấu hình (N = 20, 300 FE, cùng quần thể khởi tạo theo từng seed). Lưu ý mẫu số: với RIME và Hybrid_COA_RIME, trung bình `fuel_t` của đợt gốc tính trên 4 seed khả thi (seed 100 không có tuyến khả thi), trong khi đợt chuẩn hóa tính trên đủ 5 seed khả thi.

| Thuật toán | Seed khả thi (gốc → chuẩn hóa) | Tỷ lệ lượt khả thi TB (gốc → chuẩn hóa) | fuel_t TB (gốc → chuẩn hóa) | Số lượt < R01 (gốc → chuẩn hóa) |
| :--- | :---: | :---: | :---: | :---: |
| COA | 5/5 → 5/5 | 0.205 → 0.105 | 60.77 → 60.24 | 1 → 3 |
| RIME | 4/5 → 5/5 | 0.070 → 0.260 | 66.11 → 61.34 | 0 → 1 |
| Hybrid_COA_RIME | 4/5 → 5/5 | 0.119 → 0.235 | 59.94 → 58.98 | 1 → 4 |
