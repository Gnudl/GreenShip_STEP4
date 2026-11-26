# BÁO CÁO KIỂM TOÁN ĐỘC LẬP — STEP 4.4 (04_COA_RIME_PILOT)
**Đề tài NCKH GreenShip – Step 4 (Hội nghị Quốc tế iCDID 2027)**  
**Đơn vị thực hiện:** AI-Agent-Check (Kiểm toán viên Độc lập)  
**Ngày kiểm toán:** 26/11/2026  
**Kho lưu trữ đối soát:** `c:\Users\Admin\OneDrive\Desktop\Bao_Cao_NCKH\step4` và `c:\Users\Admin\OneDrive\Desktop\Bao_Cao_NCKH\step3`  
**Kết luận nghiệm thu:** **PASSED (ĐẠT CHUẨN KIỂM TOÁN)**

---

## I. PHẠM VI VÀ CĂN CỨ KIỂM TOÁN

1. **Tài liệu hướng dẫn gốc:** `Huong_dan_STEP4_Nop_Abstract_iCDID2027_Nhom_Hai_Than.docx` (Mục IV – STEP 4.4: *Tạo phiên bản hybrid tối thiểu*).
2. **Mã nguồn và cấu hình kiểm tra:**
   - `src/algorithms/common.py`, `src/algorithms/coa.py`, `src/algorithms/rime.py`, `src/algorithms/hybrid.py`, `src/algorithms/__init__.py`
   - `src/adapter/route_adapter.py`
   - `src/configs/pilot_config.yaml` và `output/step_4_4/04_COA_RIME_Pilot/configs/pilot_config.yaml`
   - `work/step_4_4/pilot_logs/test_hybrid_pilot.py`
3. **Nhật ký và báo cáo thực nghiệm đối chiếu:**
   - `output/step_4_4/04_COA_RIME_Pilot/pilot_exploration.csv`
   - `output/step_4_4/04_COA_RIME_Pilot/fe_audit_log.csv`
   - `work/step_4_4/pilot_logs/pilot_full_results.json`
   - `output/step_4_4/04_COA_RIME_Pilot/pilot_analysis.md`
   - `output/step_4_4/04_COA_RIME_Pilot/code_tag.txt` (`hybrid-pilot-v1`, commit `205934e`)

---

## II. KIỂM TRA MÃ NGUỒN, CẤU HÌNH VÀ KIỂM THỬ TỰ ĐỘNG

### 1. Kiểm tra phạm vi (Không dùng Q-learning)
* **Kết quả:** **ĐẠT**.
* Quét toàn bộ thư mục `step4/src/` không phát hiện bất kỳ thành phần Q-learning hay Q-table nào.
* Trong `src/configs/pilot_config.yaml` và `output/step_4_4/04_COA_RIME_Pilot/configs/pilot_config.yaml` (hai tệp giống hệt nhau): `q_learning_enabled: false`.
* Docstring và thiết kế trong `src/algorithms/hybrid.py` tuân thủ đúng yêu cầu hybrid tối thiểu không Q-learning.

### 2. Kiểm tra tính nguyên vẹn của COA và RIME từ Step 3
* **Kết quả:** **ĐẠT**.
* Đối chiếu `difflib` giữa `step3/src/optimizers/{common.py, coa.py, rime.py}` và `step4/src/algorithms/{common.py, coa.py, rime.py}` cho **0 dòng khác biệt** (giống nhau 100%).
* `src/algorithms/hybrid.py` import và tái sử dụng trực tiếp các toán tử gốc: `summer_resort`, `competition`, `foraging` từ `.coa` và `soft_rime_search`, `hard_rime_puncture` từ `.rime`.

### 3. Kiểm tra quy tắc chia nhóm và chia sẻ `best-so-far` trong `hybrid.py`
* **Kết quả:** **ĐẠT**.
* **Quy tắc chia nhóm:** Rõ ràng và đối xứng với `coa_ratio = 0.5`: `n_coa = 5` cá thể đầu (`0..4`) dùng toán tử COA, `5` cá thể sau (`5..9`) dùng toán tử RIME.
* **Quy tắc chia sẻ nghiệm tốt nhất:** Quần thể 10 cá thể được khởi tạo chung (10 FE) để xác định `best_solution` và `best_fitness`. Trong mỗi thế hệ `t`:
  - Nhóm COA chạy trên `X[0..4]`, nhận `best_solution` hiện tại làm `X_cave` và `X_food`, và cập nhật ngay `best_solution`/`best_fitness` nếu có cải thiện.
  - Nhóm RIME chạy trên `X[5..9]`, nhận ngay `best_solution` mới nhất (đã bao gồm cập nhật từ nhóm COA trong cùng thế hệ `t`) cho `soft_rime_search` và `hard_rime_puncture`, đồng thời cập nhật `best_solution`/`best_fitness` cho thế hệ `t+1`.
* **Công bằng ngân sách:** Cả 3 thuật toán đều chạy với `population_size = 10`, `max_fe = 60`, `seed = 42`, cùng hàm mục tiêu và dùng chung cơ chế `CountedObjective`.

### 4. Kiểm tra đếm FE và kiểm thử đơn vị (`test_hybrid_pilot.py`)
* **Kết quả:** **ĐẠT**.
* Trong `CountedObjective` (`src/algorithms/common.py`), mỗi lần gọi `objective(x)` kiểm tra `self.fe >= self.budget` trước khi tăng `self.fe += 1` và ghi nhận `history_fe`, `history_best`.
* Cả `optimize_coa`, `optimize_rime` và `optimize_hybrid_coa_rime` đều kiểm tra `if objective.fe >= max_fe: break` trước mọi lần đánh giá cá thể, không có FE ẩn.
* Thực thi lại `pytest work/step_4_4/pilot_logs/test_hybrid_pilot.py -v`: **3/3 PASSED** (`test_clipping_bounds`, `test_fe_budget_strict_equality_and_no_overflow`, `test_seed_reproducibility`).

---

## III. ĐỐI CHIẾU CHÉO SỐ LIỆU THỰC NGHIỆM (100% KHỚP LOG GỐC)

Kiểm toán viên đã chạy script đối chiếu độc lập giữa `pilot_exploration.csv`, `fe_audit_log.csv`, `pilot_full_results.json` và `pilot_analysis.md`:

| Thuật toán | Seed | FE (`fe_audit_log` / JSON / CSV) | `feasible` | `best_adapter_fitness` (CSV / JSON / FE log cuối) | `distance_nm` (CSV / JSON) | `fuel_t` (CSV / JSON) | `duration_h` (CSV / JSON) | `co2_t` (CSV / JSON) | `hard_violations` (CSV / JSON) | `total_runtime_s` (CSV / JSON) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **COA** | 42 | 60 / 60 (1..60) | False | `1001115.0518` | `1505.179365` | `119.596781` | `125.891348` | `372.424375` | 43 | `358.531` |
| **RIME** | 42 | 60 / 60 (1..60) | False | `1002211.4888` | `1148.879662` | `90.395565` | `95.153226` | `281.49179` | 49 | `389.099` |
| **Hybrid_COA_RIME** | 42 | 60 / 60 (1..60) | False | `1001113.3123` | `1331.227094` | `105.600308` | `111.158219` | `328.839361` | 22 | `404.103` |

* **Kiểm tra chuỗi `best_so_far`:** Trong cả `fe_audit_log.csv` (180 dòng = 60 dòng × 3 thuật toán) và `pilot_full_results.json`, chuỗi `history_best` khớp 100% từng bước FE `1..60` và giảm đơn điệu không tăng.
* **Kiểm tra bảng trong `pilot_analysis.md`:** Toàn bộ số liệu làm tròn (2 chữ số thập phân cho cự ly, nhiên liệu, thời gian, CO₂, runtime; 4 chữ số thập phân cho fitness) khớp chính xác với `pilot_exploration.csv` và `pilot_full_results.json`.

---

## IV. KIỂM TRA NGÔN NGỮ KHOA HỌC VÀ TÍNH TRUNG THỰC (`pilot_analysis.md`)

* **Tuân thủ luật Thận trọng Ngôn ngữ Khoa học:** **ĐẠT**.
  - Không sử dụng từ ngữ khẳng định/xác định quá mức chứng cứ (`chứng minh được`, `chắc chắn`, `tuyệt đối`, `100% thành công`...).
  - Cụm từ *"ưu việt hơn"* chỉ được dùng theo nghĩa phủ định/giới hạn: *"không đủ cơ sở để khẳng định Hybrid ưu việt hơn"*.
* **Ghi nhận trung thực kết quả Pilot:** **ĐẠT**.
  - Báo cáo nêu rõ cả 3 thuật toán đều chưa tìm được nghiệm khả thi (`feasible = False`) với cấu hình Pilot `pop = 10`, `max_fe = 60`, `seed = 42`.
  - Nêu rõ ghi chú không dùng `fuel_t`, `duration_h`, `co2_t` của các nghiệm chưa khả thi làm bằng chứng tiết kiệm nhiên liệu.
  - Phân tích hợp lý 2 nguyên nhân kỹ thuật: (1) không gian tìm kiếm rộng `[105..111°E, 9..22°N]` với `D = 10` và hành lang ven biển/cửa vịnh hẹp khi khởi tạo ngẫu nhiên đều; (2) ngân sách `60 FE` với `pop = 10` chỉ tương ứng 5 thế hệ tiến hóa sau khởi tạo.

### Ghi chú kỹ thuật nhỏ (không ảnh hưởng kết quả PASS)
1. **Cách diễn giải `hard_violations` giữa 2 file log:** Trong `fe_audit_log.csv`, cột `hard_violations` (ví dụ `1`, `2`, `1` ở nghiệm tốt nhất) phản ánh `n_viol_segs` (số đoạn cắt đất) do bật `early_reject_land = True` trong quá trình tối ưu; còn trong `pilot_exploration.csv` (`43`, `49`, `22`), giá trị này là `hard_violation_count` khi đánh giá đầy đủ nghiệm tốt nhất cuối cùng (`early_reject_land = False` trong `final_route_evaluation`). Sự khác biệt này là hợp lệ theo thiết kế, cần lưu ý để tránh hiểu nhầm khi đọc chéo 2 file.
2. **Hệ số phạt cự ly:** Trong `route_adapter.py` dòng 301, `norm_viol = round(float(n_viol_segs) + 0.0001 * dist_nm, 6)` và sau đó hàm `compute_feasibility_first_fitness` nhân với `100.0` (nên đóng góp vào fitness là `0.01 * dist_nm`). Mô tả trong `pilot_analysis.md` là phù hợp với `norm_viol` của `RouteAdapter`.

---

## V. KẾT LUẬN VÀ KIẾN NGHỊ CHO STEP 4.5

* **Trạng thái STEP 4.4:** **PASSED** — Đáp ứng đầy đủ 6 bước và sản phẩm bắt buộc `04_COA_RIME_Pilot` theo hướng dẫn của Giảng viên hướng dẫn.
* **Khuyến nghị triển khai STEP 4.5:** Tiếp tục chạy đa seed (tối thiểu 5 seeds) với ngân sách FE lớn hơn (ví dụ `300–500 FE`) hoặc thu hẹp/bổ sung thí nghiệm trên mini-case ngoài khơi hợp lệ như đã dự kiến trong hướng dẫn, để kiểm chứng khả năng sinh tuyến khả thi (`feasible = True`) trước khi chốt phương án Abstract ở STEP 4.6.
