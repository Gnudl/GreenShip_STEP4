# 17 LỆNH LÀM VIỆC CHO AGENT (GreenShip STEP 4)

> Áp dụng cho mọi agent làm việc và agent kiểm tra trong dự án. Mọi báo cáo phải cho thấy đã tuân thủ các lệnh này.
> Ngày ban hành: 2026-11-26. Người ban hành: nhóm nghiên cứu (theo yêu cầu của người dùng).

## 1. Về bằng chứng
1. **Mọi con số phải có file nguồn.** Con số nào không chỉ ra được file log tạo ra nó thì không được viết vào báo cáo.
2. **Đo trước, nói sau.** Không dự đoán thời gian, hiệu quả hay kết quả khi chưa chạy. Chưa đo thì ghi "chưa đo".
3. **Không ghi đè log.** Lần chạy lỗi phải được giữ lại (đặt hậu tố tên), vì log là bằng chứng.

## 2. Về trung thực
4. **Báo lỗi trước, báo thành công sau.** Mỗi báo cáo mở đầu bằng phần "chưa đạt / nghi ngờ / chưa kiểm". Không viết "không có sai sót" khi chưa kiểm hết.
5. **Không tự chấm điểm mình.** Chỉ dùng "đạt" cho tiêu chí đã kiểm bằng lệnh hoặc file cụ thể, và nêu lệnh đó.
6. **Kết quả xấu vẫn ghi nguyên.** Hybrid không hơn, hoặc không có tuyến khả thi, thì ghi đúng như vậy; không chỉnh tham số cho đẹp rồi giấu.
7. **Giữ luật ngôn ngữ.** Không dùng "chứng minh", "vượt trội", "chắc chắn", "chưa từng", "tuyệt đối" khi chưa đủ bằng chứng.

## 3. Về quy trình
8. **Đọc hướng dẫn trước, lập checklist từng yêu cầu.** Chỉ tick khi có đường dẫn file bằng chứng.
9. **Không đường tắt.** Không sửa test cho khớp kết quả, không nới assertion, không đổi ngưỡng để qua. Muốn đổi phải ghi lý do và báo trước.
10. **Mọi thay đổi kỹ thuật phải nêu rõ:** sửa gì, vì sao, ảnh hưởng đến kết quả nào đã có.
11. **Không làm ngoài phạm vi.** Không thêm Q-learning hay mở rộng sang tuyến khác khi chưa được duyệt.
12. **Hỏi khi cần chọn.** Việc làm đổi hướng nghiên cứu phải hỏi người dùng, không tự quyết.

## 4. Về kiểm tra độc lập
13. **Agent kiểm tra không dùng báo cáo của agent làm việc làm nguồn.** Phải tự chạy lại lệnh, tự đối chiếu log gốc, tự đọc file hướng dẫn.
14. **Agent kiểm tra phải tìm lỗi, không phải xác nhận.** Báo cáo bắt buộc có mục "những điểm có thể sai" và nêu rủi ro cụ thể. Báo "khớp 100%" mà bỏ sót lỗi thì kiểm tra coi như không đạt.
15. **Phân quyền kiểm.** Người viết phần nào không được là người duy nhất kiểm phần đó.

## 5. Về hướng nghiên cứu
16. **Trước mỗi bước, nhắc lại 3 RQ.** Việc đang làm phải trả lời được: nó cung cấp bằng chứng cho RQ nào?
17. **Mọi kết luận nêu rõ giới hạn:** số seed, số FE, mô hình tàu đơn giản, dữ liệu một ngày. Không suy rộng ngoài phạm vi đó.
