# DATA README – DỮ LIỆU KHÍ TƯỢNG HẢI VĂN & ĐỊA LÝ (STEP 4)

Tài liệu này ghi nhận nguồn gốc, phạm vi không gian, thời gian và thông số kỹ thuật của các bộ dữ liệu viễn thám thực địa được sử dụng trong hệ thống định tuyến tàu thích ứng thời tiết.

> **Lưu ý Git:** Toàn bộ các tệp nhị phân NetCDF (`.nc`) và Shapefile (`.shp`) có kích thước lớn nên được lưu trữ cục bộ và bị bỏ qua trong Git (`.gitignore`). Bất kỳ ai tái lập nghiên cứu đều có thể truy xuất hoặc tải lại dữ liệu theo đúng metadata bên dưới.

---

## 1. Danh mục các bộ dữ liệu viễn thám & địa lý

| Tên nguồn dữ liệu | Dataset ID / Phiên bản | Biến số chính | Độ phân giải | Phạm vi không gian (BBox) | Khoảng thời gian (UTC) | Ngày tải (UTC) | Giấy phép |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **ERA5 Wind (10m)** | `reanalysis-era5-single-levels` (expver=0001) | `u10`, `v10` ($m/s$) | $0.25^\circ \times 0.25^\circ$ | N: $22^\circ$, S: $9^\circ$, W: $105^\circ$, E: $111^\circ$ (Biển Đông) | 2024-10-10 00:00 $\to$ 2024-10-14 23:00 (120 timestamps) | 2026-10-23 06:04:41 | CC-BY-4.0 |
| **ERA5 Waves (SWH)** | `reanalysis-era5-single-levels` (expver=0001) | `swh` ($m$) | $0.50^\circ \times 0.50^\circ$ | N: $22^\circ$, S: $9^\circ$, W: $105^\circ$, E: $111^\circ$ (Biển Đông) | 2024-10-10 00:00 $\to$ 2024-10-14 23:00 (120 timestamps) | 2026-10-23 10:02:04 | CC-BY-4.0 |
| **Copernicus Marine Surface Currents** | `cmems_mod_glo_phy_my_0.083deg_P1D-m_202311` (GLOBAL_MULTIYEAR_PHY_001_030) | `uo`, `vo` ($m/s$) | $0.083^\circ \times 0.083^\circ$ | N: $22^\circ$, S: $9^\circ$, W: $105.0^\circ$, E: $110.9^\circ$ | 2024-10-10 00:00 $\to$ 2024-10-14 00:00 (Daily, độ sâu 0.49m) | 2026-10-23 06:28:34 | Copernicus Marine Licence |
| **Natural Earth Coastline & Land** | `ne_10m_land` (v5.1.1) | Vector `geometry` (Polygons) | Tỷ lệ $1:10.000.000$ | Toàn cầu (WGS84) | Dữ liệu tĩnh | 2026-10-23 05:50:19 | Public Domain |

---

## 2. Quy tắc tiền xử lý & Đóng băng dữ liệu cho Step 4
1. **Chuẩn hóa hệ tọa độ:** Mọi điểm lấy mẫu và trắc địa hải trình đều quy chiếu về chuẩn WGS84 (`[lon, lat]`).
2. **Xử lý giá trị che phủ (Masked/Land cells):**
   * Đối với sóng (`swh`): 49.00% ô lưới bị che phủ do đất liền, được nội suy trạm bờ an toàn hoặc xử lý phạt vi phạm tránh cạn.
   * Đối với dòng chảy (`uo`, `vo`): 50.46% ô lưới bị che phủ tương ứng vùng đất liền ven bờ.
3. **Chính sách ranh giới thời gian:** Tàu khởi hành trong khoảng phủ sóng thời tiết phải đảm bảo thời gian đến cảng ($ETA$) không vượt quá biên trên của dữ liệu viễn thám ($buffer \ge 6h$).
