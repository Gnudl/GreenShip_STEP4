# CHECKLIST STEP 4.5 – Thực nghiệm sơ bộ phục vụ abstract

> Nguồn: `Huong_dan_STEP4_Nop_Abstract_iCDID2027_Nhom_Hai_Than.docx`, mục STEP 4.5 (03–05/12/2026, phụ trách Thùy, Nguyệt).
> Quy tắc: chỉ tick `[x]` khi đã điền ô "Bằng chứng" bằng đường dẫn file thật. Chưa có file thì để `[ ]`.
> Lệnh áp dụng: [RULES_AGENT.md](../../RULES_AGENT.md) (17 lệnh).

## A. Yêu cầu nguyên văn của Thầy

**Mục tiêu:** có số liệu thực từ bài toán tuyến tàu để quyết định abstract được phép đưa ra mức kết luận nào. Các thí nghiệm chỉ mang tính thăm dò, chưa đủ để khẳng định ưu thế thống kê tổng quát.

| # | Yêu cầu (Bước trong hướng dẫn) | Xong? | Bằng chứng (đường dẫn file) |
|---|---|:---:|---|
| 1 | **Bước 1.** Cố định cùng dữ liệu, cùng budget FE, cùng xử lý ràng buộc cho các thuật toán | [ ] | |
| 2 | **Bước 2.** Lưu từng seed và cả nghiệm khả thi lẫn không khả thi | [ ] | |
| 3 | **Bước 2.** Không lấy fuel nhỏ từ tuyến cắt đất làm bằng chứng tiết kiệm | [ ] | |
| 4 | **Bước 3.** Xuất bảng thống kê thăm dò (Mean/Std/Min/Median/Max nếu có nhiều seed) | [ ] | |
| 5 | **Bước 3.** Có ít nhất một bản đồ so sánh các tuyến khả thi | [ ] | |
| 6 | **Bước 4.** Mọi bảng tổng hợp tái tạo được từ log gốc bằng script, không nhập tay số liệu | [ ] | |
| 7 | **Bước 5.** Ghi rõ "estimated fuel under a simplified ship model" (công suất cố định) | [ ] | |
| 8 | **Bước 5.** Không tuyên bố tiết kiệm nhiên liệu do tránh sóng | [ ] | |
| 9 | **Sản phẩm.** `05_Preliminary_Results.csv` hoặc `.xlsx` | [ ] | |
| 10 | **Sản phẩm.** Log từng seed (`per_seed_logs/`) | [ ] | |
| 11 | **Sản phẩm.** Đồ thị hội tụ và bản đồ tương ứng (`convergence.png`, `route_map.png`) | [ ] | |
| 12 | **Điều kiện hoàn thành.** Số liệu đều có nguồn từ file chạy thực nghiệm, tái lập được, diễn giải đúng giới hạn mô hình | [ ] | |

## B. Ràng buộc từ các bước trước (đã chốt, không tự đổi)

| # | Ràng buộc | Xong? | Bằng chứng |
|---|---|:---:|---|
| 13 | Dùng evaluator đã đóng băng, tag `evaluator-frozen-v1` | [ ] | |
| 14 | Dùng adapter tag `adapter-v1` (nếu sửa adapter phải ghi rõ và tạo tag mới) | [ ] | |
| 15 | Dùng COA, RIME, Hybrid từ `src/algorithms/`; Hybrid không nhận nhiều FE hơn COA/RIME | [ ] | |
| 16 | 6 chỉ tiêu bắt buộc có trong bảng: Feasibility %, estimated fuel_t, duration_h, co2_t, chỉ số rủi ro sóng Hs > 2 m, Runtime s | [ ] | |
| 17 | Có đối chiếu với tuyến tham chiếu R01 (RQ3), dùng log `work/step_4_3/logs/r01_eval.json` | [ ] | |
| 18 | Tối thiểu 5 seed (kế hoạch 4.1: 1, 42, 100, 2024, 9999) | [ ] | |

## C. Điểm lệch cần quyết định TRƯỚC khi chạy chính thức

| # | Vấn đề | Quyết định | Ghi chú |
|---|---|---|---|
| C1 | `01_Paper_Scope.docx` ghi quần thể **N = 20**, nhưng Pilot 4.4 chạy **N = 10** | [x] dùng N = 20 (khớp bảng cấu hình tối thiểu của Thầy và file 4.1); Pilot 4.4 dùng N = 10 nên đã ghi chú lệch cấu hình | Cần thống nhất một giá trị cho cả 3 thuật toán |
| C2 | Ngân sách FE: 4.1 ghi 300 (thử nhanh) đến 500–1000 | [ ] chọn FE = ___ | Phải căn cứ thời gian đo thực tế mỗi FE |
| C3 | Khởi tạo quần thể: ngẫu nhiên toàn vùng hay có kiểm soát quanh tuyến khả thi | [ ] đã chọn: có kiểm soát (người dùng đồng ý 2026-11-26) + một đợt ngẫu nhiên để báo tỷ lệ khả thi | Phải ghi rõ trong báo cáo |
| C4 | `init_population` đã được thêm vào 3 thuật toán (mặc định `None`) | [ ] commit kèm ghi chú thay đổi | Lệnh 10 |
| C5 | Thời gian chạy: ước tính cần đo từ lần chạy thử (`work/step_4_5/raw_logs/trial_*.json`) | [ ] | Lệnh 2: đo trước, nói sau |

## D. Cổng chốt trước khi gắn tag `preliminary-results-v1`

| # | Cổng | Xong? | Bằng chứng |
|---|---|:---:|---|
| D1 | `python scripts/verify_numbers.py` chạy xong, mọi số "chưa truy vết" đã được giải thích | [ ] | `work/step_4_8/review_notes/VERIFY_numbers.md` |
| D2 | `python scripts/scan_wording.py` không còn lượt vi phạm thật | [ ] | `work/step_4_8/review_notes/VERIFY_wording.md` |
| D3 | Chạy lại 1 seed ngắn cho cùng kết quả (tái lập) | [ ] | |
| D4 | Agent kiểm tra độc lập chạy xong, báo cáo có mục "điểm có thể sai" | [ ] | `work/step_4_8/review_notes/audit_report_step4_5.md` |
| D5 | Không còn mục "bắt buộc sửa" chưa xử lý | [ ] | |
| D6 | README cập nhật, tag Git đã tạo và push | [ ] | |

## E. Cách diễn giải được phép

- Trình bày là kết quả **thăm dò**: số seed, số FE, quần thể và cách khởi tạo phải ghi cạnh mỗi bảng.
- Nếu hybrid không hơn, hoặc chưa có tuyến khả thi, ghi đúng như vậy.
- Nhiên liệu và CO₂ là **ước tính theo mô hình tàu đơn giản** (công suất cố định), không phải số liệu vận hành.
- Chỉ so sánh `fuel_t`, `duration_h`, `co2_t` giữa các **nghiệm khả thi**.
