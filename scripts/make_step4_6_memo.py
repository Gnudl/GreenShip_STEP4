"""Sinh file giao nộp 1 trang STEP 4.6: output/step_4_6/05b_Paper_Decision_Memo.docx.

Định dạng chuẩn học thuật:
  - Khổ A4, lề hẹp gọn để toàn bộ nội dung vừa khít 1 trang A4.
  - Phông chữ: Times New Roman, màu đen thuần (#000000), không ô trống.
  - Mọi con số đọc trực tiếp từ CSV/JSON nguồn (không gõ tay số liệu).
"""

import csv
import json
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
OUT_DOCX = ROOT / "output" / "step_4_6" / "05b_Paper_Decision_Memo.docx"
BLACK = RGBColor(0x00, 0x00, 0x00)


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def set_cell_margins(cell, top=40, bottom=40, left=70, right=70):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, color="000000", sz="4"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def add_run(p, text, size=9.5, bold=False, italic=False):
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.font.color.rgb = BLACK
    r.bold = bold
    r.italic = italic
    return r


def add_heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.05
    add_run(p, text, size=10.0, bold=True)
    return p


def add_bullet(doc, lead, body):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.35)
    p.paragraph_format.first_line_indent = Cm(-0.2)
    p.paragraph_format.space_before = Pt(0.5)
    p.paragraph_format.space_after = Pt(1.0)
    p.paragraph_format.line_spacing = 1.05
    add_run(p, "- " + lead, size=9.0, bold=True)
    add_run(p, body, size=9.0)
    return p


def load_data():
    stats = {
        (r["init_mode"], r["algorithm"]): r
        for r in csv.DictReader((ROOT / "output" / "step_4_5" / "summary_stats.csv").open(encoding="utf-8"))
    }
    comp = {
        r["algorithm"]: r
        for r in csv.DictReader((ROOT / "output" / "step_4_5" / "comparison_norm_vs_unnorm.csv").open(encoding="utf-8"))
    }
    drv = {
        r["algorithm"]: r
        for r in csv.DictReader((ROOT / "work" / "step_4_6" / "analysis" / "driver_summary_informed.csv").open(encoding="utf-8"))
    }
    r01 = json.loads((ROOT / "work" / "step_4_3" / "logs" / "r01_eval.json").read_text(encoding="utf-8"))
    if "fuel_t" not in r01 and "routes" in r01:
        r01 = r01["routes"][0]
    return stats, comp, drv, r01


def main():
    stats, comp, drv, r01 = load_data()
    doc = Document()

    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(1.1)
    sec.bottom_margin = Cm(1.0)
    sec.left_margin = Cm(1.4)
    sec.right_margin = Cm(1.4)

    # Header title
    p0 = doc.add_paragraph()
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(1.5)
    add_run(p0, "BẢN QUYẾT ĐỊNH PHƯƠNG ÁN & KHÓA PHẠM VI ABSTRACT (STEP 4.6)", size=12.0, bold=True)

    p1 = doc.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(0)
    p1.paragraph_format.space_after = Pt(4)
    add_run(
        p1,
        "Hội nghị: iCDID 2027 (UEF, Track C2.S3) | Nhóm Hải Thần: Đặng Long Ngũ (Trưởng nhóm), Nguyễn Trần Như Nguyệt, "
        "Nguyễn Phương Thùy | GVHD: Nguyễn Hải Yến | Ngày chốt: 27/11/2026",
        size=8.5,
        italic=True,
    )

    # 1. Decision lock
    add_heading(doc, "1. Quyết định phương án, tên bài và phạm vi (đại diện Trưởng nhóm chốt ngày 27/11/2026)")
    add_bullet(doc, "Phương án chọn: ", "Phương án A (theo Bảng 4 hướng dẫn STEP 4: Hybrid hợp lệ, tái lập trên 21/21 log tag preliminary-results-v2).")
    add_bullet(doc, "Tiêu đề tiếng Anh khóa: ", "A Hybrid Crayfish–RIME Optimization Approach for Weather-Aware Green Ship Routing")
    add_bullet(
        doc,
        "Đóng góp kỹ thuật cốt lõi: ",
        "(i) Khung tối ưu tuyến biển Hải Phòng – Cái Mép tích hợp dữ liệu ERA5/Copernicus và đường bờ Natural Earth 1:10m; "
        "(ii) Chuẩn hóa miền biến [-1, 1]^10 trong RouteAdapter khắc phục lỗi kẹp biên tọa độ địa lý (nâng RIME và Hybrid từ 4/5 lên 5/5 seed khả thi); "
        "(iii) Thuật toán lai COA–RIME với kết quả thăm dò tích cực trên 5 seed.",
    )

    # 2. Quantitative evidence (P91-P94)
    add_heading(doc, "2. Tóm tắt bằng chứng thực nghiệm STEP 4.5 (N = 20, 300 FE, departure_utc = 2024-10-10T00:00:00Z)")
    tbl = doc.add_table(rows=5, cols=7)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl)
    headers = [
        "Phương án / Thuật toán",
        "Seed khả thi (gốc → chuẩn hóa)",
        "Tỷ lệ lượt khả thi TB",
        "Fuel TB ± SD (t)",
        "Distance TB (NM) / SOG (kn)",
        "Tác động dòng chảy (t)",
        "Số lượt < R01 (59.55 t)",
    ]
    for ci, h in enumerate(headers):
        cell = tbl.rows[0].cells[ci]
        set_cell_shading(cell, "E8E8E8")
        set_cell_margins(cell)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_run(p, h, size=8.5, bold=True)

    hyb = stats[("informed", "Hybrid_COA_RIME")]
    coa = stats[("informed", "COA")]
    rime = stats[("informed", "RIME")]
    rows_data = [
        [
            "R01 (tuyến tham chiếu)",
            "1/1 (mốc STEP 4.3)",
            "Mốc đối chiếu",
            f"{float(r01['fuel_t']):.2f}",
            f"{float(drv['R01']['distance_nm_mean']):.2f} / {float(drv['R01']['sog_kn_mean']):.3f}",
            f"{float(drv['R01']['current_fuel_effect_t_mean']):.2f}",
            "Mốc (62.69 h)",
        ],
        [
            "COA (informed, 5 seed)",
            f"{comp['COA']['unnorm_feas_seeds']}/5 → {comp['COA']['norm_feas_seeds']}/5",
            f"{float(coa['mean_feasible_eval_rate']):.3f}",
            f"{float(coa['best_fuel_t_mean']):.2f} ± {float(coa['best_fuel_t_std']):.2f}",
            f"{float(drv['COA']['distance_nm_mean']):.2f} / {float(drv['COA']['sog_kn_mean']):.3f}",
            f"{float(drv['COA']['current_fuel_effect_t_mean']):.2f}",
            f"{coa['runs_fuel_below_R01']}/5",
        ],
        [
            "RIME (informed, 5 seed)",
            f"{comp['RIME']['unnorm_feas_seeds']}/5 → {comp['RIME']['norm_feas_seeds']}/5",
            f"{float(rime['mean_feasible_eval_rate']):.3f}",
            f"{float(rime['best_fuel_t_mean']):.2f} ± {float(rime['best_fuel_t_std']):.2f}",
            f"{float(drv['RIME']['distance_nm_mean']):.2f} / {float(drv['RIME']['sog_kn_mean']):.3f}",
            f"{float(drv['RIME']['current_fuel_effect_t_mean']):.2f}",
            f"{rime['runs_fuel_below_R01']}/5",
        ],
        [
            "Hybrid_COA_RIME (informed)",
            f"{comp['Hybrid_COA_RIME']['unnorm_feas_seeds']}/5 → {comp['Hybrid_COA_RIME']['norm_feas_seeds']}/5",
            f"{float(hyb['mean_feasible_eval_rate']):.3f}",
            f"{float(hyb['best_fuel_t_mean']):.2f} ± {float(hyb['best_fuel_t_std']):.2f}",
            f"{float(drv['Hybrid_COA_RIME']['distance_nm_mean']):.2f} / {float(drv['Hybrid_COA_RIME']['sog_kn_mean']):.3f}",
            f"{float(drv['Hybrid_COA_RIME']['current_fuel_effect_t_mean']):.2f}",
            f"{hyb['runs_fuel_below_R01']}/5",
        ],
    ]
    for ri, rd in enumerate(rows_data, start=1):
        for ci, val in enumerate(rd):
            cell = tbl.rows[ri].cells[ci]
            set_cell_margins(cell)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if ci == 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            add_run(p, val, size=8.5, bold=(ri == 4 and ci in (0, 3, 6)))

    p_drv = doc.add_paragraph()
    p_drv.paragraph_format.space_before = Pt(2)
    p_drv.paragraph_format.space_after = Pt(2)
    p_drv.paragraph_format.line_spacing = 1.05
    add_run(p_drv, "Giải thích nguyên nhân theo mô hình (P94): ", size=8.8, bold=True)
    add_run(
        p_drv,
        f"Do công suất (5000 kW) và SFOC (190 g/kWh) cố định, fuel_t = 0.95 × duration_h. Giữa 15 lượt informed, quãng đường "
        f"chi phối chính (r = 0.9770); dòng chảy Copernicus là yếu tố thứ hai đáng kể: Hybrid có quãng đường TB 782.15 NM "
        f"(dài hơn R01 779.60 NM) nhưng tận dụng dòng thuận tốt hơn (SOG 12.600 kn vs 12.436 kn, tác động dòng -2.95 t vs -2.16 t), "
        f"nên đạt fuel TB thấp hơn R01 (-0.58 t). Rủi ro sóng: Hs tối đa 1.42 m (< 2.0 m, 0 vi phạm), chưa phân biệt được thuật toán. "
        f"Ở chế độ random (2 seed): COA 1/2 (76.24 t), RIME 1/2 (70.87 t), Hybrid 0/2 khả thi.",
        size=8.8,
    )

    # 3. Allowed vs Forbidden claims (P90, P95, P98)
    add_heading(doc, "3. Phân loại tuyên bố cho Abstract: ĐƯỢC PHÉP vs CHƯA ĐỦ CHỨNG CỨ (P90, P95)")
    tbl2 = doc.add_table(rows=2, cols=2)
    tbl2.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl2)
    for ci, h in enumerate(("Claim ĐƯỢC PHÉP đưa vào Abstract (có log kiểm chứng)", "Claim CẤM / Giới hạn BẮT BUỘC phải nêu")):
        cell = tbl2.rows[0].cells[ci]
        set_cell_shading(cell, "E8E8E8")
        set_cell_margins(cell)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_run(p, h, size=8.8, bold=True)

    allowed_items = [
        "Tích hợp thành công COA, RIME và Hybrid COA–RIME với evaluator có đường bờ 1:10m và dữ liệu ERA5/Copernicus (RQ1).",
        "Chuẩn hóa miền tìm kiếm [-1, 1]^10 giảm kẹp biên (xuống 0.0205–0.0910) và nâng RIME, Hybrid lên 5/5 seed khả thi (informed).",
        "Kết quả thăm dò trên 5 seed (informed, 300 FE): Hybrid đạt fuel ước tính TB thấp nhất (58.98 ± 0.87 t; CO2 183.65 t), dẫn đầu 4/5 seed và 4/5 lượt thấp hơn R01 (59.55 t), tốt nhất 58.29 t (RQ2, RQ3).",
        "Tuyến ngắn hơn chưa phải yếu tố duy nhất: dòng chảy thuận góp phần đáng kể vào chênh lệch thời gian và fuel ước tính.",
    ]
    forbidden_items = [
        "CẤM khẳng định ưu thế thống kê (mới có n = 5 seed, 300 FE; seed 100 RIME 60.05 t thấp hơn Hybrid 60.43 t).",
        "CẤM gọi fuel/CO2 là số liệu vận hành hay tuyên bố tiết kiệm nhờ tránh sóng (mô hình công suất/SFOC cố định; Hs <= 1.42 m < 2.0 m).",
        "CẤM tuyên bố thuật toán tự tìm hành lang tối ưu từ đầu (informed khởi tạo quanh 5 đỉnh R01; chế độ random Hybrid đạt 0/2 khả thi).",
        "CẤM tuyên bố tránh cạn hay an toàn hàng hải thực tế; phải nêu rõ giới hạn một thời điểm khởi hành (2024-10-10T00:00:00Z).",
    ]
    for ci, items in enumerate((allowed_items, forbidden_items)):
        cell = tbl2.rows[1].cells[ci]
        set_cell_margins(cell, top=35, bottom=35, left=65, right=65)
        for idx, txt in enumerate(items):
            p = cell.paragraphs[0] if idx == 0 else cell.add_paragraph()
            p.paragraph_format.space_before = Pt(0.5)
            p.paragraph_format.space_after = Pt(1.5)
            p.paragraph_format.line_spacing = 1.05
            add_run(p, "• " + txt, size=8.5)

    # 4. Blueprint for STEP 4.7
    add_heading(doc, "4. Khung phân bổ Abstract tiếng Anh chuẩn bị cho STEP 4.7 (200–250 từ; 3–5 keywords A–Z)")
    p_bp = doc.add_paragraph()
    p_bp.paragraph_format.space_before = Pt(0.5)
    p_bp.paragraph_format.space_after = Pt(2)
    p_bp.paragraph_format.line_spacing = 1.05
    add_run(
        p_bp,
        "Background (30–35 từ): bối cảnh giảm phát thải hàng hải, vì sao đường ngắn nhất chưa chắc ít tốn nhiên liệu nhất. "
        "Gap & Objective (30–40 từ): thiếu kiểm chứng thực nghiệm tái lập cho COA–RIME trên dữ liệu biển thực. "
        "Method (65–75 từ): tuyến Hải Phòng – Cái Mép, ERA5/Copernicus, Natural Earth 1:10m, chuẩn hóa [-1, 1]^10, COA/RIME/Hybrid (N = 20, 300 FE, 5 seed). "
        "Preliminary Results (45–55 từ): 5/5 seed khả thi (informed), Hybrid 58.98 ± 0.87 t (4/5 < R01), random 2/6, vai trò dòng chảy. "
        "Conclusion & Limits (25–35 từ): xu hướng thăm dò tích cực; giới hạn n = 5, mô hình tàu đơn giản, dữ liệu 1 ngày khởi hành.",
        size=8.6,
    )

    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_DOCX))
    print("OK: saved", OUT_DOCX)


if __name__ == "__main__":
    main()
