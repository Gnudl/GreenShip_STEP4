# BIÊN BẢN RÀ SOÁT 2 VÒNG NỘI BỘ (STEP 4.8)

- **Tài liệu rà soát:** `output/step_4_7/06_Abstract_Draft_v1.docx` → chốt bản cuối `output/step_4_8/07_Abstract_Final.docx`
- **Ngày thực hiện:** 27/11/2026
- **Hội nghị:** iCDID 2027 (UEF, Track C2.S3 — Digital Technology, Data and AI for Sustainability)
- **Phạm vi đối chiếu:** `Huong_dan_STEP4_Nop_Abstract_iCDID2027_Nhom_Hai_Than.docx` (P114–P123) và `RULES_AGENT.md`

---

## 1. Vòng 1 — Rà soát khoa học (phân công 3 thành viên theo P117–P118)

| Thành viên | Phạm vi phụ trách | Hạng mục đã kiểm tra | Kết quả |
| :--- | :--- | :--- | :---: |
| **Đặng Long Ngũ** | Phương pháp & thuật toán | Đối chiếu cơ chế `COA`, `RIME`, `hybrid COA–RIME` (`src/algorithms/`), chuẩn hóa đối xứng `[-1, 1]¹⁰` (`src/adapter/route_adapter.py`, `2/2` test đạt), ngân sách công bằng `N = 20, 300 FE`, không dùng Q-learning. | **Đạt** |
| **Nguyễn Trần Như Nguyệt** | Dữ liệu & mô hình thời tiết/nhiên liệu | Đối chiếu nguồn `Natural Earth 1:10m`, `Copernicus` (dòng chảy), `ERA5` (sóng), mốc khởi hành `10/10/2024` (`scenario.yaml`), mô hình tàu đơn giản `5000 kW, 190 g/kWh` (`ship.json`), phân biệt rõ ràng buộc cứng đất liền và ràng buộc mềm sóng (`notes_limits.md`). | **Đạt** |
| **Nguyễn Phương Thùy** | Số liệu, bảng & giới hạn kết luận | Đối chiếu toàn bộ số liệu trong Abstract với `output/step_4_5/summary_stats.csv`, `05_Preliminary_Results.csv`, `work/step_4_3/logs/r01_eval.json`, `work/step_4_6/analysis/driver_summary_informed.csv`: Hybrid `58.98 t`, COA `60.24 t`, RIME `61.34 t`, R01 `59.55 t`; xác nhận đã nêu trung thực `random` hiếm khả thi, sóng êm chưa kiểm chứng tránh sóng lớn, và 4 giới hạn bắt buộc (`n = 5`, khởi tạo định hướng, 1 mốc khởi hành lịch sử, mô hình tàu giản lược không dùng dẫn đường thực tế). | **Đạt** |

### Kiểm tra thống nhất 4 thuật ngữ chuẩn (P118) và 5 từ khóa A–Z
- **4 thuật ngữ bắt buộc (P118)**: `weather-aware` (có), `estimated fuel consumption` (có), `feasible route` (xuất hiện dạng số nhiều `feasible routes` trong văn cảnh), `hybrid COA–RIME` (có) — **4/4 đạt chuẩn**.
- **5 Keywords A–Z**: `Crayfish Optimization Algorithm`, `Green ship routing`, `Metaheuristic optimization`, `RIME`, `Weather-aware routing` — **5/5 xuất hiện nguyên văn trong đoạn Abstract** và xếp đúng thứ tự alphabet `C < G < M < R < W`.

---

## 2. Vòng 2 — Rà soát ngôn ngữ, dấu câu, thì động từ & hình thức (P119–P120)

- **Tính nhất quán thì động từ**: Toàn bộ 8 câu giữ nhất quán thì hiện tại đơn (*Present Simple*: `is`, `minimizes`, `vary`, `supports`, `remain`, `investigates`, `integrate`, `are normalized`, `are benchmarked`, `show`, `locate`, `finds`, `prevent`, `indicate`).
- **Kiểm tra câu kết luận (P120)**: Đã đối chiếu chặt chẽ với kết quả thực nghiệm; không sử dụng từ ngữ khẳng định quá mức hay so sánh vượt cơ sở thống kê (đạt 0 lỗi trên `scripts/scan_wording.py`).
- **4 chỉnh sửa ngôn ngữ từ bản `Draft v1` sang `Final`** *(nhóm cần đọc trực tiếp và ký duyệt cuối trước khi nộp STEP 4.9)*:
  1. Câu 1: đổi `"greenhouse emissions"` → **`"greenhouse gas emissions"`** (chuẩn thuật ngữ khoa học quốc tế).
  2. Câu 5: đổi `"Search bounds are normalized symmetrically"` → **`"Search variables are normalized symmetrically"`** (chính xác hơn về mặt toán học vì ta chuẩn hóa vector biến quyết định 10 chiều về khoảng đối xứng).
  3. Câu 6: đổi `"Preliminary informed-initialization results show"` → **`"Preliminary results under informed initialization show"`** (tự nhiên hơn, tránh cụm danh từ ghép gạch nối dài).
  4. Câu 6 (theo góp ý kiểm toán độc lập): đổi `"consistently locate feasible routes"` → **`"locate feasible routes in all five seeds"`** (chính xác rõ ràng theo tỷ lệ cấp seed `5/5`, tránh hiểu nhầm sang tỷ lệ cấp lượt FE).
- **Hình thức & độ dài bản cuối (`07_Abstract_Final.docx`)**:
  - Đúng **1 trang A4** thuần tiếng Anh, phông **Times New Roman 13pt** (Tiêu đề & `Abstract` 14pt đậm), màu đen thuần `#000000`, căn đều 2 bên.
  - Đơn vị chuẩn: `Ho Chi Minh City University of Industry and Trade (HUIT), Ho Chi Minh City, Vietnam`.
  - Số từ Abstract đo trực tiếp: **231 từ** (Python `split()`) / **235 từ** (Microsoft Word COM) — nằm gọn trong vùng an toàn `220–235 từ` (yêu cầu hội nghị `200–250 từ`).
  - Thông tin liên hệ tác giả liên hệ (`*Corresponding author`): ghi `*Corresponding author: Email and phone to be entered at portal submission` để bảo mật thông tin cá nhân trên Git, sẽ thay bằng thông tin thật khi nộp cổng iCDID tại STEP 4.9.
