# STEP 4.7 — BẢN NHÁP ABSTRACT TIẾNG ANH (v1)

- **Hội nghị:** iCDID 2027 (UEF, Track C2.S3 — Digital Technology, Data and AI for Sustainability)
- **Phương án đã khóa (STEP 4.6):** Phương án A (`05b_Paper_Decision_Memo.docx`)
- **Tên bài:** A Hybrid Crayfish–RIME Optimization Approach for Weather-Aware Green Ship Routing
- **Tác giả (dự kiến, chờ chốt thứ tự và xác nhận GVHD ở STEP 4.8):** Dang Long Ngu¹, Nguyen Tran Nhu Nguyet¹, Nguyen Phuong Thuy¹, Nguyen Hai Yen¹*
- **Đơn vị:** ¹Ho Chi Minh City University of Industry and Trade (HUIT), Ho Chi Minh City, Vietnam

---

## Abstract (Single Cohesive Paragraph)

Maritime transport faces pressure to curb fuel use and greenhouse emissions, yet the shortest geographic path rarely minimizes fuel consumption when surface currents and sea states vary along a voyage. Recent metaheuristics such as the Crayfish Optimization Algorithm (COA) and RIME remain lightly tested on real marine datasets under reproducible constraints; this study therefore examines whether a hybrid COA–RIME optimizer can generate lower-fuel coastal routes than standalone baselines. On a Hai Phong–Cai Mep route (10 October 2024), we pair Natural Earth 1:10m coastlines, Copernicus currents, and ERA5 waves with a five-waypoint adapter, hard land-avoidance and soft wave-risk constraints, and a constant-power ship evaluator (5,000 kW, 190 g/kWh). Normalizing search bounds to [-1, 1]¹⁰ reduces boundary clipping; COA, RIME, and hybrid COA–RIME run across five informed and two random seeds (20 agents, 300 function evaluations). Under informed initialization, all optimizers achieve 5/5 feasible seeds; hybrid COA–RIME records the lowest mean estimated fuel (58.98 ± 0.87 t; 183.65 t CO₂) versus COA (60.24 t) and RIME (61.34 t), improving on reference R01 (59.55 t) in 4/5 seeds via favorable currents. Random initialization yields 2/6 feasible runs (0/2 hybrid), while maximum wave height reaches 1.42 m (zero exceedances above 2.0 m). These preliminary results suggest useful corridor refinement, though conclusions remain bounded by small sample size (n = 5), R01-seeded initialization, single-departure historical weather, and a simplified vessel model unsuitable for operational navigation.

**Keywords:** Crayfish Optimization Algorithm, Green ship routing, Metaheuristic optimization, RIME, Weather-aware routing.

---

## Bảng đối chiếu từng câu với bằng chứng (Claim–Evidence Mapping)

| Câu | Cấu phần | Nội dung / Tuyên bố chính | File bằng chứng & Nguồn xác thực |
| :---: | :--- | :--- | :--- |
| **S1** | Background | Bối cảnh giảm nhiên liệu/phát thải hàng hải; đường ngắn nhất chưa chắc ít tốn nhiên liệu nhất khi dòng chảy và trạng thái biển thay đổi. | `output/step_4_1/01_Paper_Scope.docx`; `work/step_4_6/analysis/driver_summary_informed.csv` (Hybrid `782.15 NM` > R01 `779.60 NM` nhưng `58.98 t` < `59.55 t` nhờ dòng chảy). |
| **S2** | Gap & Objective | Khoảng trống có điều kiện về COA/RIME trên dữ liệu biển thực có ràng buộc tái lập; mục tiêu đánh giá Hybrid COA–RIME so với COA và RIME độc lập. | `output/step_4_1/01_Paper_Scope.docx` (RQ1–RQ3, tài liệu gốc COA – Jia et al., 2023; RIME – Su et al., 2023); `output/step_4_6/05b_Paper_Decision_Memo.docx`. |
| **S3** | Method (Data & Evaluator) | Tuyến Hải Phòng – Cái Mép (`10/10/2024`), Natural Earth 1:10m, Copernicus currents, ERA5 waves, adapter 5 waypoints, ràng buộc cứng tránh đất liền và ràng buộc mềm rủi ro sóng, mô hình tàu công suất cố định (`5,000 kW`, `190 g/kWh`). | `src/configs/scenario.yaml`; `src/configs/ship.json`; `data/DATA_README.md`; `output/step_4_2/02_Evaluator_Frozen/notes_limits.md`; `src/adapter/route_adapter.py`. |
| **S4** | Method (Normalization & Setup) | Chuẩn hóa miền `[-1, 1]¹⁰` giảm kẹp biên; benchmark COA, RIME, Hybrid trên 5 seed `informed` + 2 seed `random`, `N = 20`, `300 FE`. | `src/adapter/route_adapter.py`; `work/step_4_3/test_cases/test_normalization.py` (2/2 pass); `work/step_4_5/raw_logs/main/*.json`; `output/step_4_5/comparison_norm_vs_unnorm.csv`; `output/step_4_5/05_Preliminary_Results.csv` (kẹp biên FE 101–300 nhóm `informed`: `0.0205–0.0910`); `scripts/run_step4_5_main.py`. |
| **S5** | Preliminary Results (Informed) | `informed`: cả 3 đạt `5/5` seed khả thi; Hybrid đạt nhiên liệu ước tính TB thấp nhất `58.98 ± 0.87 t` (`183.65 t CO₂`) so với COA (`60.24 t`) và RIME (`61.34 t`), thấp hơn R01 (`59.55 t`) ở `4/5` seed nhờ tận dụng dòng chảy thuận. | `output/step_4_5/summary_stats.csv`; `output/step_4_5/05_Preliminary_Results.csv`; `work/step_4_3/logs/r01_eval.json`; `work/step_4_6/analysis/driver_summary_informed.csv` (SOG `12.600` so với `12.436 kn`, tác động dòng `-2.95 t` so với `-2.16 t`). |
| **S6** | Preliminary Results (Random & Waves) | `random` đạt `2/6` lượt khả thi (`0/2` Hybrid); chiều cao sóng cực đại đạt `1.42 m` (`0` vi phạm ngưỡng `2.0 m`). | `output/step_4_5/summary_stats.csv` (nhóm `random`); `output/step_4_5/05_Preliminary_Results.csv` (`hs_max_m` tối đa `1.42 m`, `wave_exceedance_count = 0`). |
| **S7** | Conclusion & Limits | Kết quả thăm dò cho thấy tín hiệu tinh chỉnh hành lang tích cực; nêu rõ 4 giới hạn (`n = 5`, khởi tạo quanh R01, thời tiết lịch sử một mốc khởi hành, mô hình tàu đơn giản không dùng dẫn đường thực tế). | `output/step_4_6/05b_Paper_Decision_Memo.docx` (Mục 4); `output/step_4_2/02_Evaluator_Frozen/notes_limits.md`; `output/step_4_5/summary_table.md`. |
