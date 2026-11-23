# BÁO CÁO NCKH - STEP 4: HOÀN THÀNH ABSTRACT iCDID 2027
> **Đề tài:** Tối ưu lộ trình hàng hải xanh thích ứng thời tiết sử dụng thuật toán lai Crayfish–RIME  
> **Nhóm thực hiện (Nhóm Hải Thần):** Đặng Long Ngũ (Trưởng nhóm), Nguyễn Trần Như Nguyệt, Nguyễn Phương Thùy  
> **Hội nghị:** iCDID 2027 – The 2nd International Conference on Development and Integration in the Digital Era (UEF)  
> **Hạn nộp Abstract:** 10/12/2026 (Chốt nộp trên hệ thống: 09/12/2026)

---

## 📌 Bảng theo dõi tiến độ, người phụ trách & Sản phẩm đầu ra

| Bước | Người phụ trách | Hạn hoàn thành | Trạng thái | Đường dẫn sản phẩm chốt (`output/`) | Tag Git liên kết |
| :---: | :---: | :---: | :---: | :--- | :---: |
| **Step 4.1** | Cả nhóm | 25/11/2026 | **Hoàn thành** | [`output/step_4_1/01_Paper_Scope.docx`](./output/step_4_1/01_Paper_Scope.docx) | *(N/A)* |
| **Step 4.2** | Nguyệt, Ngũ | 27/11/2026 | Chưa bắt đầu | [`output/step_4_2/02_Evaluator_Frozen/`](./output/step_4_2/02_Evaluator_Frozen/) | `evaluator-frozen-v1` |
| **Step 4.3** | Ngũ, Thùy | 30/11/2026 | Chưa bắt đầu | [`output/step_4_3/03_Route_Adapter/`](./output/step_4_3/03_Route_Adapter/) | `adapter-v1` |
| **Step 4.4** | Ngũ, Thùy | 03/12/2026 | Chưa bắt đầu | [`output/step_4_4/04_COA_RIME_Pilot/`](./output/step_4_4/04_COA_RIME_Pilot/) | `hybrid-pilot-v1` |
| **Step 4.5** | Thùy, Nguyệt | 05/12/2026 | Chưa bắt đầu | [`output/step_4_5/05_Preliminary_Results.csv`](./output/step_4_5/05_Preliminary_Results.csv) | `preliminary-results-v1` |
| **Step 4.6** | Cả nhóm | 06/12/2026 | Chưa bắt đầu | [`output/step_4_6/05b_Paper_Decision_Memo.docx`](./output/step_4_6/05b_Paper_Decision_Memo.docx) | *(N/A)* |
| **Step 4.7** | Cả nhóm (Thùy chấp bút) | 07/12/2026 | Chưa bắt đầu | [`output/step_4_7/06_Abstract_Draft_v1.docx`](./output/step_4_7/06_Abstract_Draft_v1.docx) | *(N/A)* |
| **Step 4.8** | Cả nhóm | 08/12/2026 | Chưa bắt đầu | [`output/step_4_8/07_Abstract_Final.docx`](./output/step_4_8/07_Abstract_Final.docx) | `abstract-final-v1` |
| **Step 4.9** | Đại diện nộp bài | 09/12/2026 | Chưa bắt đầu | [`output/step_4_9/08_Submission_Confirmation/`](./output/step_4_9/08_Submission_Confirmation/) | *(N/A)* |

---

## 📐 Cấu trúc thư mục chuẩn hóa

```text
Bao_Cao_NCKH/step4/
├── Huong_dan_STEP4_Nop_Abstract_iCDID2027_Nhom_Hai_Than.docx   # File gốc của Thầy, không sửa
├── README.md                          # Tiến độ, người phụ trách, danh mục đầu ra, link tag git
├── .gitignore                         # Bỏ qua data NetCDF nặng và thông tin nhạy cảm
│
├── src/                               # Code dùng chung (một repo git duy nhất)
│   ├── evaluator/                     # Mô hình đánh giá lộ trình tàu (tính T, P, F, CO2)
│   ├── adapter/                       # Giải mã vector 10D -> 5 waypoints WGS84
│   ├── algorithms/                    # Thuật toán: coa.py, rime.py, hybrid.py
│   └── configs/                       # Cấu hình tàu, vùng, thời gian, FE, population
├── data/                              # Dữ liệu viễn thám cục bộ (ERA5, Copernicus, Natural Earth)
│   └── DATA_README.md                 # Nguồn, vùng, khoảng thời gian, ngày tải
├── scripts/                           # Kịch bản tự động hóa: make_tables.py, plot_convergence.py, plot_routes.py
│
├── work/                              # Nháp và log thô trong quá trình nghiên cứu
│   ├── step_4_1/                      # references/, module_inventory.md (file + commit)
│   ├── step_4_2/                      # tests/, logs/ (runtime profiling 1 FE)
│   ├── step_4_3/                      # test_cases/, logs/ (mã lỗi vi phạm)
│   ├── step_4_4/                      # pilot_logs/ (FE audit, seed)
│   ├── step_4_5/                      # raw_logs/ (từng seed), figures/
│   ├── step_4_6/                      # analysis/, decision_matrix.md
│   ├── step_4_7/                      # drafts/
│   ├── step_4_8/                      # review_notes/, ai_usage_log.md
│   └── step_4_9/                      # author_info/, receipts_and_proof/
│
└── output/                            # Chỉ chứa sản phẩm cuối, bản đã chốt nghiệm thu
    ├── step_4_1/                      # 01_Paper_Scope.docx
    ├── step_4_2/                      # 02_Evaluator_Frozen/ (code_tag.txt, configs/, unit_test_report.md, runtime_benchmark.txt, notes_limits.md)
    ├── step_4_3/                      # 03_Route_Adapter/ (adapter/, test_cases/, sample_valid_route.json, sample_route_map.png)
    ├── step_4_4/                      # 04_COA_RIME_Pilot/ (code_tag.txt, configs/, fe_audit_log.csv, pilot_exploration.csv)
    ├── step_4_5/                      # 05_Preliminary_Results.csv, per_seed_logs/, convergence.png, route_map.png
    ├── step_4_6/                      # 05b_Paper_Decision_Memo.docx
    ├── step_4_7/                      # 06_Abstract_Draft_v1.docx, claim_evidence_table.xlsx
    ├── step_4_8/                      # 07_Abstract_Final.docx, review_notes/, member_confirmations/
    └── step_4_9/                      # 08_Submission_Confirmation/ (submission_id.txt, confirmation_email.pdf, status_screenshots/)
```

---

## 📜 6 Quy tắc quản trị & Đạo đức khoa học

1. **Code chỉ nằm ở `src/`:** Mỗi mốc kỹ thuật đặt một Git tag (`evaluator-frozen-v1`, `adapter-v1`, `hybrid-pilot-v1`). Tại `output/`, ghi tag đó vào `code_tag.txt` thay vì sao chép mã nguồn lặp lại.
2. **`output/` chỉ nhận bản đã chốt:** Toàn bộ nháp, log thử nghiệm và file tạm nằm tại `work/`. Chỉ đưa sang `output/` những tệp đi kèm sản phẩm bắt buộc.
3. **Quy chuẩn đặt tên:** Tên thư mục dùng `snake_case`, không dấu cách, không dấu chấm. Tên 8 sản phẩm giữ nguyên chuẩn của Thầy (`01` đến `08`), riêng memo 4.6 đặt tên `05b_Paper_Decision_Memo.docx`.
4. **Tái lập số liệu tự động:** Bảng tổng hợp số liệu thực nghiệm phải tái tạo được từ `raw_logs/` bằng các script trong `scripts/`, tuyệt đối không nhập tay số liệu.
5. **Truy nguyên nguồn gốc:** Mỗi dòng log thực nghiệm phải đính kèm `git_tag` và `config_hash` để truy ngược chính xác về phiên bản code và cấu hình đã chạy.
6. **Bảo mật thông tin:** Không đưa `receipts_and_proof/` và `author_info/` lên kho lưu trữ công khai để bảo vệ thông tin cá nhân và tài khoản tác giả.
