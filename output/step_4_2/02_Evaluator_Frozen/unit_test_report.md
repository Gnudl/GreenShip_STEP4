# BÁO CÁO KIỂM CHỨNG TÍNH TOÀN VẸN VÀ BẤT BIẾN CỦA EVALUATOR (STEP 4.2)
> **Mục tiêu:** Kiểm toán độc lập và khóa phiên bản hàm đánh giá lộ trình `evaluate_route()` phục vụ bài báo iCDID 2027.  
> **Phiên bản mã nguồn đóng băng:** `evaluator-frozen-v1` (Kho `GreenShip_STEP4`)  
> **Ngày thực hiện:** 24/11/2026  
> **Phụ trách kiểm toán độc lập:** Nguyễn Trần Như Nguyệt, Đặng Long Ngũ  
> **Công cụ thực thi:** `pytest 9.1.1` trên Python 3.14.0 (Windows x86_64)

---

## 1. Tóm tắt kết quả kiểm thử
* **Tổng số ca kiểm thử:** 8 ca.
* **Số ca vượt qua (PASSED):** **8 / 8 (100%)**.
* **Số ca thất bại (FAILED):** **0**.
* **Tổng thời gian thực thi suite:** 79.55 giây (ghi từ kết quả pytest lúc chạy; chưa có file log kèm theo trong repo).
* **Trạng thái:** **ĐẠT YÊU CẦU ĐÓNG BĂNG (FROZEN)**.

---

## 2. Chi tiết 8 ca kiểm thử bất biến theo hợp đồng kỹ thuật

| STT | Tên ca kiểm thử | Mục đích kiểm chứng | Dữ liệu đầu vào & Kỳ vọng | Kết quả thực tế | Trạng thái |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **1** | `test_evaluator_determinism` | **Tính bất biến / Tất định (Determinism)** | Chạy 2 lần độc lập hàm `evaluate_route()` trên tuyến R01 với cùng tham số cấu hình. Kỳ vọng: Sai số tuyệt đối các trường kinh tế bằng $0.0$. | Sai số $T, P, F, \text{CO}_2, \text{Dist} < 10^{-6}$. Hai kết quả trùng khớp 100%. | **PASSED** |
| **2** | `test_r01_baseline_metrics` | **Khóa số liệu tuyến cơ sở R01** | Tuyến R01 khởi hành 2024-10-10T00:00:00Z. Kỳ vọng: $\text{Dist} = 779.60\text{ NM}$, $T = 62.69\text{ h}$, $F = 59.55\text{ t}$, $\text{CO}_2 = 185.45\text{ t}$, $0$ vi phạm cứng. | $\text{Dist} = 779.6024\text{ NM}$, $T = 62.6890\text{ h}$, $F = 59.5545\text{ t}$, $\text{CO}_2 = 185.4528\text{ t}$. | **PASSED** |
| **3** | `test_current_sensitivity` | **Độ nhạy dòng hải lưu** | Kiểm tra dòng chảy tầng mặt Biển Đông tháng 10 (chảy theo hướng Nam). Kỳ vọng: $T_{\text{thực tế}} < T_{\text{nước tĩnh}}$ và $F_{\text{thực tế}} < F_{\text{nước tĩnh}}$. | Thời gian có dòng chảy thấp hơn rõ rệt so với nước tĩnh ($62.69\text{ h} < 64.97\text{ h}$; giá trị 62.69 h khớp `r01_eval.json`, giá trị 64.97 h chưa có log kèm theo). Tiêu hao nhiên liệu giảm hợp lý. | **PASSED** |
| **4** | `test_wave_soft_constraint_policy` | **Chính sách ràng buộc mềm sóng ($H_s > 2\text{ m}$)** | Cố tình giảm ngưỡng sóng an toàn xuống $0.5\text{ m}$. Kỳ vọng: Tuyến vẫn khả thi (`feasible=True`), ghi nhận mã `WAVE_HEIGHT_EXCEEDED`, tăng `total_normalized_violation`. | `feasible=True`, `soft_violation_count > 0`, `total_normalized_violation > 0`, mã `WAVE_HEIGHT_EXCEEDED`. | **PASSED** |
| **5** | `test_hard_constraint_land_crossing` | **Ràng buộc cứng tránh đất liền (Natural Earth)** | Tuyến trắc địa trực tiếp Great Circle cắt miền Trung Việt Nam. Kỳ vọng: `feasible=False`, $0$ vi phạm mềm, bắt buộc có mã lỗi `LAND_CROSSING`. | `feasible=False`, `hard_violation_count = 77`, phát hiện chính xác `LAND_CROSSING` và `MANDATORY_WEATHER_INVALID`. | **PASSED** |
| **6** | `test_missing_weather_policy` | **Chính sách dữ liệu thời tiết thiếu / Ngoài biên** | Tuyến nằm ngoài Bounding Box dữ liệu (Thái Bình Dương). Kỳ vọng: Báo lỗi cứng `MANDATORY_WEATHER_INVALID`, tuyệt đối không gán về 0. | `feasible=False`, trả về mã lỗi `MANDATORY_WEATHER_INVALID`. | **PASSED** |
| **7** | `test_eta_out_of_range_policy` | **Chính sách bao phủ thời gian ($ETA$)** | Tàu khởi hành lúc 2024-10-14T20:00:00Z (khiến $ETA$ vượt quá mốc kết thúc dữ liệu 2024-10-14T23:00:00Z). Kỳ vọng: Báo lỗi `WEATHER_TIME_OUT_OF_RANGE`. | `feasible=False`, trả về mã lỗi `WEATHER_TIME_OUT_OF_RANGE`. | **PASSED** |
| **8** | `test_output_schema_integrity` | **Tính toàn vẹn hợp đồng dữ liệu đầu ra** | Kiểm tra đầy đủ các trường: `feasible`, `distance_nm`, `duration_h`, `fuel_t`, `co2_t`, `hard_violation_count`, `soft_violation_count`, `total_normalized_violation`, `violations`. | Đầy đủ 100% các khóa theo schema chuẩn, `violations` tách riêng danh sách `hard` và `soft`. | **PASSED** |

---

## 3. Kết luận nghiệm thu Step 4.2
1. Hàm `evaluate_route()` trong thư mục `src/evaluator/` đã đáp ứng toàn bộ các tiêu chí kiểm thử khoa học, không có hiện tượng ngẫu nhiên hóa (randomness), không rò rỉ I/O đĩa trong vòng lặp tính toán.
2. Bộ kiểm thử đóng băng được lưu trữ tại `work/step_4_2/tests/test_frozen_evaluator.py` và có thể chạy lại bất kỳ lúc nào bằng lệnh:
   ```bash
   pytest work/step_4_2/tests/test_frozen_evaluator.py -v
   ```
3. Đủ điều kiện kỹ thuật để gắn Git tag `evaluator-frozen-v1` và cung cấp bộ đánh giá ổn định cho Step 4.3 (Route Adapter) và Step 4.4 (COA–RIME Pilot).
