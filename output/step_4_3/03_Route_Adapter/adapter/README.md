# Route Adapter (`adapter-v2`)

Mã nguồn dùng chung nằm ở `src/adapter/` (không sao chép vào `output/`).

- **Mô-đun chính:** `src/adapter/route_adapter.py`
- **Kiểm thử:** `work/step_4_3/test_cases/test_route_adapter.py`
- **Chuẩn tọa độ:** `[longitude, latitude]`, WGS84 (EPSG:4326)
- **Vector quyết định:** D = 2K = 10 (K = 5 waypoint trung gian)

## Khác biệt giữa `adapter-v1` và `adapter-v2`
`adapter-v1` (25/11/2026) là bản nộp ban đầu của STEP 4.3. `adapter-v2` thay đổi một chỗ, ở chế độ `early_reject_land=True`:
- v1: mọi tuyến cắt đất bị loại sớm nhận cùng một mức phạt (1 vi phạm, mức nghiêm trọng 1,0), nên thuật toán không phân biệt được tuyến nào bớt tệ hơn.
- v2: số vi phạm tính theo số đoạn cắt đất, mức nghiêm trọng cộng thêm `0.0001 * distance_nm`.

Chế độ mặc định (`early_reject_land=False`) không đổi. STEP 4.4 và 4.5 chạy trên v2.

## Hai thang phạt
Tuyến bị loại sớm vì cắt đất đếm vi phạm theo số đoạn. Tuyến chạy đủ pipeline đếm theo từng mẫu dọc tuyến. Hai thang khác nhau, nhưng điểm của mọi tuyến khả thi luôn nhỏ hơn mọi tuyến không khả thi.
