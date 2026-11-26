# VERIFY: đối chiếu số liệu

- File nguồn quét: 69
- Số liệu kiểm: 350
- Chưa truy vết được: 5 (cần người kiểm xem tay; có thể là số suy ra hoặc số tham khảo)

| File | Dòng | Số | Ngữ cảnh |
| --- | ---: | --- | --- |
| output\step_4_2\02_Evaluator_Frozen\notes_limits.md | 20 | `3,114` | / **Hệ số phát thải $\text{CO}_2$** / `co2_emission_factor_t_per_t_fuel`/ 3,114 / t$\text{CO}_2$/t-fuel / Hệ số chuyển đổi phát thải theo hư |
| output\step_4_2\02_Evaluator_Frozen\unit_test_report.md | 14 | `79.55` | * **Tổng thời gian thực thi suite:** 79.55 giây (ghi từ kết quả pytest lúc chạy; chưa có file log kèm theo trong repo). |
| output\step_4_3\03_Route_Adapter\adapter\README.md | 13 | `0.0001` | - v2: số vi phạm tính theo số đoạn cắt đất, mức nghiêm trọng cộng thêm `0.0001 * distance_nm`. |
| output\step_4_3\03_Route_Adapter\test_cases\test_cases_report.md | 5 | `1,000,000` | > **Quy tắc xếp hạng:** Feasibility-First (`feasible=True` dùng `fuel_t`; `feasible=False` dùng `1,000,000 + 1000*hard + 100*norm_viol`) |
| output\step_4_4\04_COA_RIME_Pilot\pilot_analysis.md | 25 | `0.0001` | * Sau khi hiệu chỉnh `RouteAdapter` để phạt phân cấp theo số đoạn cắt đất và cự ly tuyến (`0.0001 * distance_nm`), fitness tốt nhất của ba t |