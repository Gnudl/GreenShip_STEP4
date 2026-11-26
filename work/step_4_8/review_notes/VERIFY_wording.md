# VERIFY: quét từ ngữ

- File quét: 7
- Tổng lượt xuất hiện: 31
  - khẳng định mạnh: 24
  - tự khen: 2
  - lỗi đã gặp: 4
  - tính mới tuyệt đối: 1
- LƯU Ý: output/step_4_1/01_Paper_Scope.docx: file đang bị khoá hoặc không mở được; đã đọc bản commit HEAD, không phải bản đang sửa.

| Nhóm | File | Dòng | Từ | Phủ định? | Ngữ cảnh |
| --- | --- | ---: | --- | --- | --- |
| khẳng định mạnh | output\step_4_2\02_Evaluator_Frozen\notes_limits.md | 41 | `Tuyệt đối` | không | * **Tuyệt đối không tuyên bố:** "Thuật toán giúp tiết kiệm nhiên liệu do giảm cản sóng", vì mô hình hiện tại chưa tích hợp hàm truyền thủy động lực họ |
| khẳng định mạnh | output\step_4_2\02_Evaluator_Frozen\notes_limits.md | 47 | `tuyệt đối` | không | * Chỉ số này dùng để so sánh mức độ an toàn hàng hải giữa các thuật toán và tuyến cơ sở, **tuyệt đối không quy đổi chỉ số rủi ro này thành lượng nhiên |
| khẳng định mạnh | output\step_4_2\02_Evaluator_Frozen\notes_limits.md | 51 | `Tuyệt đối` | không | * **Tuyệt đối không tuyên bố:** "Thuật toán tránh cạn", vì dữ liệu hiện tại là đa giác bờ và lục địa, không có dữ liệu độ sâu đáy biển (bathymetry). M |
| khẳng định mạnh | output\step_4_2\02_Evaluator_Frozen\notes_limits.md | 55 | `Tuyệt đối` | không | * **Tuyệt đối không:** Thay thế dữ liệu thiếu bằng 0 hoặc giả định thời tiết êm dịu. |
| khẳng định mạnh | output\step_4_2\02_Evaluator_Frozen\unit_test_report.md | 12 | `100%` | không | * **Số ca vượt qua (PASSED):** **8 / 8 (100%)**. |
| khẳng định mạnh | output\step_4_2\02_Evaluator_Frozen\unit_test_report.md | 23 | `tuyệt đối` | không | / **1** / `test_evaluator_determinism` / **Tính bất biến / Tất định (Determinism)** / Chạy 2 lần độc lập hàm `evaluate_route()` trên tuyến R01 với cùn |
| khẳng định mạnh | output\step_4_2\02_Evaluator_Frozen\unit_test_report.md | 23 | `100%` | không | / **1** / `test_evaluator_determinism` / **Tính bất biến / Tất định (Determinism)** / Chạy 2 lần độc lập hàm `evaluate_route()` trên tuyến R01 với cùn |
| khẳng định mạnh | output\step_4_2\02_Evaluator_Frozen\unit_test_report.md | 28 | `tuyệt đối` | không | / **6** / `test_missing_weather_policy` / **Chính sách dữ liệu thời tiết thiếu / Ngoài biên** / Tuyến nằm ngoài Bounding Box dữ liệu (Thái Bình Dương) |
| khẳng định mạnh | output\step_4_2\02_Evaluator_Frozen\unit_test_report.md | 30 | `100%` | không | / **8** / `test_output_schema_integrity` / **Tính toàn vẹn hợp đồng dữ liệu đầu ra** / Kiểm tra đầy đủ các trường: `feasible`, `distance_nm`, `duratio |
| khẳng định mạnh | output\step_4_3\03_Route_Adapter\test_cases\test_cases_report.md | 18 | `chứng minh` | không | 1. **Kiểm chứng rút gọn R01 (Bước 5):** Ca `TC06_R01_NAIVE_5WP` chứng minh rằng khi rút tuyến R01 từ 9 xuống 5 waypoint trung gian bằng cách bỏ các đi |
| khẳng định mạnh | output\step_4_3\03_Route_Adapter\test_cases\test_cases_report.md | 19 | `chứng minh` | không | 2. **Chính sách dữ liệu thời tiết thiếu (Bước 3):** Ca `TC05_MISSING_WEATHER` chứng minh khi thiếu dữ liệu ERA5/Copernicus, hệ thống trả về `MANDATORY |
| khẳng định mạnh | output\step_4_3\03_Route_Adapter\test_cases\test_cases_report.md | 20 | `tuyệt đối` | không | 3. **Tuân thủ Feasibility-First (Bước 4):** Mọi nghiệm khả thi (`TC01_VALID`, `TC07_MINI_OFFSHORE`) đều có `adapter_fitness < 100`, nhỏ hơn tuyệt đối  |
| khẳng định mạnh | output\step_4_4\04_COA_RIME_Pilot\pilot_analysis.md | 34 | `hoàn toàn` | không | * **Hiện trạng khả thi:** Trong phạm vi thí nghiệm Pilot (`pop = 10`, `max_fe = 60`, `seed = 42`) trên toàn tuyến Hải Phòng – Cái Mép, **chưa có thuật |
| khẳng định mạnh | output\step_4_4\04_COA_RIME_Pilot\pilot_analysis.md | 37 | `hoàn toàn` | không | 2. **Ngân sách FE Pilot quá hạn chế:** Với `pop = 10` và `max_fe = 60`, mỗi thuật toán chỉ thực hiện được 5 thế hệ tiến hóa sau bước khởi tạo (10 FE), |
| khẳng định mạnh | output\step_4_4\04_COA_RIME_Pilot\pilot_analysis.md | 38 | `ưu việt` | có | * **Giới hạn diễn giải:** Vì mới chạy thử nghiệm trên **1 seed duy nhất** với `max_fe = 60` và chưa đạt nghiệm khả thi, kết quả `Hybrid COA–RIME` có ` |
| tự khen | output\step_4_1\01_Paper_Scope.docx | 6 | `chuẩn xác` | không | Nhóm Hải Thần đã hoàn thành các nội dung của STEP 2 và STEP 3, bao gồm việc chuẩn bị nguồn dữ liệu khí tượng hải văn và đường bờ, hoàn thiện hàm đánh  |
| khẳng định mạnh | output\step_4_1\01_Paper_Scope.docx | 9 | `vượt trội` | có | Trung thực với kết quả thực nghiệm: Mọi số liệu công bố phải truy vết được từ nhật ký (log) chạy thực tế. Không tuyên bố tiết kiệm nhiên liệu do tránh |
| khẳng định mạnh | output\step_4_1\01_Paper_Scope.docx | 22 | `hoàn toàn` | không | Bằng chứng thực nghiệm về tuyến trắc địa trực tiếp (Great Circle):
Theo kết quả đo đạc thực nghiệm từ hàm evaluate_route() (nhật ký lưu tại work/step_ |
| lỗi đã gặp | output\step_4_1\01_Paper_Scope.docx | 58 | `PSO` | không | Zis, T. P., Psaraftis, H. N., & Ding, L. (2020).
Ocean Engineering, 213, 107697. / Giảm phát thải khí nhà kính và chi phí nhiên liệu trong vận tải biể |
| khẳng định mạnh | output\step_4_1\01_Paper_Scope.docx | 63 | `Chứng minh` | không | Jia, H., Rao, H., Wen, C., & Mirjalili, S. (2023).
Artif. Intell. Rev., 56(Suppl 2), 1919–1979. / Tối ưu hóa số học liên tục và các bài toán thiết kế  |
| tính mới tuyệt đối | output\step_4_1\01_Paper_Scope.docx | 63 | `chưa từng` | không | Jia, H., Rao, H., Wen, C., & Mirjalili, S. (2023).
Artif. Intell. Rev., 56(Suppl 2), 1919–1979. / Tối ưu hóa số học liên tục và các bài toán thiết kế  |
| tự khen | output\step_4_1\01_Paper_Scope.docx | 63 | `xuất sắc` | không | Jia, H., Rao, H., Wen, C., & Mirjalili, S. (2023).
Artif. Intell. Rev., 56(Suppl 2), 1919–1979. / Tối ưu hóa số học liên tục và các bài toán thiết kế  |
| lỗi đã gặp | output\step_4_1\01_Paper_Scope.docx | 63 | `CEC` | không | Jia, H., Rao, H., Wen, C., & Mirjalili, S. (2023).
Artif. Intell. Rev., 56(Suppl 2), 1919–1979. / Tối ưu hóa số học liên tục và các bài toán thiết kế  |
| lỗi đã gặp | output\step_4_1\01_Paper_Scope.docx | 63 | `CEC` | không | Jia, H., Rao, H., Wen, C., & Mirjalili, S. (2023).
Artif. Intell. Rev., 56(Suppl 2), 1919–1979. / Tối ưu hóa số học liên tục và các bài toán thiết kế  |
| khẳng định mạnh | output\step_4_1\01_Paper_Scope.docx | 64 | `vượt trội` | không | Su, H., Zhao, D., Heidari, A. A., et al. (2023).
Neurocomputing, 532, 183–214. / Tối ưu hóa các bài toán kỹ thuật phức tạp với không gian tìm kiếm đa  |
| lỗi đã gặp | output\step_4_1\01_Paper_Scope.docx | 64 | `CEC` | không | Su, H., Zhao, D., Heidari, A. A., et al. (2023).
Neurocomputing, 532, 183–214. / Tối ưu hóa các bài toán kỹ thuật phức tạp với không gian tìm kiếm đa  |
| khẳng định mạnh | output\step_4_1\01_Paper_Scope.docx | 68 | `Tuyệt đối` | không | Ghi chú phạm vi bắt buộc (Scope Disclaimer):
Mọi câu trả lời cho ba câu hỏi nghiên cứu (RQs) và kết luận trong bài báo chỉ áp dụng trong phạm vi: (1)  |
| khẳng định mạnh | output\step_4_1\01_Paper_Scope.docx | 74 | `vượt trội` | không | Phương án A
(Phương án chính
- Hybrid) / A Hybrid Crayfish–RIME Optimization Approach for Weather-Aware Green Ship Routing / Áp dụng khi: Thuật toán l |
| khẳng định mạnh | output\step_4_1\01_Paper_Scope.docx | 75 | `vượt trội` | có | Phương án B
(Phương án dự phòng
- Framework) / A Weather-Aware Green Ship Routing Framework with Preliminary Metaheuristic Evaluation / Áp dụng khi: T |
| khẳng định mạnh | output\step_4_1\01_Paper_Scope.docx | 75 | `chứng minh` | không | Phương án B
(Phương án dự phòng
- Framework) / A Weather-Aware Green Ship Routing Framework with Preliminary Metaheuristic Evaluation / Áp dụng khi: T |
| khẳng định mạnh | README.md | 81 | `100%` | không | * **Kiểm thử bất biến:** `work/step_4_2/tests/test_frozen_evaluator.py` đạt **8/8 PASSED (100%)**. |