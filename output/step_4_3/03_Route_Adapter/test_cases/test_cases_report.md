# BÁO CÁO KIỂM THỬ ROUTE ADAPTER (STEP 4.3)

> **Chuẩn tọa độ:** `[longitude, latitude]`, WGS84 (EPSG:4326)
> **Số chiều vector:** $D = 2K = 10$ ($K = 5$ waypoint trung gian)
> **Quy tắc xếp hạng:** Feasibility-First (`feasible=True` dùng `fuel_t`; `feasible=False` dùng `1,000,000 + 1000*hard + 100*norm_viol`)

| Mã ca | Tên ca kiểm thử | Khả thi (`feasible`) | Khoảng cách (NM) | Nhiên liệu ước tính (`fuel_t`) | Thời gian (`duration_h`) | Phát thải CO₂ (`co2_t`) | Wave Risk ($H_s > 2$m) | Fitness Adapter | Mã vi phạm chính |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `TC01_VALID` | Tuyến hợp lệ 5 waypoints | **True** | 775.55 | 59.34 | 62.47 | 184.80 | 0 mẫu | `59.34` | `Không có` |
| `TC02_LAND_CROSSING` | Tuyến cắt đất | False | 634.18 | 50.01 | 52.64 | 155.73 | 0 mẫu | `1102300.00` | `LAND_CROSSING, MANDATORY_WEATHER_INVALID` |
| `TC03_NEAR_SHORE` | Tuyến sát bờ | False | 694.42 | 54.38 | 57.24 | 169.34 | 0 mẫu | `1030800.00` | `LAND_CROSSING, MANDATORY_WEATHER_INVALID` |
| `TC04_OUT_OF_COVERAGE` | Tuyến vượt coverage | False | 987.23 | 77.87 | 81.97 | 242.49 | 0 mẫu | `1107821.63` | `LAND_CROSSING, MANDATORY_WEATHER_INVALID, OUT_OF_DOMAIN_BOUNDS` |
| `TC05_MISSING_WEATHER` | Tuyến thiếu dữ liệu thời tiết | False | 775.55 | 61.40 | 64.63 | 191.19 | 0 mẫu | `1173800.00` | `MANDATORY_WEATHER_INVALID` |
| `TC06_R01_NAIVE_5WP` | Rút gọn R01 từ 9 xuống 5 WP (kiểm tra lại đoạn nối) | False | 763.37 | 58.32 | 61.39 | 181.61 | 0 mẫu | `1001100.00` | `LAND_CROSSING` |
| `TC07_MINI_OFFSHORE` | Mini-case ngoài khơi (Bước 6) | **True** | 90.72 | 6.85 | 7.21 | 21.32 | 0 mẫu | `6.85` | `Không có` |

## Nhận xét kỹ thuật
1. **Kiểm chứng rút gọn R01 (Bước 5):** Trên ca `TC06_R01_NAIVE_5WP`, khi rút tuyến R01 từ 9 xuống 5 waypoint trung gian bằng cách bỏ các điểm dẫn luồng vào vịnh Gành Rái, đoạn nối cuối cắt qua đất liền (`LAND_CROSSING`). Kết quả này phù hợp với cảnh báo của Thầy là không mặc nhiên coi tuyến rút gọn là hợp lệ nếu chưa kiểm tra lại toàn bộ đoạn nối mới.
2. **Chính sách dữ liệu thời tiết thiếu (Bước 3):** Trên ca `TC05_MISSING_WEATHER`, khi thiếu dữ liệu ERA5/Copernicus, hệ thống trả về `MANDATORY_WEATHER_INVALID` và `feasible=False`, không thay thế bằng giá trị 0 (trong ca thử này).
3. **Tuân thủ Feasibility-First (Bước 4):** Mọi nghiệm khả thi (`TC01_VALID`, `TC07_MINI_OFFSHORE`) đều có `adapter_fitness < 100`, nhỏ hơn mọi nghiệm không khả thi trong 7 ca thử này (nhỏ nhất ở nhóm không khả thi là 1,001,100).