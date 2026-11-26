# Ghi chú lần chạy thử STEP 4.5 (Hybrid_COA_RIME, seed 42, 100 FE)

Nguồn số liệu: `raw_logs/trial_Hybrid_COA_RIME_S42_FE100.json` và `.csv` (sinh bởi `scripts/run_step4_5_trial.py`).

## Cấu hình
- Quần thể N = 10, max_fe = 100, seed = 42, `early_reject_land = True`.
- Khởi tạo: 50% quần thể là nhiễu Gauss (σ = 0,3°) quanh vector 5 waypoint của TC01, 50% ngẫu nhiên toàn vùng.
- Thay đổi mã so với bản 4.4: thêm tham số tùy chọn `init_population` (mặc định `None`) vào `coa.py`, `rime.py`, `hybrid.py`. Đường chạy mặc định giữ nguyên; 3 test của 4.4 vẫn đạt (3 passed).

## Quan sát từ log (chưa phải kết luận)
- 24/100 lượt đánh giá khả thi (tỷ lệ tính trên lượt đánh giá, không phải trên nghiệm khác nhau).
- Fitness khả thi tốt nhất: 61,550834 t (ước tính theo mô hình tàu đơn giản). Giá trị này **cao hơn** R01 (59,55 t) và TC01 (59,34 t) đã có từ trước.
- Thời gian: tổng 841,46 s; trung bình 8,414 s/FE. Lượt khả thi khoảng 19–22 s, lượt bị loại sớm từ 0,14 s đến khoảng 10 s.
- Nhiều lượt khả thi có cùng fitness 62,48. Giả thuyết chưa kiểm chứng: toán tử RIME giữ nguyên cá thể tốt nhất nên đánh giá lại cùng một vector, làm hao FE. Cần kiểm bằng cách đếm vector trùng trong log.

## Giới hạn
Chỉ 1 thuật toán, 1 seed, 100 FE, N = 10. Không dùng để so sánh thuật toán.
