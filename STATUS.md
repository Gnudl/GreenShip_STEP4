# TRẠNG THÁI DỰ ÁN (cập nhật 26/11/2026, 14:25)

> File này viết bằng ngôn ngữ đơn giản để theo dõi tiến độ. Phần "chưa chắc" là phần cần đọc kỹ nhất.

## 1. Đang ở đâu
Hạn nộp abstract: 10/12/2026 (mục tiêu nội bộ: 09/12). Hôm nay là 26/11, còn khoảng 13 ngày.

| Bước | Việc | Tình trạng |
| --- | --- | --- |
| 4.1 | Khóa phạm vi bài báo, 3 câu hỏi nghiên cứu | Xong, đã sửa câu chữ. Cỡ chữ bảng chưa đổi |
| 4.2 | Đóng băng mô hình đánh giá tuyến | Xong. Một mô tả thời gian đã sửa lại |
| 4.3 | Bộ chuyển vector thành tuyến (adapter) | Xong. Ca "sát bờ" kiểm chưa chặt |
| 4.4 | Chạy thử COA, RIME, Hybrid | Chạy được, nhưng chưa có tuyến khả thi ở lần thử nhỏ |
| **4.5** | **Thực nghiệm sơ bộ** | **Đang chạy (xem mục 2)** |
| 4.6–4.9 | Quyết định hướng bài, viết và nộp abstract | Chưa bắt đầu |

## 2. Đang làm gì ở 4.5
Chạy 21 lượt thí nghiệm trên máy, mỗi lượt cho một thuật toán chạy 300 lần đánh giá tuyến:
- **15 lượt chính:** 3 thuật toán × 5 seed, quần thể khởi đầu có một nửa nằm gần một tuyến đã biết là khả thi.
- **6 lượt phụ:** 3 thuật toán × 2 seed, quần thể khởi đầu hoàn toàn ngẫu nhiên, để xem khi không có gợi ý thì có tìm được tuyến khả thi không.
- Chạy 7 lượt cùng lúc. Lúc 14:21, mỗi lượt đã đi được khoảng 36–55 trên 300 lần đánh giá.
- Ước tính (có thể sai): mỗi lượt mất khoảng 1 giờ khi chạy cùng lúc, nên 3 lô sẽ xong vào khoảng 17:15–17:30 hôm nay.

## 3. Đã biết gì (từ các lần chạy thử, chưa phải kết quả chính thức)
- Cấu hình N = 20, 300 lần đánh giá, 5 seed khớp bảng cấu hình tối thiểu của Thầy.
- Trong các lần thử, tuyến tốt nhất tìm được khoảng 61,0 tấn nhiên liệu ước tính. Tuyến tham chiếu R01 là 59,55 tấn. Nghĩa là thuật toán **chưa** tìm được tuyến tốt hơn R01.
- Chỉ khoảng 13–18% lượt đánh giá cho tuyến khả thi, và có nhiều lượt trùng nhau.

## 4. Chưa chắc / cần cẩn thận
1. Hybrid có thể không tốt hơn COA hay RIME. Nếu vậy sẽ ghi đúng như thế, không chỉnh cho đẹp.
2. Quần thể khởi đầu có gợi ý gần tuyến khả thi nên kết quả không chứng tỏ thuật toán tự tìm ra đường đi. Điều này phải nói rõ trong abstract.
3. Thời gian chạy ước tính còn thô.
4. Đã có lúc tôi báo số liệu khi chưa đo (thời gian loại sớm, kết quả lần chạy đầu). Các chỗ đó đã sửa. Từ nay mọi số đều phải có file nguồn.

## 5. Việc tiếp theo
1. Chờ 21 lượt chạy xong.
2. Làm bảng thống kê, đồ thị hội tụ, bản đồ so sánh từ log, không nhập tay.
3. Chạy hai script kiểm tra số liệu và từ ngữ.
4. Nhờ agent kiểm tra độc lập đọc lại.
5. Sau đó mới sang 4.6: quyết định bài báo viết theo phương án A (Hybrid) hay B (khung đánh giá).

## 6. Cần bạn làm gì
Hiện chưa cần làm gì. Quyết định tiếp theo của bạn sẽ ở 4.6, sau khi có kết quả.
