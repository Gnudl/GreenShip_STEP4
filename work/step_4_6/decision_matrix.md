# MA TRẬN QUYẾT ĐỊNH PHƯƠNG ÁN BÀI BÁO (STEP 4.6)
> **Mục tiêu:** Căn cứ trên dữ liệu thực nghiệm sơ bộ STEP 4.5 (`preliminary-results-v2`, 21/21 lượt chuẩn hóa `[-1, 1]^10`) để khóa phương án, tên bài, phạm vi tuyên bố và giới hạn cho Abstract iCDID 2027.  
> **Ngày chốt:** 27/11/2026  
> **Phụ trách:** Cả nhóm Hải Thần (Đặng Long Ngũ – Trưởng nhóm đại diện chốt phương án; thành viên: Nguyễn Trần Như Nguyệt, Nguyễn Phương Thùy; GVHD: Nguyễn Hải Yến)

---

## 1. Đối chiếu 5 câu hỏi phân tích bắt buộc (P91–P95)

1. **Tuyến hợp lệ và tỷ lệ hợp lệ (P91 — nguồn `output/step_4_5/summary_stats.csv`, `comparison_norm_vs_unnorm.csv`):**
   - Khởi tạo `informed` (5 seed, N = 20, 300 FE, miền chuẩn hóa `[-1, 1]^10`): cả 3 thuật toán đều đạt **5/5 seed khả thi** (15/15 lượt). Tỷ lệ lượt đánh giá khả thi TB: **COA 0.105**, **RIME 0.260**, **Hybrid_COA_RIME 0.235**.
   - So với đợt gốc chưa chuẩn hóa (`raw_logs/main`): chuẩn hóa `[-1, 1]^10` nâng RIME và Hybrid từ **4/5 → 5/5 seed khả thi**, giảm tỷ lệ kẹp biên nửa cuối (FE 101–300) xuống **0.0205–0.0910**.
   - Khởi tạo `random` (2 seed `1, 42`): **2/6 lượt khả thi** (COA 1/2: 76.24 t; RIME 1/2: 70.87 t; Hybrid_COA_RIME: 0/2).
2. **Thuật toán có chỉ số mục tiêu tốt hơn trên mini-case (P92 — nguồn `output/step_4_5/summary_stats.csv`):**
   - Trên 5 seed `informed`, **Hybrid_COA_RIME** đạt nhiên liệu ước tính TB thấp nhất và độ lệch chuẩn nhỏ nhất: **58.98 ± 0.87 t** (duration TB **62.08 h**, CO₂ ước tính TB **183.65 t**), thấp hơn **COA** (**60.24 ± 1.58 t**, 63.41 h, 187.59 t CO₂) và **RIME** (**61.34 ± 2.55 t**, 64.57 h, 191.02 t CO₂).
3. **Mức độ lặp lại qua các seed (P93 — nguồn `output/step_4_5/05_Preliminary_Results.csv`):**
   - Lợi thế lặp lại trên **4/5 seed** (`1`: 58.310 t, `42`: 58.882 t, `2024`: 58.968 t, `9999`: 58.289 t) và tốt hơn COA trên cả **5/5 seed**.
   - Ở seed `100`, RIME thấp nhất (**60.050 t**), Hybrid đứng thứ hai (**60.428 t**), COA đứng thứ ba (**61.102 t**).
   - So với mốc R01 (**59.55 t**): Hybrid có **4/5 lượt** thấp hơn R01, COA có **3/5**, RIME có **1/5**.
4. **Bóc tách nguyên nhân khác biệt: distance, time, current hay weather-risk? (P94 — nguồn `work/step_4_6/analysis/driver_summary_informed.csv`, `driver_decomposition.csv`, `src/configs/ship.json`):**
   - Theo mô hình tàu đơn giản (`service_power = 5000 kW`, `sfoc = 190 g/kWh`, `speed_through_water = 12.0 kn`), `fuel_t = 0.95 × duration_h` và `co2_t = 3.114 × fuel_t`.
   - **Quãng đường (`distance_nm`)** là yếu tố chi phối chính giữa các lượt chạy (tương quan Pearson `r = 0.9770` trên 15 lượt `informed`).
   - **Dòng chảy (`current` — Copernicus)** là yếu tố thứ hai tạo khác biệt rõ rệt: cả tuyến R01 và các tuyến tối ưu đều hưởng dòng chảy thuận dọc tuyến (`+0.436 kn` ở R01). Trung bình 5 seed, **Hybrid_COA_RIME** có quãng đường hơi dài hơn R01 (`782.15 NM` vs `779.60 NM`, tương đương `+0.20 t` nếu nước tĩnh) nhưng tận dụng dòng chảy tốt hơn (`SOG TB 12.600 kn`, dòng thuận `+0.600 kn`, giảm `-2.95 t` so với nước tĩnh, nhiều hơn R01 `-0.78 t`), nhờ đó đạt nhiên liệu TB thấp hơn R01 `-0.58 t`. Ở lượt tốt nhất (Hybrid seed `9999`, `58.29 t`, thấp hơn R01 `-1.27 t`), mức giảm gồm `-0.78 t` từ rút ngắn quãng đường (`769.79 NM`) và `-0.49 t` từ dòng chảy (`SOG 12.546 kn`).
   - **Rủi ro sóng (`weather-risk` — ERA5)**: `wave_exceedance_count = 0` trên cả 17 lượt khả thi (`hs_max_m` tối đa **1.42 m**, dưới ngưỡng `2.0 m`). Chỉ tiêu sóng không phải yếu tố tạo khác biệt trong cửa sổ thời tiết 10–14/10/2024.
5. **Giới hạn quan trọng nhất và điều không được kết luận (P95):**
   - Giới hạn: cỡ mẫu thăm dò nhỏ (`n = 5` seed `informed`, `n = 2` seed `random`, `300 FE`); khởi tạo `informed` dùng 5 đỉnh từ R01 (so sánh RQ3 không độc lập); mô hình tàu đơn giản (công suất và SFOC cố định, chưa hiệu chỉnh lực cản sóng/gió); một thời điểm khởi hành cố định (`departure_utc = 2024-10-10T00:00:00Z`); sóng thấp (`Hs <= 1.42 m < 2.0 m`); chưa có vùng đệm độ sâu/cách bờ ngoài đường bờ Natural Earth 1:10m; Hybrid đạt `0/2` khả thi ở chế độ `random`.
   - Không được kết luận: không tuyên bố ưu thế thống kê; không dùng từ "tiết kiệm nhiên liệu vận hành" hay "tránh bão/tránh sóng lớn"; không tuyên bố thuật toán tự tìm hành lang tối ưu từ con số 0; không tuyên bố tránh cạn hay an toàn hàng hải thực tế.

---

## 2. Tiêu chí lựa chọn phương án (theo Bảng 4 hướng dẫn STEP 4)

| Điều kiện thực nghiệm quan sát được | Phương án | Tiêu đề tiếng Anh tương ứng | Kết quả đối chiếu dữ liệu STEP 4.5 |
| :--- | :---: | :--- | :--- |
| **Trường hợp 1:** Hybrid hợp lệ, tái lập được, không vượt FE, đạt 5/5 seed khả thi và cho kết quả thăm dò tích cực so với COA/RIME trên `informed`. | **Phương án A (ĐƯỢC CHỌN)** | `A Hybrid Crayfish–RIME Optimization Approach for Weather-Aware Green Ship Routing` | **Đáp ứng**: 21/21 log chuẩn hóa tái lập, FE đúng 300, Hybrid 5/5 khả thi, `58.98 ± 0.87 t` thấp nhất (thắng 4/5 seed, 4/5 < R01), kèm đóng góp chuẩn hóa `[-1, 1]^10`. |
| **Trường hợp 2:** Chỉ COA hoặc RIME độc lập ổn định; Hybrid lỗi hoặc kém ổn định. | Phương án B | `A Weather-Aware Green Ship Routing Framework with Preliminary Metaheuristic Evaluation` | Không kích hoạt sau khi chuẩn hóa `[-1, 1]^10` khắc phục lỗi kẹp biên. |
| **Trường hợp 3:** Mới có evaluator và benchmark toán học, chưa đủ tuyến tàu khả thi. | Phương án B (Dự phòng sâu) | `A Weather-Aware Green Ship Routing Framework: A Feasibility Study` | Không kích hoạt (đã có 17/21 lượt khả thi). |

---

## 3. Nhật ký chốt phương án
- **Phương án chốt:** **Phương án A** — `A Hybrid Crayfish–RIME Optimization Approach for Weather-Aware Green Ship Routing` (nhấn mạnh chuẩn hóa miền biến `[-1, 1]^10` là đóng góp kỹ thuật bổ trợ quan trọng và nêu đầy đủ giới hạn thăm dò).
- **Ngày chốt:** 27/11/2026.
- **Người quyết định:** Đặng Long Ngũ (Trưởng nhóm đại diện Nhóm Hải Thần; thành viên: Nguyễn Trần Như Nguyệt, Nguyễn Phương Thùy; GVHD: Nguyễn Hải Yến).
