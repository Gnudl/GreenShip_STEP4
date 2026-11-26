# GHI CHÚ PHẠM VI, GIẢ ĐỊNH VÀ GIỚI HẠN KỸ THUẬT CỦA EVALUATOR (STEP 4.2)
> **Mục tiêu:** Tài liệu hóa các tham số tàu, phạm vi dữ liệu, giả định mô hình và giới hạn kỹ thuật đã khóa tại mốc Step 4.2.  
> **Phiên bản:** `evaluator-frozen-v1`  
> **Ngày lập:** 24/11/2026  
> **Người thực hiện:** Nguyễn Trần Như Nguyệt, Đặng Long Ngũ  

---

## 1. Bảng tham số tàu đã đóng băng (`ship.json`)

Toàn bộ các tham số động lực học và kinh tế của tàu được khóa cố định theo mô hình giả định nghiên cứu (Handysize 40.000 DWT), không thay đổi trong suốt quá trình tối ưu hóa:

| Tên tham số | Khóa cấu hình | Giá trị | Đơn vị | Bản chất kỹ thuật & Giới hạn mô hình |
| :--- | :--- | :---: | :---: | :--- |
| **Trọng tải toàn phần** | `deadweight_t` | 40.000,0 | tấn (DWT) | Nhãn phân loại loại tàu; không tham gia trực tiếp vào công thức tính tiêu hao nhiên liệu. |
| **Vận tốc qua nước** | `speed_through_water_kn` | 12,0 | hải lý/giờ (kn) | Vận tốc thiết kế qua nước $V_{STW}$ cố định. Vận tốc đáy $V_{SOG}$ biến thiên theo dòng chảy. |
| **Công suất máy chính** | `service_power_kw` | 5.000,0 | kW | Công suất khai thác liên tục giả định, giữ cố định trên toàn bộ hành trình. |
| **Suất tiêu hao nhiên liệu** | `sfoc_g_per_kwh` | 190,0 | g/kWh | Suất tiêu hao dầu phẳng (flat rate) của động cơ diesel 2 kỳ trong điều kiện khai thác chuẩn. |
| **Loại nhiên liệu** | `fuel_type` | HFO | - | Dầu nặng hàng hải (Heavy Fuel Oil). |
| **Hệ số phát thải $\text{CO}_2$** | `co2_emission_factor_t_per_t_fuel`| 3,114 | t$\text{CO}_2$/t-fuel | Hệ số chuyển đổi phát thải theo hướng dẫn chuẩn của Tổ chức Hàng hải Quốc tế (IMO). |

---

## 2. Phạm vi dữ liệu và cấu hình kịch bản (`scenario.yaml`)

* **Kịch bản chính:** Hải trình nội địa Hải Phòng (20.6667°N, 106.8333°E) $\to$ Cái Mép (10.4200°N, 107.0800°E, theo `src/configs/scenario.yaml`).
* **Mốc khởi hành:** `2024-10-10T00:00:00Z` (UTC).
* **Phạm vi không gian (Bounding Box):** Vĩ độ $9.0^\circ\text{N} \to 22.0^\circ\text{N}$; Kinh độ $105.0^\circ\text{E} \to 111.0^\circ\text{E}$ (Khu vực Biển Đông ven bờ Việt Nam).
* **Phạm vi thời gian dữ liệu:** `2024-10-10T00:00:00Z` đến `2024-10-14T23:00:00Z` (120 giờ bao phủ).
* **Bước lấy mẫu trắc địa:** Tối đa $5,0\text{ NM}$ trên mỗi phân đoạn đường trắc địa WGS84 (`maximum_spacing_nm = 5.0`).
* **Hệ tọa độ:** Chuẩn WGS84 (`EPSG:4326`), thứ tự tọa độ trong GeoJSON và mã nguồn là `[longitude, latitude]`.

---

## 3. Các giả định mô hình cốt lõi & Những điều KHÔNG tuyên bố

1. **Về tiêu thụ nhiên liệu:**
   * Nhiên liệu tiêu thụ được tính bằng công thức tích lũy thời gian:
     $$\text{Fuel (tấn)} = \frac{P_{\text{service}} (\text{kW}) \times \text{SFOC} (\text{g/kWh}) \times T_{\text{segment}} (\text{giờ})}{10^6}$$
   * Vì công suất $P$ và suất tiêu hao $\text{SFOC}$ là cố định, **nhiên liệu trong mô hình hiện tại tỷ lệ thuận trực tiếp với thời gian hành trình** và sự hỗ trợ/cản trở của dòng chảy tầng mặt ($V_{SOG} = V_{STW} + V_{\text{current}}$).
   * **Không nêu:** "Thuật toán giúp tiết kiệm nhiên liệu do giảm cản sóng", vì mô hình hiện tại chưa tính lực cản sóng chi tiết.

2. **Về xử lý sóng ($H_s > 2,0\text{ m}$):**
   * Ngưỡng $H_s = 2,0\text{ m}$ được xác định là **Ràng buộc mềm (Soft constraint)**, đóng vai trò là một **Chỉ số rủi ro thời tiết (Weather Risk Index)**.
   * Khi sóng vượt ngưỡng, tuyến vẫn giữ tính khả thi (`feasible = True`), nhưng mức độ vi phạm chuẩn hóa được cộng dồn vào `total_normalized_violation`:
     $$\text{normalized\_severity} = \frac{H_s - 2,0}{2,0} \in [0, 1]$$
   * Chỉ số này dùng để so sánh mức độ an toàn hàng hải giữa các thuật toán và tuyến cơ sở, không quy đổi chỉ số này thành lượng nhiên liệu.

3. **Về ràng buộc địa lý:**
   * Ràng buộc tránh đất liền sử dụng dữ liệu đa giác vector `ne_10m_land` (tỉ lệ 1:10.000.000 của Natural Earth).
   * **Không nêu:** "Thuật toán tránh cạn", vì dữ liệu hiện tại chỉ có đa giác đất liền, không có độ sâu đáy biển (bathymetry). Mã vi phạm dùng là `LAND_CROSSING`.

4. **Về chính sách dữ liệu thiếu (Data Integrity):**
   * Nếu điểm lấy mẫu rơi ngoài phạm vi không gian của dữ liệu khí tượng hải văn hoặc ngoài khoảng thời gian dự báo, hàm lập tức trả về `feasible = False` với mã `MANDATORY_WEATHER_INVALID` hoặc `WEATHER_TIME_OUT_OF_RANGE`.
   * **Không làm:** thay dữ liệu thiếu bằng 0 hoặc giả định thời tiết êm.

---

## 4. Phân tích chi phí tính toán và hướng dẫn ngân sách FE

* **Chi phí tính toán thực tế đo đạc:**
  * Tuyến hợp lệ đầy đủ (162 mẫu trắc địa): **~10,2 giây / 1 FE**.
  * Tuyến cắt đất liền (bị loại sớm ở bước kiểm tra hình học): **chưa ổn định**: đo lẻ 1 tuyến cắt đất ~0,6 s; trong Pilot STEP 4.4 (180 FE đều bị loại sớm) trung bình ~6–7 s/FE, tối đa ~17 s, vì bước kiểm tra hình học trên tuyến dài vẫn tốn thời gian.
* **Đề xuất ngân sách FE cho Step 4.4 và Step 4.5:**
  * Đối với bài toán định tuyến toàn tuyến trên 5 random seeds, nên sử dụng **ngân sách $FE = 300$** trong các thử nghiệm thăm dò ban đầu.
  * Nếu chạy trên máy cá nhân có giới hạn thời gian, có thể kết hợp chạy trên **mini-case ngoài khơi** (Vũng Tàu – Quy Nhơn) để tăng tốc độ hội tụ trước khi chạy nghiệm thu trên toàn tuyến.

## Chưa có vùng đệm quanh bờ
Ràng buộc đất liền chỉ kiểm tuyến có cắt đa giác đất hay không. Mô hình không có khoảng cách an toàn tối thiểu tới bờ, nên tuyến cách bờ khoảng 1 NM vẫn được coi là khả thi (xem ca TC03 ở STEP 4.3). Tuyến ngắn hơn vì vậy có xu hướng đi sát bờ. Kết quả này không dùng để nói về an toàn hàng hải.
