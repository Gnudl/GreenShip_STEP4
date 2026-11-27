# TRẠNG THÁI DỰ ÁN (cập nhật 27/11/2026)

> File này viết bằng ngôn ngữ đơn giản để theo dõi tiến độ. Phần "chưa chắc" là phần cần đọc kỹ nhất.

## 1. Đang ở đâu
Hạn nộp abstract: 10/12/2026 (mục tiêu nội bộ: 09/12). Hôm nay là 27/11, còn khoảng 12 ngày.

| Bước | Việc | Tình trạng |
| --- | --- | --- |
| 4.1 | Khóa phạm vi bài báo, 3 câu hỏi nghiên cứu | Xong (`01_Paper_Scope.docx`) |
| 4.2 | Đóng băng mô hình đánh giá tuyến | Xong, tag `evaluator-frozen-v1` |
| 4.3 | Bộ chuyển vector thành tuyến (adapter) | Xong, tag `adapter-v2`, đã bổ sung tùy chọn chuẩn hóa `[-1, 1]^10` (5/5 test đạt) |
| 4.4 | Chạy thử COA, RIME, Hybrid | Xong, tag `hybrid-pilot-v1` |
| **4.5** | **Thực nghiệm sơ bộ (miền chuẩn hóa `[-1, 1]^10`)** | **Xong: đủ 21/21 lượt, bảng, hình, kiểm toán độc lập đạt chuẩn, tag `preliminary-results-v2`** |
| 4.6–4.9 | Quyết định hướng bài, viết và nộp abstract | Sẵn sàng sang 4.6 |

## 2. Kết quả 4.5 bản chuẩn hóa `[-1, 1]^10` (N = 20, 300 FE, `departure_utc = 2024-10-10T00:00:00Z`)
- Khởi tạo `informed` (5 seed: `1, 42, 100, 2024, 9999`): cả 3 thuật toán đều đạt **5/5 seed có tuyến khả thi** (không còn lỗi kẹp biên như đợt gốc `preliminary-results-v1` ở seed 100).
- Nhiên liệu ước tính trung bình ± SD (mô hình tàu đơn giản, công suất và SFOC cố định):
  - **COA**: `60.24 ± 1.58 t` (min `58.91 t`, max `62.60 t`; 3/5 lượt thấp hơn R01 `59.55 t`).
  - **RIME**: `61.34 ± 2.55 t` (min `58.41 t`, max `64.66 t`; 1/5 lượt thấp hơn R01).
  - **Hybrid_COA_RIME**: `58.98 ± 0.87 t` (min `58.29 t`, max `60.43 t`; 4/5 lượt thấp hơn R01; đứng đầu ở 4/5 seed).
- Khởi tạo `random` (2 seed: `1, 42`): **2/6 lượt** có tuyến khả thi (`COA` seed 1: `76.24 t`; `RIME` seed 1: `70.87 t`; `Hybrid_COA_RIME`: `0/2`).
- Chiều cao sóng tối đa dọc các tuyến khả thi: tối đa `1.42 m`, chưa vượt ngưỡng `2 m`, nên chỉ tiêu rủi ro sóng chưa phân biệt được thuật toán trong cửa sổ thời tiết 10–14/10/2024.

## 3. Chưa chắc / cần cẩn thận
1. Quần thể khởi tạo `informed` lấy 5 đỉnh nguyên văn từ R01 rồi thêm nhiễu Gauss σ = 0.3° cho 50% quần thể. Vì vậy so sánh với R01 không độc lập và chỉ phản ánh khả năng tinh chỉnh cục bộ quanh hành lang R01.
2. Cỡ mẫu thăm dò nhỏ (5 seed, 300 FE) chỉ mang tính mô tả xu hướng, chưa đủ để khẳng định ưu thế thống kê.
3. Ở chế độ `random`, Hybrid chưa tìm được tuyến khả thi (0/2), thấp hơn COA (1/2) và RIME (1/2).
4. Nhiên liệu và CO₂ là ước tính theo mô hình tàu đơn giản trên một thời điểm khởi hành cố định (`2024-10-10T00:00:00Z`), chưa tính lực cản sóng/gió vào công suất máy.
5. Mô hình chưa có vùng đệm quanh bờ, nên tuyến khả thi có thể đi sát bờ khoảng 1 NM.
6. Thời gian chạy bị ảnh hưởng bởi chạy song song 3–6 luồng và số lượt khả thi khác nhau giữa các thuật toán, không dùng làm mốc tốc độ tính toán độc lập.

## 4. Việc tiếp theo
1. Sang **STEP 4.6**: lập `05b_Paper_Decision_Memo.docx` chốt hướng bài báo (kết hợp đóng góp khung chuẩn hóa `[-1, 1]^10` và kết quả thăm dò tích cực của Hybrid COA-RIME).

## 5. Cần bạn làm gì
Xác nhận chuyển sang STEP 4.6 để chốt phương án viết Abstract nộp iCDID 2027.
