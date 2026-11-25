# Route Adapter Reference (`adapter-v1`)

Theo quy tắc quản lý mã nguồn của STEP 4, toàn bộ mã nguồn dùng chung được đặt tập trung tại `src/adapter/` và được gắn tag Git `adapter-v1` (không sao chép trùng lặp mã nguồn vào `output/`).

- **Mô-đun chính:** `src/adapter/route_adapter.py`
- **Giao diện gói:** `src/adapter/__init__.py`
- **Kiểm thử chuẩn:** `work/step_4_3/test_cases/test_route_adapter.py`
- **Chuẩn tọa độ:** `[longitude, latitude]`, WGS84 (EPSG:4326)
- **Số chiều vector quyết định:** $D = 2K = 10$ ($K = 5$ waypoint trung gian)
