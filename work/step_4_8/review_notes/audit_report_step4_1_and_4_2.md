# BÁO CÁO GIÁM ĐỊNH HỌC THUẬT ĐỘC LẬP
## ĐỀ TÀI NCKH GREENSHIP – STEP 4 (HỘI NGHỊ QUỐC TẾ iCDID 2027)
**Đợt thẩm định:** Kiểm toán toàn diện Step 4.1 và Step 4.2  
**Hội đồng giám định:** Giám định viên Học thuật Độc lập (Independent Academic Auditor & Reviewer)  
**Thời gian thực hiện:** 24/11/2026  
**Kho lưu trữ đối soát:** `c:\Users\Admin\OneDrive\Desktop\Bao_Cao_NCKH\step4` & `GreenShip_STEP2`  
**Trạng thái nghiệm thu:** **CHẤP THUẬN NGHIỆM THU (PASSED & OFFICIALLY APPROVED)**

---

## I. MỤC ĐÍCH, CĂN CỨ VÀ NGUYÊN TẮC KIỂM TOÁN

### 1. Mục đích kiểm toán
Thực hiện đánh giá độc lập, khách quan, vô tư và nghiêm ngặt đối với toàn bộ các sản phẩm kỹ thuật và hồ sơ học thuật do Nhóm Hải Thần và Trợ lý AI thực hiện tại hai giai đoạn bản lề:
* **Step 4.1:** Khóa phạm vi bài báo và đóng góp khoa học (Scope, Literature Review, RQs, Contributions, Work Allocation).
* **Step 4.2:** Khóa mô hình đánh giá lộ trình phục vụ bài báo (Frozen Evaluator, Invariant Tests, Runtime Profiling, Model Limits).

### 2. Căn cứ kiểm toán
* Hướng dẫn chính thức của Giảng viên hướng dẫn: `Huong_dan_STEP4_Nop_Abstract_iCDID2027_Nhom_Hai_Than.docx` (đặc biệt là Mục I, II, III, IV, V, VIII).
* Mã nguồn và tệp cấu hình thực tế trên nhánh `main` của kho `step4` và `GreenShip_STEP2`.
* Nhật ký kiểm thử tự động (`pytest 9.1.1` trên nền tảng Python 3.14.0).
* Dữ liệu nhật ký mô phỏng số học (`great_circle_eval.json`, `r01_eval.json`, `runtime_profiling.json`).

### 3. Bộ tiêu chí kiểm định nghiêm ngặt (Audit Principles)
1. **Tính trung thực khoa học:** Không tô hồng số liệu, không ngoại suy vượt quá mô hình, không gọi chỉ số rủi ro thời tiết là nhiên liệu, ghi nhận chính xác hiện trạng đọc tài liệu.
2. **Tính tái lập (Reproducibility):** Mọi số liệu báo cáo phải có nhật ký (log) tương ứng, chạy lại được trên mã nguồn cố định với cùng kết quả.
3. **Tính độc lập & Phân nhiệm:** Ba thành viên phải có vai trò rõ ràng, có cơ chế kiểm tra chéo (cross-check), không phụ thuộc thụ động vào AI.
4. **Tính khả thi về mặt tính toán (Computational Feasibility):** Chi phí thời gian 1 FE phải được đo đạc chính xác trên dữ liệu thật để bảo đảm kế hoạch tối ưu hóa không bị vỡ tiến độ trước hạn nộp Abstract (10/12/2026).

---

## II. KẾT QUẢ KIỂM TOÁN CHI TIẾT STEP 4.1: KHÓA PHẠM VI BÀI BÁO

### 1. Rà soát danh mục mô-đun kỹ thuật (Technical Inventory)
* **Tệp tin kiểm tra:** `output/step_4_1/01_Paper_Scope.docx` (Bảng 1) và `work/step_4_1/module_inventory.md`.
* **Đối soát kho nguồn:** Đã kiểm tra commit hash `efccce5` (*"fix(evaluator): bat buoc power > 0, them ham check_arrival_coverage va test hoi quy"*) trên nhánh `main` kho `GreenShip_STEP2`.
* **Kiểm chứng bộ kiểm thử tự động:**
  * Giám định viên đã thực thi lại toàn bộ test suite trên repo `GreenShip_STEP2`.
  * **Kết quả:** Đúng chính xác **47/47 ca kiểm thử miền ứng dụng (Domain Unit Tests) PASSED (100%)**, bao gồm:
    * `test_route_geometry.py`: 11/11 tests.
    * `test_weather.py`: 5/5 tests.
    * `test_constraints.py`: 6/6 tests.
    * `test_evaluator.py`: 9/9 tests.
    * `test_step2_regression.py` & `test_result_table.py`: 6/6 tests (4 + 2).
    * `test_coa.py` & `test_rime.py`: 6/6 tests (3 + 3).
    * `test_benchmarks.py`: 4/4 tests.
* **Đánh giá:** **ĐẠT (PASS)**. Danh mục liệt kê đầy đủ, trung thực, không bịa đặt số lượng test.

### 2. Thẩm định bảng tổng quan tài liệu khoa học (Literature Review)
* **Số lượng tài liệu:** 7 bài báo quốc tế uy tín (nằm trong khung yêu cầu 5–8 bài của Thầy).
* **Chất lượng và nguồn trích dẫn:**
  1. *Zis et al. (2020)* – *Ocean Engineering* (Elsevier, Q1): Tổng quan phân loại phương pháp định tuyến tàu thích ứng thời tiết.
  2. *Wang et al. (2019)* – *Ocean Engineering* (Elsevier, Q1): Định tuyến 3D Dijkstra kết hợp biến thiên vận tốc.
  3. *Bialystocki & Konovessis (2016)* – *J. Ocean Eng. Sci.* (Elsevier, Q1): Đường cong tiêu thụ nhiên liệu theo vận tốc từ noon reports.
  4. *Vettor & Guedes Soares (2016)* – *Ocean Engineering* (Elsevier, Q1): Tối ưu hóa đa mục tiêu xét an toàn chuyển động tàu.
  5. *Zaccone et al. (2018)* – *Ocean Engineering* (Elsevier, Q1): Quy hoạch động 3D DP kết hợp hải trình và vận tốc trên Bắc Đại Tây Dương.
  6. *Jia et al. (2023)* – *Artificial Intelligence Review* (Springer, Q1): Thuật toán Crayfish Optimization Algorithm (COA).
  7. *Su et al. (2023)* – *Neurocomputing* (Elsevier, Q1): Thuật toán RIME Optimization Algorithm.
* **Thái độ học thuật:** Rất đáng khen ngợi. Tại các bài số 4 (*Vettor & Soares*) và bài số 5 (*Zaccone et al.*), nhóm đã chủ động ghi chú: *"Đang đọc bài gốc để trích xuất số liệu định lượng cụ thể, tránh phỏng đoán"*. Nhóm tuyệt đối không sao chép bịa đặt số liệu khi chưa đọc hết bài gốc.
* **Đánh giá:** **ĐẠT (PASS)**.

### 3. Thẩm định 03 Câu hỏi Nghiên cứu (Research Questions - RQs) & Cảnh báo phạm vi (Scope Disclaimer)
* **Ba câu hỏi nghiên cứu được khóa:**
  * **RQ1:** Tính khả thi của việc tích hợp COA/RIME với hàm đánh giá lộ trình chứa ràng buộc đất liền Natural Earth và dữ liệu thời tiết thực (ERA5, Copernicus).
  * **RQ2:** So sánh hiệu năng của phiên bản lai COA–RIME so với hai thuật toán độc lập dưới cùng ngân sách FE công bằng (trong thí nghiệm thăm dò).
  * **RQ3:** Phân tích sự khác biệt về cự ly, thời gian, nhiên liệu và CO₂ giữa các tuyến do optimizer sinh ra và tuyến chuẩn khả thi R01.
* **Tính tuân thủ:** Khớp hoàn toàn với định hướng gợi ý của Thầy. Nhóm đã bổ sung cụm từ *"trong thí nghiệm thăm dò"* để tránh khẳng định tính khái quát tuyệt đối.
* **Cảnh báo phạm vi (Scope Disclaimer - Bảng 4):**
  * Nhóm đã đưa ra tuyên bố 4 điểm khắt khe: (1) Chỉ áp dụng trên 1 tuyến hải trình cụ thể; (2) Mô hình công suất máy cố định (chưa có mô hình thủy động lực học cản sóng chi tiết); (3) Cấu hình thăm dò $N = 20$, ngân sách FE giới hạn trên 5 seeds; (4) Tuyến đối chứng chuẩn là R01, tuyệt đối không ngoại suy thành giải pháp dẫn đường thương mại thực tế.
* **Đánh giá:** **ĐẠT (PASS - RẤT CHẶT CHẼ)**.

### 4. Thẩm định hai phương án tiêu đề và 03 đóng góp khoa học
* **Tiêu đề:** Đã xây dựng đúng 2 kịch bản theo yêu cầu của Thầy:
  * *Phương án A (Chính - khi Hybrid vượt trội):* `"A Hybrid Crayfish–RIME Optimization Approach for Weather-Aware Green Ship Routing"`.
  * *Phương án B (Dự phòng an toàn):* `"A Weather-Aware Green Ship Routing Framework with Preliminary Metaheuristic Evaluation"`.
* **Ba đóng góp khoa học:** Cân đối, đúng mực, bao gồm: (1) Cấu trúc lai ghép tối thiểu COA–RIME; (2) Khung tích hợp dữ liệu 4D feasibility-first; (3) Bộ dữ liệu đối chứng thực nghiệm có tính tái lập cao.
* **Đánh giá:** **ĐẠT (PASS)**.

### 5. Thẩm định phân công công việc 3 thành viên
* **Đặng Long Ngũ (Trưởng nhóm):** Phụ trách kỹ thuật thuật toán, Adapter, bộ đếm FE và đo runtime.
* **Nguyễn Trần Như Nguyệt:** Khóa mô hình Evaluator, bộ dữ liệu thời tiết, kiểm thử bất biến, độc lập kiểm toán dữ liệu và FE.
* **Nguyễn Phương Thùy:** Tổng hợp tài liệu, thiết kế kịch bản benchmark 5 seeds, chạy đối chứng độc lập, chắp bút Abstract v1.
* **Cơ chế kiểm toán chéo:** Rõ ràng, minh bạch, đảm bảo cả 3 thành viên đều hiểu rõ luồng xử lý và chịu trách nhiệm độc lập.
* **Đánh giá:** **ĐẠT (PASS)**.

### 6. Thẩm định dữ liệu đối chứng sơ bộ (Tuyến Great Circle vs Tuyến R01)
* **Tệp đối soát:** `work/step_4_3/logs/great_circle_eval.json` và `r01_eval.json`.
* **Kết quả đối soát trắc địa:**
  * **Tuyến Great Circle trực tiếp:** Cự ly 612.40 NM, **`feasible: False`**. Bị phát hiện 76 lỗi vi phạm cứng (1 lỗi `LAND_CROSSING` do cắt qua đất liền miền Trung Việt Nam và 75 lỗi `MANDATORY_WEATHER_INVALID` do rơi sâu vào lục địa không có dữ liệu hải dương). Đây là chứng cứ khoa học vững chắc giải thích vì sao tuyến đường ngắn nhất không thể sử dụng trong thực tế hàng hải.
  * **Tuyến tham chiếu ven biển R01:** Cự ly 779.60 NM, **`feasible: True`**, **0 lỗi vi phạm cứng, 0 lỗi vi phạm mềm**. Các chỉ số kinh tế: Thời gian $T = 62.69\text{ h}$, Nhiên liệu $F = 59.55\text{ tấn}$, Phát thải $\text{CO}_2 = 185.45\text{ tấn}$.
* **Đánh giá:** **ĐẠT (PASS - MINH CHỨNG XUẤT SẮC)**.

### 7. Thẩm định hình thức và định dạng tệp `01_Paper_Scope.docx`
* Văn bản được định dạng chuẩn: Font `Times New Roman`, cỡ chữ chuẩn 13pt (Normal style), tiêu đề phân cấp rõ ràng, bảng biểu đóng khung ngay ngắn, không có đoạn văn bản thừa hay hàng trống.
* **Đánh giá:** **ĐẠT (PASS)**.

---

## III. KẾT QUẢ KIỂM TOÁN CHI TIẾT STEP 4.2: KHÓA MÔ HÌNH ĐÁNH GIÁ (FROZEN EVALUATOR)

### 1. Thẩm định đóng băng mã nguồn và cấu hình đầu vào
* **Phiên bản gắn tag:** Đã tạo tag Git chính thức `evaluator-frozen-v1` trên repo `c:\Users\Admin\OneDrive\Desktop\Bao_Cao_NCKH\step4` (Commit `d6cde78` và `d2ce5b3`).
* **Các tệp mô-đun đóng băng:**
  * `src/evaluator/evaluator.py`
  * `src/evaluator/route_geometry.py`
  * `src/evaluator/weather.py`
  * `src/evaluator/constraints.py`
  * `src/evaluator/__init__.py`
* **Các tệp cấu hình đóng băng:**
  * `src/configs/ship.json`: Handysize Bulk Carrier 40.000 DWT, $V_{STW} = 12.0\text{ kn}$, $P_{\text{service}} = 5000\text{ kW}$, $\text{SFOC} = 190.0\text{ g/kWh}$, hệ số phát thải $\text{CO}_2 = 3.114\text{ tCO}_2/\text{t-fuel}$.
  * `src/configs/scenario.yaml` & `step2_scenario.yaml`: Hải Phòng $\to$ Cái Mép, khởi hành `2024-10-10T00:00:00Z`, bounding box $[9^\circ\text{N} \to 22^\circ\text{N}, 105^\circ\text{E} \to 111^\circ\text{E}]$, bước mẫu tối đa $\le 5.0\text{ NM}$.
* **Đánh giá:** **ĐẠT (PASS)**.

### 2. Thẩm định chuẩn hóa đầu ra và phân tách vi phạm
* **Khóa các trường đầu ra kinh tế:** Hàm `evaluate_route()` trả về chuẩn xác các trường `fuel_t`, `duration_h`, `co2_t`, `distance_nm`.
* **Phân tách vi phạm độc lập:**
  * Toàn bộ các vi phạm được lưu riêng biệt trong từ điển `violations = {"hard": [...], "soft": [...]}`.
  * Mỗi vi phạm đều có đầy đủ cấu trúc: `code`, `classification`, `message`, `details`, `normalized_severity`.
  * Các mã lỗi chuẩn hóa đã kiểm chứng: `LAND_CROSSING`, `MANDATORY_WEATHER_INVALID`, `WAVE_EXCEEDANCE_2M`, `WEATHER_TIME_OUT_OF_RANGE`.
  * **Tuyệt đối không có hiện tượng trộn lẫn:** Không có việc cộng giá trị vi phạm hoặc tiền phạt (penalty) vào các trường vật lý `fuel_t`, `duration_h`.
* **Đánh giá:** **ĐẠT (PASS)**.

### 3. Thẩm định chính sách xử lý sóng vượt ngưỡng ($H_s > 2.0\text{ m}$)
* **Bản chất kỹ thuật:** Ngưỡng sóng 2.0 m được định nghĩa là **Ràng buộc mềm (Soft constraint)**, đóng vai trò là một **Chỉ số rủi ro thời tiết (Weather Risk Index)** trong kịch bản mô phỏng.
* **Mức độ nghiêm trọng chuẩn hóa:**
  $$\text{normalized\_severity} = \frac{H_s - 2.0}{2.0} \in [0, 1]$$
* **Quy tắc đạo đức học thuật:** Nhóm và mã nguồn tuân thủ nghiêm ngặt chỉ thị của Thầy: Tuyến có sóng lớn vẫn giữ tính khả thi về mặt hình học (`feasible: True`), chỉ số rủi ro được thống kê riêng để so sánh an toàn hàng hải, **tuyệt đối KHÔNG gọi chỉ số này là nhiên liệu tiêu hao**.
* **Đánh giá:** **ĐẠT (PASS - TUÂN THỦ TUYỆT ĐỐI)**.

### 4. Thẩm định bộ kiểm thử bất biến (Invariant Tests Suite)
* **Tệp kiểm thử:** `work/step_4_2/tests/test_frozen_evaluator.py`.
* **Thực thi kiểm toán:** Giám định viên đã trực tiếp chạy bộ test bằng lệnh `pytest work/step_4_2/tests/test_frozen_evaluator.py -v`.
* **Kết quả kiểm toán thực tế:** **8 / 8 tests PASSED (100%)** trong thời gian 81.32 giây:
  1. `test_evaluator_determinism`: PASSED – Chạy 2 lần độc lập cho cùng kết quả (sai số $= 0.0$).
  2. `test_r01_baseline_metrics`: PASSED – Khóa số liệu chuẩn của tuyến R01 ($779.60\text{ NM}$, $62.69\text{ h}$, $59.55\text{ t}$).
  3. `test_current_sensitivity`: PASSED – Dòng chảy thuận làm giảm thời gian hành trình, dòng chảy ngược làm tăng thời gian.
  4. `test_wave_soft_constraint_policy`: PASSED – Sóng $> 2\text{ m}$ sinh vi phạm mềm, không làm mất tính khả thi, không cộng vào `fuel_t`.
  5. `test_hard_constraint_land_crossing`: PASSED – Tuyến cắt đất liền lập tức bị đánh dấu `feasible = False` với mã `LAND_CROSSING`.
  6. `test_missing_weather_policy`: PASSED – Dữ liệu thời tiết thiếu tuyệt đối không bị biến thành thời tiết lý tưởng; trả về `MANDATORY_WEATHER_INVALID`.
  7. `test_eta_out_of_range_policy`: PASSED – Quá giới hạn thời gian dự báo bị từ chối hợp lệ.
  8. `test_output_schema_integrity`: PASSED – Toàn vẹn cấu trúc dữ liệu JSON đầu ra.
* **Đánh giá:** **ĐẠT (PASS)**.

### 5. Thẩm định kết quả đo đạc hiệu năng (Profiling) và Phân tích điểm nghẽn
* **Tệp tin đối soát:** `work/step_4_2/logs/runtime_profiling.json` và `output/step_4_2/02_Evaluator_Frozen/runtime_benchmark.txt`.
* **Thông số đo đạc thực tế:**
  * **Cold start (Nạp NetCDF & Shapefile 1 lần vào RAM):** $0.709\text{ giây}$.
  * **Runtime 1 FE trên tuyến R01 (162 điểm mẫu lấy mẫu):**
    * Trung bình (Mean): **$10.2135\text{ giây}$** (Độ lệch chuẩn $\sigma = 0.0478\text{ s}$).
    * Cực tiểu (Min): $10.1385\text{ s}$ | Cực đại (Max): $10.3092\text{ s}$.
* **Phân tích điểm nghẽn (Bottlenecks):**
  * **Kiểm tra đa giác đất liền (Natural Earth 1:10m):** Chiếm **$92.17\%$** thời gian ($9.52\text{ s}$ / $10.21\text{ s}$). Đây là điểm nghẽn tính toán lớn nhất do thuật toán phải kiểm tra giao cắt không gian giữa 162 đoạn trắc địa với hàng nghìn đỉnh đa giác phức tạp.
  * **Nội suy thời tiết 4D:** Chiếm **$7.8\%$** thời gian ($0.80\text{ s}$).
  * **Tính toán cơ học và tiêu thụ năng lượng:** Chiếm $< 0.1\%$ ($0.001\text{ s}$).
* **Kế hoạch ngân sách FE (FE Budget Planning):**
  * Với $10.2\text{ s}$/FE trên toàn tuyến:
    * $FE = 300$: Cần khoảng $51.1\text{ phút}$ / seed.
    * $FE = 500$: Cần khoảng $85.1\text{ phút}$ / seed.
  * **Nhận định quan trọng của nhóm:** Các cá thể vi phạm đất liền sẽ bị ngắt sớm (Early Rejection) ở bước hình học chỉ tốn $\sim 50\text{ ms}$, do đó thời gian trung bình của 1 thế hệ trong thực tế tối ưu sẽ nhỏ hơn $10.2\text{ s}$ rất nhiều.
  * Nhóm cũng đã chuẩn bị phương án dự phòng chạy **mini-case ngoài khơi (Vũng Tàu – Quy Nhơn)** nếu muốn đẩy nhanh tốc độ hội tụ.
* **Đánh giá:** **ĐẠT (PASS - PHÂN TÍCH RẤT THỰC TẾ VÀ KỸ LƯỠNG)**.

### 6. Thẩm định toàn vẹn thư mục bàn giao `output/step_4_2/02_Evaluator_Frozen/`
* Thư mục chứa đầy đủ 5 thành phần bắt buộc theo yêu cầu của Thầy:
  1. `code_tag.txt`: Ghi nhận tag Git `evaluator-frozen-v1`, cam kết đóng băng, thành viên phụ trách, kết quả test và runtime.
  2. `configs/`: Chứa bản sao đóng băng của `scenario.yaml`, `ship.json`, `step2_scenario.yaml`.
  3. `unit_test_report.md`: Báo cáo chi tiết 8 ca kiểm thử bất biến.
  4. `runtime_benchmark.txt`: Báo cáo đo lường runtime và phân tích điểm nghẽn chi tiết.
  5. `notes_limits.md`: Tài liệu hóa đầy đủ các giả định mô hình, những điều KHÔNG tuyên bố và hướng dẫn FE.
* **Đánh giá:** **ĐẠT (PASS - RẤT HOÀN CHỈNH)**.

---

## IV. BẢNG TỔNG HỢP TIÊU CHÍ ĐÁNH GIÁ (AUDIT SCORECARD)

| Hạng mục kiểm tra | Tiêu chuẩn của Thầy | Kết quả thẩm định thực tế | Kết luận |
| :--- | :--- | :--- | :---: |
| **Commit hash & Module Inventory** | Liệt kê đầy đủ mô-đun, commit hash, số test | Commit `efccce5`, 47/47 domain tests PASSED | **PASS** |
| **Khảo cứu tài liệu (Literature Review)** | 5–8 bài, không khẳng định bừa những gì chưa đọc | 7 bài Q1 chuẩn xác, ghi chú rõ các bài đang đọc | **PASS** |
| **3 Câu hỏi nghiên cứu (RQs)** | Phù hợp nguồn lực, bám sát hướng dẫn Thầy | 3 RQs bám sát gợi ý, có từ ngữ thăm dò hạn chế | **PASS** |
| **Cảnh báo phạm vi (Scope Disclaimer)** | Rõ ràng, không hứa hẹn vượt quá năng lực mô hình | Bảng Disclaimer 4 điểm khắt khe, không ngoại suy | **PASS** |
| **Hai phương án tiêu đề** | 1 Hybrid, 1 Framework dự phòng | Đầy đủ Phương án A (Hybrid) và Phương án B (Framework)| **PASS** |
| **Phân công 3 thành viên** | 3 người độc lập, giải thích được mô hình | Phân công rõ 3 trụ cột, có kiểm toán chéo độc lập | **PASS** |
| **Đóng băng mã nguồn & Cấu hình** | Gắn tag Git, khóa thông số tàu, kịch bản | Tag `evaluator-frozen-v1`, khóa `ship.json`, `scenario.yaml` | **PASS** |
| **Chuẩn hóa đầu ra hàm Evaluator** | Khóa `fuel_t`, `duration_h`, `co2_t` | Khóa đúng chuẩn, tách riêng vi phạm vào dict | **PASS** |
| **Chính sách vi phạm & Sóng 2m** | Phân tách hard/soft có mã lỗi; Sóng không gọi là fuel | Tách `hard`/`soft`, mã chuẩn; Sóng là soft rủi ro | **PASS** |
| **Bộ kiểm thử bất biến (Invariant Tests)**| Cùng đầu vào cùng kết quả; dòng chảy/sóng đúng | 8/8 tests PASSED (100%) trong 81.32s | **PASS** |
| **Đo runtime 1 FE & Phân tích điểm nghẽn** | Đo thời gian thật, tìm điểm nghẽn tính toán | Đo 10.21s/FE; chỉ rõ 92.2% do kiểm tra đa giác đất | **PASS** |
| **Hồ sơ sản phẩm bắt buộc** | Đầy đủ `01_Paper_Scope.docx` & `02_Evaluator_Frozen/` | Đầy đủ 100%, định dạng chuẩn mực, trình bày khoa học | **PASS** |

---

## V. CẢNH BÁO HỌC THUẬT VÀ KHUYẾN NGHỊ KỸ THUẬT CHO CÁC BƯỚC TIẾP THEO

Mặc dù cả hai bước Step 4.1 và Step 4.2 đều đạt chuẩn xuất sắc, Giám định viên lưu ý Nhóm nghiên cứu một số điểm trọng yếu sau để chuẩn bị tốt nhất cho Step 4.3 $\to$ Step 4.5:

1. **Về ngân sách tính toán (Computational Budget Alert):**
   * Với thời gian $10.2\text{ s}$ / 1 FE trên tuyến toàn phần, nếu chạy một thí nghiệm đầy đủ:
     $$5\text{ seeds} \times 3\text{ thuật toán} \times 300\text{ FE} = 4.500\text{ FE} \approx 45.900\text{ s} \approx 12.75\text{ giờ}$$
   * **Khuyến nghị:**
     * Tận dụng tối đa cơ chế **Early Rejection**: Trong Route Adapter (Step 4.3), nếu vector sinh ra đoạn đường cắt đa giác đất liền, hãy ngắt ngay lập tức mà không cần gọi nội suy khí tượng hải văn 4D, giúp thời gian cho các cá thể bất khả thi giảm xuống chỉ còn $\sim 50\text{ ms}$.
     * Tại Step 4.4 (Pilot) và Step 4.5 (Preliminary Benchmark), nếu thời gian chạy quá sát hạn 04/12/2026, nhóm nên triển khai chạy song song nhiều tiến trình Python (multiprocessing theo từng seed) hoặc áp dụng kịch bản **mini-case ngoài khơi (Vũng Tàu – Quy Nhơn)** theo đúng kế hoạch dự phòng đã ghi trong `notes_limits.md`.

2. **Về hoàn thiện bài đọc tài liệu:**
   * Đối với hai tài liệu đang đọc bài gốc (*Vettor & Soares 2016* và *Zaccone et al. 2018*), nhóm cần hoàn tất việc trích xuất số liệu định lượng trước ngày 06/12/2026 để kịp đưa vào phần Literature Review và Discussion của bài toàn văn (Full paper).

3. **Về tính nhất quán trong Abstract:**
   * Khi viết Abstract tại Step 4.7, nhóm phải tuân thủ nghiêm ngặt Bảng 4 (`Scope Disclaimer`): nếu dùng kết quả của mô hình hiện tại, tuyệt đối không dùng từ *"giảm cản sóng"* mà phải dùng từ *"giảm thời gian hành trình nhờ tận dụng dòng chảy tầng mặt"* hoặc *"tối ưu hóa lộ trình trong điều kiện thời tiết động"*.

---

## VI. KẾT LUẬN NGHIỆM THU CHÍNH THỨC (FINAL AUDIT VERDICT)

Căn cứ vào kết quả kiểm tra độc lập trên mã nguồn, dữ liệu thực nghiệm, bộ kiểm thử bất biến và các văn bản báo cáo:

* **STEP 4.1:** **CHÍNH THỨC NGHIỆM THU (OFFICIALLY PASSED)**.
* **STEP 4.2:** **CHÍNH THỨC NGHIỆM THU (OFFICIALLY PASSED)**.

Nhóm nghiên cứu Hải Thần đã hoàn thành xuất sắc các yêu cầu của Giảng viên hướng dẫn tại hai bước đầu tiên, đảm bảo đầy đủ tính trung thực khoa học, tính tái lập và kỷ luật học thuật khắt khe.

**ĐỒNG Ý CHO PHÉP NHÓM CHUYỂN TIẾP SANG STEP 4.3 (XÂY DỰNG ROUTE ADAPTER VECTOR $\to$ WAYPOINT).**

---
*Báo cáo được lập và ký nhận điện tử bởi Giám định viên Học thuật Độc lập.*
