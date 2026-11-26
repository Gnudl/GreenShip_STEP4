# TRẠNG THÁI DỰ ÁN (cập nhật 26/11/2026, 20:10)

> File này viết bằng ngôn ngữ đơn giản để theo dõi tiến độ. Phần "chưa chắc" là phần cần đọc kỹ nhất.

## 1. Đang ở đâu
Hạn nộp abstract: 10/12/2026 (mục tiêu nội bộ: 09/12). Hôm nay là 26/11, còn khoảng 13 ngày.

| Bước | Việc | Tình trạng |
| --- | --- | --- |
| 4.1 | Khóa phạm vi bài báo, 3 câu hỏi nghiên cứu | Xong. Cỡ chữ bảng chưa đổi |
| 4.2 | Đóng băng mô hình đánh giá tuyến | Xong |
| 4.3 | Bộ chuyển vector thành tuyến (adapter) | Xong, tag `adapter-v2`, 11 test đạt |
| 4.4 | Chạy thử COA, RIME, Hybrid | Xong, Pilot nhỏ chưa có tuyến khả thi |
| **4.5** | **Thực nghiệm sơ bộ** | **Đã chạy xong 21 lượt, đã có bảng và hình. Còn một lần chạy lại để kiểm tra tái lập** |
| 4.6–4.9 | Quyết định hướng bài, viết và nộp abstract | Chưa bắt đầu |

## 2. Kết quả 4.5 (khởi tạo có gợi ý, N = 20, 300 lần đánh giá, 5 seed)
- COA: 5/5 seed có tuyến khả thi. RIME: 4/5. Hybrid: 4/5. Seed 100 là seed RIME và Hybrid không tìm được tuyến khả thi.
- Nhiên liệu ước tính tốt nhất mỗi lượt: COA 58,61–62,81 t; RIME 60,03–72,61 t; Hybrid 59,03–61,00 t. R01 là 59,55 t. Chỉ 2 lượt thấp hơn R01 (COA seed 9999 và Hybrid seed 9999).
- Khởi tạo ngẫu nhiên toàn bộ: 0/6 lượt có tuyến khả thi.
- Hs dọc các tuyến tốt nhất đo lại tối đa 1,41 m, không vượt 2 m, nên chỉ tiêu rủi ro sóng chưa phân biệt được thuật toán.

## 3. Chưa chắc / cần cẩn thận
1. Quần thể khởi tạo lấy 5 đỉnh nguyên văn từ R01 rồi thêm nhiễu. Vì vậy so sánh với R01 không độc lập, và kết quả không chứng tỏ thuật toán tự tìm ra hành lang hải trình.
2. Hybrid chưa cho thấy tốt hơn COA một cách rõ ràng. Với 4 seed chung, độ chênh nhỏ so với độ dao động giữa các seed.
3. RIME dừng sinh thêm tuyến khả thi sau khoảng FE 100 và chỉ có trung bình 2,8 tuyến khả thi khác nhau. Chưa rõ nguyên nhân.
4. Mô hình chưa có vùng đệm quanh bờ, nên tuyến khả thi có thể cách bờ khoảng 1 NM.
5. Thời gian chạy bị ảnh hưởng bởi chạy 7 lượt song song, nên không dùng làm số đo thời gian tính toán chính thức.

## 4. Việc tiếp theo
1. Chờ lần chạy lại Hybrid seed 42 để so với log gốc (kiểm tra tái lập).
2. Gắn tag `preliminary-results-v1` nếu tái lập đạt.
3. Sang 4.6: quyết định bài báo viết theo phương án A hay B. Kết quả hiện tại nghiêng về phương án B.

## 5. Cần bạn làm gì
Chưa cần làm gì. Quyết định tiếp theo của bạn sẽ ở 4.6.
