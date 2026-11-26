# BỘ NHỚ LƯU TRỮ VÀ TỔNG HỢP TIẾN ĐỘ ĐỀ TÀI GREENSHIP STEP 4
> **Tài liệu:** Cache ngữ cảnh cuộc trò chuyện, tiến độ kỹ thuật và bộ nhớ làm việc.  
> **Thời điểm lập:** 2026-11-25T12:10:00+07:00  
> **Kho lưu trữ Git:** https://github.com/Gnudl/GreenShip_STEP4.git (Branch main)  
> **Hội nghị mục tiêu:** iCDID 2027 – International Conference on Development and Integration in the Digital Era  
> **Hạn nộp Abstract:** 2026-12-10 (Mục tiêu nộp: 2026-12-09)  
> **Giảng viên hướng dẫn:** Nguyễn Hải Yến  

---

## 1. THÀNH VIÊN VÀ PHÂN CÔNG ĐỘC LẬP
* **Đặng Long Ngũ (Trưởng nhóm):** Tích hợp kỹ thuật, Route Adapter (Step 4.3), COA/RIME/Hybrid (Step 4.4), kiểm soát FE và runtime.
* **Nguyễn Trần Như Nguyệt:** Khóa và kiểm chứng Evaluator (Step 4.2), độc lập kiểm toán nhật ký FE và đối chiếu số liệu của Ngũ (Independent Audit).
* **Nguyễn Phương Thùy:** Tổng hợp tài liệu khoa học, chạy thực nghiệm đối chứng 5 seeds (Step 4.5), vẽ đồ thị hội tụ và bản đồ đối chiếu, chắp bút Abstract v1 (Step 4.7).

---

## 2. NGUYÊN TẮC KHOA HỌC BẮT BUỘC
1. **Đúng hạn quan trọng hơn cầu toàn:** Abstract có phạm vi vừa phải, số liệu rõ ràng, kiểm chứng được.
2. **Trung thực với kết quả thực nghiệm:** Mọi số liệu công bố phải truy vết được từ log chạy thực tế.
3. **Không tuyên bố vượt quá mô hình:**
   - Không tuyên bố tiết kiệm nhiên liệu do giảm cản sóng (vì công suất máy cố định).
   - Không gọi tránh đất liền là tránh cạn (vì thiếu độ sâu bathymetry).
   - Không gọi ngưỡng sóng 2m là vận hành thực tế (chỉ là ngưỡng rủi ro giả định).
4. **Tự chủ tri thức khoa học:** Không sao chép nguyên văn suy diễn của AI.
5. **Thận trọng ngôn ngữ khoa học (Không khẳng định khi chưa chứng minh):** Tuyệt đối không dùng các từ ngữ mang tính xác định tuyệt đối hoặc khẳng định chắc chắn (như *"chứng minh được"*, *"chắc chắn"*, *"tuyệt đối"*, *"luôn luôn"*, *"sẽ giảm còn..."*, *"ưu việt hơn"*) khi chưa có kết quả thực nghiệm hoặc kiểm định thống kê trực tiếp; thay bằng ngôn ngữ ước tính/thăm dò có kiểm soát (*"trong phạm vi ca thử"*, *"dự kiến"*, *"cần đo kiểm thực tế"*).

---

## 3. TỔNG KẾT STEP 4.1: KHÓA PHẠM VI BÀI BÁO (PAPER SCOPE)
* **Trạng thái:** **HOÀN THÀNH & ĐÃ KIỂM TOÁN (PASS 100%)**
* **Sản phẩm chốt:** [output/step_4_1/01_Paper_Scope.docx](./output/step_4_1/01_Paper_Scope.docx)
* **Bảng kiểm toán mô-đun:** [work/step_4_1/module_inventory.md](./work/step_4_1/module_inventory.md) (47/47 domain tests PASSED, commit efccce5).
* **3 Câu hỏi nghiên cứu (RQs):**
  - **RQ1:** Tích hợp COA và RIME với hàm đánh giá lộ trình có ràng buộc địa lý và thời tiết để sinh ra tuyến khả thi.
  - **RQ2:** So sánh hiệu năng Hybrid COA–RIME vs COA/RIME độc lập dưới cùng ngân sách FE trong thí nghiệm thăm dò.
  - **RQ3:** So sánh nghiệm khả thi của optimizer với tuyến tham chiếu ven biển R01 về thời gian, nhiên liệu và CO2.
* **Minh chứng tuyến đối chứng:**
  - Tuyến Great Circle trực tiếp: Cự ly 612.40 NM, easible: False, 76 vi phạm cứng (LAND_CROSSING cắt miền Trung Việt Nam). Log: [work/step_4_3/logs/great_circle_eval.json](./work/step_4_3/logs/great_circle_eval.json).
  - Tuyến tham chiếu R01: Cự ly 779.60 NM, easible: True, 0 vi phạm cứng, nhiên liệu 59.55 t, thời gian 62.69 h, CO2 185.45 t. Log: [work/step_4_3/logs/r01_eval.json](./work/step_4_3/logs/r01_eval.json).
* **Hai phương án tiêu đề:**
  - Phương án A (Chính - Hybrid): *A Hybrid Crayfish–RIME Optimization Approach for Weather-Aware Green Ship Routing*
  - Phương án B (Dự phòng - Framework): *A Weather-Aware Green Ship Routing Framework with Preliminary Metaheuristic Evaluation*
* **7 tài liệu khoa học rà soát:** Zis (2020), Wang (2019), Bialystocki (2016), Vettor (2016), Zaccone (2018), Jia (2023), Su (2023).

---

## 4. TỔNG KẾT STEP 4.2: KHÓA MÔ HÌNH ĐÁNH GIÁ (EVALUATOR FROZEN)
* **Trạng thái:** **HOÀN THÀNH & ĐÃ KIỂM TOÁN (PASS 100%)**
* **Tag Git chính thức:** evaluator-frozen-v1
* **Mã nguồn đóng băng:** [src/evaluator/](./src/evaluator/) (evaluator.py, 
oute_geometry.py, weather.py, constraints.py, map_domain.py, 
esult_table.py, __init__.py).
* **Cấu hình đóng băng:** [src/configs/](./src/configs/) và [output/step_4_2/02_Evaluator_Frozen/configs/](./output/step_4_2/02_Evaluator_Frozen/configs/) (scenario.yaml, ship.json, step2_scenario.yaml).
* **Bộ kiểm thử bất biến:** [work/step_4_2/tests/test_frozen_evaluator.py](./work/step_4_2/tests/test_frozen_evaluator.py) đạt **8/8 PASSED (100%)** trong 79.55s.
* **Thời gian thực thi 1 FE:** Đo đạc lặp lại 10 lần trên tuyến R01:
  - **Mean: 10.21 giây / FE** (Min: 10.14s, Max: 10.31s, Std: 47.76 ms).
  - Điểm nghẽn: Kiểm tra đa giác đất liền chiếm **92.2%** (9.52s), nội suy thời tiết chiếm **7.8%** (0.80s), tính cơ học chiếm **<0.1%** (1.1 ms).
* **Ngân sách FE:** Đề xuất  = 300$ cho Pilot (Step 4.4) và  = 300 \to 500$ cho Benchmark (Step 4.5). Cơ chế ngắt sớm (Early Rejection) các tuyến cắt đất liền trong ~50 ms sẽ giúp giảm mạnh thời gian thực tế.
* **Tài liệu nghiệm thu đã bàn giao:**
  1. [code_tag.txt](./output/step_4_2/02_Evaluator_Frozen/code_tag.txt)
  2. [unit_test_report.md](./output/step_4_2/02_Evaluator_Frozen/unit_test_report.md)
  3. [
untime_benchmark.txt](./output/step_4_2/02_Evaluator_Frozen/runtime_benchmark.txt)
  4. [
otes_limits.md](./output/step_4_2/02_Evaluator_Frozen/notes_limits.md)
  5. [
untime_profiling.json](./work/step_4_2/logs/runtime_profiling.json)

---

## 5. KẾT QUẢ KIỂM TOÁN TỪ AI-AGENT REVIEWER ĐỘC LẬP
* Báo cáo thẩm định lưu tại: [work/step_4_8/review_notes/audit_report_step4_1_and_4_2.md](./work/step_4_8/review_notes/audit_report_step4_1_and_4_2.md)
* **Kết luận:** Cả Step 4.1 và Step 4.2 đều đạt **OFFICIALLY PASSED (100% compliant)**.
* **Khuyến nghị cho Step 4.3:** Tích hợp cơ chế Early Rejection vào Route Adapter để loại sớm các tuyến cắt đất ở bước hình học, tiết kiệm 92% CPU; sẵn sàng phương án mini-case ngoài khơi (Vũng Tàu – Quy Nhơn).

---

## 6. LỘ TRÌNH TRIỂN KHAI CÁC BƯỚC TIẾP THEO
* **Step 4.3 (Hạn 30/11):** Route Adapter & Feasibility Pipeline (dapter-v1).
* **Step 4.4 (Hạn 03/12):** COA & RIME Pilot (hybrid-pilot-v1).
* **Step 4.5 (Hạn 05/12):** Preliminary Results 5 seeds (preliminary-results-v1).
* **Step 4.6 (Hạn 06/12):** Quyết định chọn phương án bài báo A hay B.
* **Step 4.7 (Hạn 07/12):** Hoàn thành Abstract Draft v1 (200–250 từ).
* **Step 4.8 (Hạn 08/12):** Hoàn thiện Abstract Final (bstract-final-v1).
* **Step 4.9 (Hạn 09/12):** Nộp bài chính thức trước hạn chót 10/12/2026.


---

## 7. QUY TẮC LÀM VIỆC CHO AGENT (17 LỆNH)
Toàn văn tại [RULES_AGENT.md](./RULES_AGENT.md). Tóm tắt nhóm: (1) bằng chứng: mọi số có file nguồn, đo trước nói sau, không ghi đè log; (2) trung thực: báo lỗi trước, không tự chấm điểm, ghi nguyên kết quả xấu, giữ luật ngôn ngữ; (3) quy trình: checklist từ hướng dẫn, không đường tắt, nêu rõ thay đổi, không ngoài phạm vi, hỏi khi cần chọn; (4) kiểm tra độc lập: tự chạy lại, tìm lỗi chứ không xác nhận, người viết không tự kiểm; (5) hướng nghiên cứu: gắn với RQ, nêu giới hạn kết luận.
