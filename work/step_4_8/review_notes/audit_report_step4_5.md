# Biên bản kiểm toán độc lập STEP 4.5 (AI-Agent-Check)

Chuẩn đối chiếu: mục STEP 4.5 trong `Huong_dan_STEP4_...docx` (Bước 1–5, sản phẩm bắt buộc, điều kiện hoàn thành, bảng cấu hình tối thiểu: FE 300, tối thiểu 5 seed, N = 20) và `RULES_AGENT.md` (17 lệnh).
Phương pháp: tự viết script riêng `%TEMP%\audit45.py` (không dùng `make_tables_step4_5.py`), đọc `work/step_4_5/raw_logs/main/*.json` (22 file), R01 lấy từ `work/step_4_3/logs/r01_eval.json` (fuel_t = 59.554528).

## 1. Điểm CHƯA ĐẠT / nghi ngờ (nêu trước theo lệnh 4)

1. **CHƯA ĐẠT – Cột "Sóng > 2 m" gây hiểu nhầm.** Toàn bộ 22 lượt có `max_wave_hs_m = None` ở mọi FE, kể cả FE khả thi (kiểm bằng script: 0 mẫu có Hs khác None). Giá trị 0 nghĩa là *không có dữ liệu sóng trong evaluator*, không phải "không có rủi ro sóng". Bảng ghi `0` và `severity_sum = 0.0` mà không chú thích. Cần ghi "không đo được / mô hình chưa có trường sóng" thay vì 0. Cũng chưa thấy dòng chữ nào trong `summary_table.md` nói rõ điều này.
2. **CHƯA ĐẠT (rủi ro thiên lệch) – Khởi tạo `informed` gần như chính là R01.** `init.seed_vector` = (107.5,20.2; 109.5,15.0; 109.8,12.0; 107.8,10.2; 106.97,10.34); trên `route_map.png` các điểm này trùng các đỉnh của đường R01. Một nửa quần thể là nhiễu σ = 0.3° quanh tuyến này. Do đó kết quả "Số lượt có fuel < R01" (COA 1, Hybrid 1, RIME 0) và mọi so sánh với R01 (RQ3) không độc lập với R01; chỉ cho thấy khả năng tinh chỉnh quanh R01. `summary_table.md` có ghi "nhiễu quanh tuyến khả thi TC01" nhưng không nói rõ TC01 ≈ R01, và không nêu σ = 0.3, tỷ lệ 0.5 trong bảng. Cả hai lượt `random` (2 seed) đều 0 khả thi ⇒ không có tín hiệu khả thi nào khi không dẫn hướng.
3. **CHƯA ĐẠT (nhẹ) – Seed vector chỉ có 5 waypoint trong (10 biến) còn R01 có 11 đỉnh (`geometry.waypoint_count=11`).** Không gian tìm kiếm không chứa chính xác R01; chưa được nêu trong báo cáo.
4. **Rủi ro – Seed 100 RIME và Hybrid không có nghiệm khả thi (0/300).** Báo cáo ghi đúng ("không"), nhưng mục "Hybrid 4/5, 80%" và trung bình fuel của Hybrid/RIME được tính trên 4 seed trong khi COA tính trên 5; so sánh Mean/Std giữa các thuật toán không cùng tập seed ⇒ không so sánh công bằng. Hybrid mean 59.94 vs COA 60.77 chủ yếu do tập seed khác (nếu bỏ seed 100 của COA: tính trên 4 seed còn lại COA mean ≈ 60.42, tính tay từ 4 giá trị log) và chênh nhỏ so với SD; n = 4–5, không đủ khẳng định.
5. **Rủi ro – RIME dừng sinh nghiệm khả thi.** Lượt khả thi cuối cùng của RIME ở FE 94/104/99/100 trong khi ngân sách 300; RIME seed 1, 2024: 21 lượt khả thi nhưng chỉ 2 vector khả thi khác nhau (`distinct_feasible_vectors`). Đường "tích lũy lượt khả thi" RIME đi ngang ở 21 từ FE ~104 là thật (trung bình 5 seed, gồm seed 100 = 0), phản ánh RIME đánh giá lại vector trùng/kẹt, **không** phải lỗi vẽ. Hệ quả: ít FE hữu ích hơn; kết quả RIME phụ thuộc cài đặt (ghi chú `trial_note.md` cũng nêu giả thuyết chưa kiểm). Báo cáo chưa nêu điều này như giới hạn.
6. **Rủi ro – Hình `convergence.png`:** (a) bảng phải đọc "TB các seed" nhưng trung bình tính cả seed 100 = 0, nên đường COA (5 seed) và RIME/Hybrid (4 seed có giá trị + 1 số 0) không so sánh được trực tiếp; (b) panel trái không có đường cho seed 100 của RIME/Hybrid và không chú thích; (c) trục y bị cắt ở 75 t, đường COA đầu bị cắt; (d) đường hội tụ bắt đầu ở FE đầu tiên khả thi, không thể hiện giai đoạn infeasible. Bản đồ `route_map.png` chỉ vẽ seed 9999, nơi quần thể ban đầu đã có 4 cá thể khả thi (FE1 khả thi) – seed tốt nhất, dễ gây ấn tượng lạc quan; chưa có ghi chú "chọn seed tốt nhất". Ký hiệu đầu/cuối (tam giác/vuông) không có trong chú giải.
7. **KHÔNG KIỂM ĐƯỢC** – Tính khả thi/fuel của từng vector không chạy lại (không chạy lại evaluator, chỉ đối chiếu log). Chưa chạy lại một seed ngắn để kiểm tái lập (mục D3 trong CHECKLIST còn mở).
8. `python scripts/verify_numbers.py` thoát mã 1: 5 số "chưa truy vết" (đều thuộc `output/step_4_2` và `step_4_3`, `step_4_4`: 3,114; 79.55; 0.0001 ×2; 1,000,000) — **không thuộc STEP 4.5**, nhưng nhóm cần giải thích (D1). `scan_wording.py` chỉ quét `output/**/*.md|docx` + `README.md` (8 file), **không quét `work/step_4_5/*.md`** (trial_note, CHECKLIST), nên 0 hit chưa phủ toàn bộ; tôi grep thủ công thêm: không thấy từ cấm (chỉ có chữ "tiết kiệm" trong dòng checklist phủ định).
9. `CHECKLIST.md` toàn bộ ô "Xong?" còn `[ ]` và cột bằng chứng trống (C2 chưa ghi FE = 300) — hồ sơ chưa hoàn tất theo lệnh 8.
10. `per_seed_logs/` chứa 22 file (bản sao đúng hash với raw_logs/main) + `.gitkeep`; đạt về nội dung.

## 2. Kết quả theo tiêu chí

| # | Tiêu chí | Kết luận | Bằng chứng |
|---|---|---|---|
| 1 | Cùng N = 20, FE ≤ 300 mọi lượt | ĐẠT | `audit45.py`: 22 lượt `len(per_fe)=300`, `fe_used=300`, `population_size=20`; CSV cột population_size/max_fe |
| 2 | Hybrid không dùng nhiều FE hơn COA/RIME | ĐẠT | cả ba 300 FE/lượt (log) |
| 3 | Cùng quần thể khởi tạo mỗi seed (20 vector đầu) | ĐẠT | `audit45.py`: 7/7 cặp (seed, mode) COA = RIME = Hybrid |
| 4 | Số seed khả thi từng thuật toán | ĐẠT (khớp) | COA 5/5, RIME 4/5, Hybrid 4/5; random 0/2 mỗi thuật toán |
| 5 | fuel_t tốt nhất từng lượt | ĐẠT (khớp) | tự tính = `best_fitness` log = CSV (22 lượt, sai lệch < 1e-5) |
| 6 | Mean/SD/Min/Median/Max | ĐẠT (khớp) | COA 60.7679±1.7296, 58.6104/60.5696/62.8085; RIME 66.1133±6.8287, 60.0256/65.9081/72.6114; Hybrid 59.9352±0.8101, 59.0305/59.8556/60.9993 — khớp `summary_table.md` đến 2 chữ số |
| 7 | Số lượt fuel < R01 | ĐẠT (khớp) | COA 1 (58.61), Hybrid 1 (59.03), RIME 0 |
| 8 | fuel/duration/co2 chỉ từ nghiệm khả thi | ĐẠT | script: không có lượt infeasible có fuel; không lượt khả thi có fuel None; bảng để trống ở lượt lỗi |
| 9 | Ghi rõ "ước tính theo mô hình tàu đơn giản" | ĐẠT | `summary_table.md` dòng 3 (bản tiếng Việt; hướng dẫn gợi ý cụm tiếng Anh "estimated fuel under a simplified ship model" — chưa có bản tiếng Anh, lưu ý) |
| 10 | Nêu cách khởi tạo và giới hạn | ĐẠT MỘT PHẦN | có, nhưng thiếu σ, tỷ lệ, quan hệ với R01, giới hạn dữ liệu 1 ngày, n = 5 seed (xem 1.2) |
| 11 | Từ ngữ khẳng định | ĐẠT (trong phạm vi quét) | `scan_wording.py`: 0 hit/8 file; grep thủ công step_4_5 |
| 12 | Không dùng Q-learning/ngoài phạm vi | KHÔNG KIỂM ĐƯỢC đầy đủ | không rà `src/`; không thấy trong log/bảng |
| 13 | Tối thiểu 5 seed, N = 20, FE 300 | ĐẠT | seed 1, 42, 100, 2024, 9999 (informed); random chỉ 2 seed |
| 14 | Bảng sinh từ script, không nhập tay | ĐẠT một phần | số khớp log; không đọc kỹ script; `make_tables_step4_5.py` hiện diện |
| 15 | Hình ảnh đúng dữ liệu | ĐẠT một phần | số trong chú giải (58.61/60.03/59.03, R01 59.554528) khớp log; vấn đề hiểu nhầm ở 1.6 |
| 16 | Cột sóng Hs > 2 m | CHƯA ĐẠT | mục 1.1 |
| 17 | Đối chiếu R01 (RQ3) độc lập | CHƯA ĐẠT | mục 1.2 |
| 18 | Hồ sơ CHECKLIST hoàn tất | CHƯA ĐẠT | mục 1.9 |

## 3. Những điểm có thể sai / rủi ro (tổng hợp)

- (a) Informed ≈ R01: so sánh với R01 thiên lệch; không thể kết luận thuật toán "tìm được tuyến tốt hơn R01" một cách độc lập; chênh 0.5–1 t trong nhiễu của mô hình tàu đơn giản.
- (b) Seed 100 RIME/Hybrid 0 khả thi, tập seed không cân bằng khi tính mean.
- (c) Đường RIME ngang ở 21 là đúng dữ liệu; nguyên nhân là kẹt/trùng vector (2 vector khả thi khác nhau cho 21 lượt) – cần nêu như giới hạn của cài đặt RIME.
- (d) Wave risk 0 = không có dữ liệu sóng (Hs None), không nghĩa là an toàn; không được dùng để nói về tránh sóng.
- (e) Truy vết: các số bảng/hình đều truy được tới log; 5 số chưa truy vết của verify_numbers thuộc các step trước; `runtime_s` rất lớn (≈ 4.500–7.900 s/lượt) phụ thuộc máy, không so sánh được giữa thuật toán ở mức kết luận (random chạy lâu hơn do ít loại sớm).
- Giới hạn bắt buộc nêu cùng kết luận (lệnh 17): 5 seed, 300 FE, N = 20, mô hình tàu đơn giản, dữ liệu một ngày.
