# BẢNG KIỂM TOÁN MÔ-ĐUN KỸ THUẬT (STEP 2 & STEP 3 INVENTORY)
> **Mục tiêu:** Rà soát và khóa hiện trạng mã nguồn trước khi tích hợp vào bài toán định tuyến hải trình tại STEP 4.  
> **Kho lưu trữ nguồn:** `GreenShip_STEP2`  
> **Commit mốc khóa mã nguồn:** `efccce5` (*"fix(evaluator): bat buoc power > 0, them ham check_arrival_coverage va test hoi quy"*)  
> **Ngày kiểm toán:** 23/11/2026  
> **Người thực hiện:** Cả nhóm Hải Thần (Đặng Long Ngũ, Nguyễn Trần Như Nguyệt, Nguyễn Phương Thùy)

---

## 1. Danh mục các mô-đun kỹ thuật đã nghiệm thu

| STT | Mô-đun kỹ thuật | Tệp tin mã nguồn | Tệp tin kiểm thử | Trạng thái Unit Tests | Vai trò tại STEP 4 |
| :---: | :--- | :--- | :--- | :---: | :--- |
| 1 | **Hình học & Trắc địa** | `src/route_geometry.py` | `tests/test_route_geometry.py` | 10/10 PASSED | Tính khoảng cách Great Circle, phân đoạn $\le 5$ NM, kiểm tra cắt đất. |
| 2 | **Động cơ thời tiết 4D** | `src/weather.py` | `tests/test_weather.py` | 5/5 PASSED | Đọc NetCDF ERA5 & CMEMS, nội suy không gian - thời gian thực. |
| 3 | **Ràng buộc an toàn hàng hải** | `src/constraints.py` | `tests/test_constraints.py` | 6/6 PASSED | Ràng buộc cứng (tránh cạn Natural Earth, thiếu data), ràng buộc mềm (sóng $>2$ m). |
| 4 | **Đánh giá lộ trình tàu** | `src/evaluator.py` | `tests/test_evaluator.py`<br>`tests/test_step2_regression.py` | 13/13 PASSED | Hàm mục tiêu $T$, $P$, $F$, $\text{CO}_2$ theo định luật cản bậc 3 của vận tốc nước $V_{STW}$. |
| 5 | **Thuật toán COA nguyên bản** | `src/optimizers/coa.py` | `tests/test_coa.py` | 3/3 PASSED | Tái hiện chuẩn Jia et al. (2023), mô phỏng nhiệt độ tôm hùm đất. |
| 6 | **Thuật toán RIME nguyên bản** | `src/optimizers/rime.py` | `tests/test_rime.py` | 3/3 PASSED | Tái hiện chuẩn Su et al. (2023), sương mềm, sương cứng, chọn lọc tham lam. |
| 7 | **Khung giao diện & Bộ đếm FE** | `src/optimizers/common.py` | `tests/test_benchmarks.py` | 4/4 PASSED | Quản lý ngân sách đánh giá hàm mục tiêu công bằng tuyệt đối. |
| 8 | **Bộ benchmark toán học chuẩn** | `benchmarks/functions.py`<br>`scripts/run_benchmarks.py` | `tests/test_benchmarks.py` | 4/4 PASSED | Sphere, Rastrigin, Rosenbrock trên 10 random seeds ($FE = 3.000$). |

---

## 2. Kết luận kỹ thuật
* **Tổng số ca kiểm thử cốt lõi đã vượt qua:** 48/48 PASSED (100%).
* **Sự sẵn sàng:** Mã nguồn nền tảng đã ổn định tuyệt đối, sẵn sàng để module hóa vào thư mục `src/` của STEP 4 và gắn tag Git:
  * `evaluator-frozen-v1` (tại Step 4.2)
  * `adapter-v1` (tại Step 4.3)
  * `hybrid-pilot-v1` (tại Step 4.4)
