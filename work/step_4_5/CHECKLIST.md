# CHECKLIST STEP 4.5 – Thực nghiệm sơ bộ phục vụ abstract

> Nguồn: `Huong_dan_STEP4_Nop_Abstract_iCDID2027_Nhom_Hai_Than.docx`, mục STEP 4.5 (03–05/12/2026, phụ trách Thùy, Nguyệt).
> Quy tắc: chỉ tick `[x]` khi đã điền ô "Bằng chứng" bằng đường dẫn file thật. Lệnh áp dụng: [RULES_AGENT.md](../../RULES_AGENT.md).
> Cập nhật 26/11/2026 20:10. Mọi đường dẫn tính từ thư mục `step4/`.

## A. Yêu cầu của Thầy

| # | Yêu cầu | Xong? | Bằng chứng |
|---|---|:---:|---|
| 1 | Cùng dữ liệu, cùng FE, cùng xử lý ràng buộc cho các thuật toán | [x] | `scripts/run_step4_5_main.py`; 20 vector đầu giống nhau giữa 3 thuật toán (agent kiểm tra: `work/step_4_8/review_notes/audit_report_step4_5.md`) |
| 2 | Lưu từng seed, cả nghiệm khả thi lẫn không khả thi | [x] | `output/step_4_5/per_seed_logs/` (21 file, có vector từng FE) |
| 3 | Không lấy fuel của tuyến cắt đất làm bằng chứng tiết kiệm | [x] | `output/step_4_5/summary_table.md` (chỉ tính nghiệm khả thi) |
| 4 | Bảng Mean/Std/Min/Median/Max | [x] | `output/step_4_5/summary_stats.csv`, `summary_stats_common_seeds.csv`, `summary_table.md` |
| 5 | Ít nhất một bản đồ so sánh các tuyến khả thi | [x] | `output/step_4_5/route_map.png` |
| 6 | Bảng tái tạo được từ log gốc bằng script | [x] | `scripts/make_tables_step4_5.py` (agent kiểm tra tự tính lại, khớp) |
| 7 | Ghi "estimated fuel under a simplified ship model" | [x] | `output/step_4_5/summary_table.md`, mục "Lưu ý khi đọc" |
| 8 | Không tuyên bố tiết kiệm nhiên liệu do tránh sóng | [x] | `work/step_4_8/review_notes/VERIFY_wording.md` |
| 9 | `05_Preliminary_Results.csv` | [x] | `output/step_4_5/05_Preliminary_Results.csv` |
| 10 | Log từng seed | [x] | `output/step_4_5/per_seed_logs/` |
| 11 | Đồ thị hội tụ và bản đồ | [x] | `output/step_4_5/convergence.png`, `route_map.png` |
| 12 | Số liệu có nguồn, tái lập được, diễn giải đúng giới hạn | [x] | Chạy lại Hybrid informed seed 42: 300/300 FE giống log gốc (`work/step_4_5/raw_logs/repro/repro_comparison.json`). Mới kiểm 1 lượt trong 21 |

## B. Ràng buộc từ các bước trước

| # | Ràng buộc | Xong? | Bằng chứng |
|---|---|:---:|---|
| 13 | Evaluator đóng băng, tag `evaluator-frozen-v1` | [x] | Xem lệnh `git diff evaluator-frozen-v1 HEAD -- src/evaluator` (ghi ở báo cáo) |
| 14 | Adapter tag `adapter-v2` | [x] | `output/step_4_3/03_Route_Adapter/code_tag.txt` |
| 15 | Hybrid không nhận nhiều FE hơn đối chứng | [x] | Cả 21 lượt dùng đúng 300 FE (`summary_table.md`, `per_seed_logs/`) |
| 16 | 6 chỉ tiêu: Feasibility %, fuel_t, duration_h, co2_t, rủi ro sóng Hs > 2 m, runtime_s | [x] | `05_Preliminary_Results.csv` (runtime bị ảnh hưởng bởi chạy song song) ; Hs đo lại: `work/step_4_5/raw_logs/posthoc_wave_check.csv` |
| 17 | Đối chiếu với R01 (RQ3) | [x] | Cột "Số lượt có fuel < R01" trong `summary_table.md` (kèm lưu ý khởi tạo gần R01) |
| 18 | Tối thiểu 5 seed (1, 42, 100, 2024, 9999) | [x] | `05_Preliminary_Results.csv` |

## C. Quyết định đã chốt

| # | Vấn đề | Quyết định |
|---|---|---|
| C1 | N | [x] N = 20 theo bảng cấu hình tối thiểu của Thầy; Pilot 4.4 dùng N = 10 nên đã ghi chú lệch |
| C2 | FE | [x] 300 FE mỗi lượt |
| C3 | Khởi tạo | [x] informed (một nửa quần thể quanh 5 đỉnh lấy từ R01) cho nhóm chính; random cho nhóm phụ |
| C4 | `init_population` thêm vào 3 thuật toán | [x] commit `21b4447` |
| C5 | Đo thời gian | [x] `work/step_4_5/trial_note.md`; thời gian từng lượt trong `05_Preliminary_Results.csv` |

## D. Cổng chốt trước khi gắn tag `preliminary-results-v1`

| # | Cổng | Xong? | Bằng chứng |
|---|---|:---:|---|
| D1 | `verify_numbers.py` chạy, số chưa truy vết đã giải thích | [x] | Các số còn lại thuộc 4.2–4.4: `3,114` (số thập phân kiểu Việt), `79.55` (chưa có log), `0.0001` và `1,000,000` (hằng số trong code) |
| D2 | `scan_wording.py` không còn lượt vi phạm | [x] | `work/step_4_8/review_notes/VERIFY_wording.md` |
| D3 | Chạy lại một lượt cho cùng kết quả | [x] | `work/step_4_5/raw_logs/repro/repro_comparison.json` (vector, fitness, cờ khả thi giống 300/300; lịch sử best-so-far giống) |
| D4 | Agent kiểm tra độc lập, có mục "điểm có thể sai" | [x] | `work/step_4_8/review_notes/audit_report_step4_5.md` |
| D5 | Không còn mục bắt buộc sửa chưa xử lý | [x] | 6 điểm của agent kiểm tra đã xử lý: Hs đo lại, ghi chú khởi tạo, bảng seed chung, ghi chú RIME, chú thích hình, phạm vi quét từ ngữ và cụm tiếng Anh |
| D6 | README cập nhật, tag đã tạo và push | [x] | Tag `preliminary-results-v1`; README mục Step 4.5 |

## E. Cách diễn giải được phép
- Trình bày là kết quả **thăm dò**: số seed, số FE, quần thể và cách khởi tạo ghi cạnh mỗi bảng.
- Nếu hybrid không hơn thì ghi đúng như vậy.
- Nhiên liệu và CO₂ là ước tính theo mô hình tàu đơn giản (công suất cố định).
- Chỉ so sánh `fuel_t`, `duration_h`, `co2_t` giữa các nghiệm khả thi.
