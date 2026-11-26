# BÁO CÁO THỬ NGHIỆM PILOT: COA, RIME VÀ HYBRID COA–RIME (STEP 4.4)

> **Mã mốc Git:** `hybrid-pilot-v1`  
> **Cấu hình thí nghiệm:** `population_size = 10`, `max_fe = 60`, `seed = 42`, `D = 10` ($K = 5$ waypoint trung gian), `early_reject_land = True`, không dùng Q-learning.  
> **Tính chất thí nghiệm:** Thử nghiệm thăm dò (Pilot) nhằm kiểm chứng tích hợp pipeline, cơ chế đếm FE công bằng và tính tái lập.

---

## 1. Bảng kết quả thăm dò (`pilot_exploration.csv`)

| Thuật toán | Seed | FE đã dùng / Ngân sách | Khả thi (`feasible`) | `best_adapter_fitness` | Khoảng cách (NM) | `fuel_t` ước tính | `duration_h` | `co2_t` ước tính | Tổng lỗi cứng (`hard_violations`) | Thời gian chạy (`s`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **COA** | 42 | 60 / 60 | False | `1,001,115.0518` | 1505.18 | 119.60 | 125.89 | 372.42 | 43 | 358.53 |
| **RIME** | 42 | 60 / 60 | False | `1,002,211.4888` | 1148.88 | 90.40 | 95.15 | 281.49 | 49 | 389.10 |
| **Hybrid COA–RIME** | 42 | 60 / 60 | False | `1,001,113.3123` | 1331.23 | 105.60 | 111.16 | 328.84 | 22 | 404.10 |

*(Ghi chú: Các giá trị `fuel_t`, `duration_h`, `co2_t` ở bảng trên thuộc các nghiệm chưa khả thi nên chỉ dùng để theo dõi trạng thái mô phỏng, không được sử dụng làm bằng chứng tiết kiệm nhiên liệu).*

---

## 2. Kiểm tra kỹ thuật và phát hiện lỗi trong quá trình chạy Pilot

1. **Khắc phục hiện tượng mức phạt phẳng (Flat Fitness Plateau):**
   * Ở lần chạy thăm dò đầu tiên, khi `early_reject_land=True` trả về mức phạt cố định `1,001,100.0` cho mọi tuyến cắt đất, cả 3 thuật toán đều bị kẹt ở cùng một cá thể khởi tạo đầu tiên do không phân biệt được mức độ vi phạm.
   * Sau khi hiệu chỉnh `RouteAdapter` để phạt phân cấp theo số đoạn cắt đất và cự ly tuyến (`0.0001 * distance_nm`), fitness tốt nhất của ba thuật toán không còn trùng nhau (xem bảng mục 1). Số liệu của lần chạy đầu (mức phạt phẳng) đã bị ghi đè và không còn log để đối chiếu, nên không nêu con số cụ thể về lần đó.
2. **Kiểm soát ngân sách FE và tái lập seed:**
   * Cả ba thuật toán đều dừng chính xác tại `60/60 FE` thông qua lớp bọc `CountedObjective`, không có hiện tượng vượt ngân sách đánh giá ở bước lai ghép.
   * Bộ kiểm thử `test_hybrid_pilot.py` ghi nhận 3/3 ca đạt chuẩn về giới hạn biên (`check_bounds`), đếm FE và tính tái lập theo cùng `seed`.

---

## 3. Ghi nhận trung thực và phân tích nguyên nhân (Bước 6)

* **Hiện trạng khả thi:** Trong phạm vi thí nghiệm Pilot (`pop = 10`, `max_fe = 60`, `seed = 42`) trên toàn tuyến Hải Phòng – Cái Mép, **chưa có thuật toán nào tìm được nghiệm khả thi (`feasible = False`)**.
* **Nguyên nhân kỹ thuật:**
  1. **Không gian tìm kiếm rộng và hành lang hẹp:** Khởi tạo ngẫu nhiên đều (uniform) trên toàn vùng `[105..111°E, 9..22°N]` ở không gian $D = 10$ chiều khiến xác suất ngẫu nhiên 5 waypoint không cắt đất liền miền Trung và đi lọt vào cửa vịnh Gành Rái – Cái Mép là rất nhỏ.
  2. **Ngân sách FE Pilot quá hạn chế:** Với `pop = 10` và `max_fe = 60`, mỗi thuật toán chỉ thực hiện được 5 thế hệ tiến hóa sau bước khởi tạo (10 FE), có thể chưa đủ để hội tụ từ miền cắt đất sang miền biển mở (giả thuyết, chưa kiểm chứng).
* **Giới hạn diễn giải:** Vì mới chạy thử nghiệm trên **1 seed duy nhất** với `max_fe = 60` và chưa đạt nghiệm khả thi, kết quả `Hybrid COA–RIME` có `best_adapter_fitness` thấp hơn nhẹ so với `COA` và `RIME` **chưa đủ cơ sở để nói Hybrid tốt hơn**. Việc đánh giá hiệu năng thực sự cần chờ kết quả chạy đa seed (tối thiểu 5 seeds) với ngân sách lớn hơn (`300–500 FE`) ở **STEP 4.5** (hoặc kiểm chứng bổ sung trên mini-case ngoài khơi nếu cần).

* **Ghi chú bổ sung từ STEP 4.5:** lần chạy thử Hybrid (1 seed, 100 FE) với khởi tạo một phần quần thể quanh tuyến khả thi có 24/100 lượt đánh giá khả thi; xem `work/step_4_5/trial_note.md`. Đây là một quan sát đơn lẻ, chưa phải kết luận.

* **Ghi chú về cấu hình:** Pilot này chạy với N = 10 và 60 FE để kiểm tra nhanh pipeline. Bảng cấu hình tối thiểu trong hướng dẫn của Thầy ghi N = 20 và FE = 300, nên Pilot lệch cấu hình đó. Các thí nghiệm ở STEP 4.5 dùng N = 20.
