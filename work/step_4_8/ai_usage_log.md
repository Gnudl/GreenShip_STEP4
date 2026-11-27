# NHẬT KÝ SỬ DỤNG AI TRONG NGHIÊN CỨU & VIẾT BÀI (STEP 4.8)
> **Mục tiêu:** Minh bạch hóa việc ứng dụng các công cụ Trí tuệ nhân tạo (AI) theo đúng đạo đức nghiên cứu khoa học và chỉ đạo của Giảng viên hướng dẫn: *"Được phép dùng AI để hỗ trợ nghiên cứu, đọc tài liệu, phát hiện lỗi và chỉnh tiếng Anh. Nhưng phương pháp, nhận xét kết quả và kết luận khoa học phải xuất phát từ hiểu biết của nhóm. Không sao chép câu trả lời AI rồi xem đó là nội dung nghiên cứu của mình."*

---

## 1. Nhật ký ghi nhận theo từng tác vụ

| Ngày | Công cụ AI | Mục đích sử dụng | Phạm vi áp dụng | Kiểm chứng & Phê duyệt của tác giả |
| :---: | :--- | :--- | :--- | :--- |
| **23–26/11/2026** | Antigravity AI | Hỗ trợ cấu trúc thư mục, rà soát yêu cầu hướng dẫn, lập bộ kiểm thử bất biến và định dạng tài liệu `01_Paper_Scope.docx`. | STEP 4.1 – 4.3 (`01_Paper_Scope.docx`, `test_frozen_evaluator.py`, `test_cases`) | Đặng Long Ngũ và nhóm kiểm tra, đối chiếu với mã nguồn và danh mục tài liệu gốc; chạy kiểm thử pytest trực tiếp (8/8 và 11/11 đạt). |
| **26–27/11/2026** | Antigravity AI | Hỗ trợ chẩn đoán lỗi kẹp biên tọa độ địa lý trên RIME, bổ sung tùy chọn chuẩn hóa `[-1, 1]¹⁰` vào `RouteAdapter`, viết script tổng hợp CSV/biểu đồ tự động và chạy kiểm toán đối chiếu log. | STEP 4.4 – 4.5 (`route_adapter.py`, `make_tables_step4_5.py`, 21/21 log `preliminary-results-v2`) | Nhóm kiểm tra log gốc 21/21 lượt, đối chiếu SHA-256, kiểm chứng `test_normalization.py` (2/2 đạt), `scan_wording.py` (0 lỗi) và `verify_numbers.py` (0 số liệu chưa truy vết ở STEP 4.5–4.8; 3 mục giải trình ở STEP 4.2–4.3). |
| **27/11/2026** | Antigravity AI | Hỗ trợ viết script bóc tách nguyên nhân nhiên liệu (`decompose_drivers.py`) và chỉnh văn phong tài liệu quyết định phương án. | STEP 4.6 (`05b_Paper_Decision_Memo.docx`, `decision_matrix.md`) | Đặng Long Ngũ đại diện nhóm rà soát từng số liệu, chỉnh công thức Word Equation và phê duyệt chốt Phương án A. |
| **27/11/2026** | Antigravity AI | Hỗ trợ rà lỗi ngữ pháp tiếng Anh, tính nhất quán thì động từ, kiểm đếm số từ (220–235 từ), kiểm tra 5/5 từ khóa A–Z và 4 thuật ngữ chuẩn trong Abstract. | STEP 4.7 – 4.8 (`06_Abstract_Draft_v1.docx`, `07_Abstract_Final.docx`) | Cả 3 thành viên (Ngũ, Nguyệt, Thùy) tự đọc duyệt từng câu, đối chiếu bảng bằng chứng `06b_Claim_Evidence_Mapping.docx`, bảo đảm không có claim suy diễn ngoài số liệu thực nghiệm. |

---

## 2. Cam kết nguyên gốc
* Mọi số liệu thực nghiệm trong bài báo đều xuất phát trực tiếp từ mã nguồn, cấu hình và 21 file log tái lập (tag `preliminary-results-v2`) trên dữ liệu thời tiết ERA5/Copernicus và đường bờ Natural Earth 1:10m.
* AI chỉ được sử dụng ở vai trò hỗ trợ kỹ thuật, kiểm thử, đối chiếu số liệu và rà soát ngôn ngữ tiếng Anh; nhóm chịu trách nhiệm về tính chính xác, tính trung thực và tính nguyên gốc của toàn bộ nội dung trong Abstract và bài toàn văn.
