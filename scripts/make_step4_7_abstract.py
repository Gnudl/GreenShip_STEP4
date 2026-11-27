"""Sinh bộ sản phẩm STEP 4.7 gồm 2 file tách biệt rõ ràng:
  1. output/step_4_7/06_Abstract_Draft_v1.docx:
       Đúng 1 trang A4 thuần tiếng Anh (Title, Authors, HUIT Affiliation, Abstract 1 đoạn liền mạch
       ~220–235 từ, Keywords A–Z) — không trộn tiếng Việt hay bảng đối chiếu nội bộ.
  2. output/step_4_7/06b_Claim_Evidence_Mapping.docx:
       Bản chú thích cấu phần (background / purpose / method / findings / conclusion) theo mẫu
       bài Tạp chí Giáo dục và Bảng đối chiếu từng câu (S1–S8) với file bằng chứng nguồn.

Định dạng chuẩn: Times New Roman 13pt (tiêu đề chính & heading 14pt đậm), màu đen #000000, 0 ô trống.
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
OUT_ABSTRACT = ROOT / "output" / "step_4_7" / "06_Abstract_Draft_v1.docx"
OUT_MAPPING = ROOT / "output" / "step_4_7" / "06b_Claim_Evidence_Mapping.docx"
BLACK = RGBColor(0x00, 0x00, 0x00)


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def set_cell_margins(cell, top=55, bottom=55, left=80, right=80):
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


def add_run(p, text, size=13.0, bold=False, italic=False, superscript=False, subscript=False):
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.font.color.rgb = BLACK
    r.bold = bold
    r.italic = italic
    if superscript:
        r.font.superscript = True
    if subscript:
        r.font.subscript = True
    return r


def new_doc():
    doc = Document()
    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Times New Roman"
    normal_style.font.size = Pt(13.0)
    normal_style.font.color.rgb = BLACK
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.0)
    sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(2.0)
    return doc


def load_numbers():
    stats = {
        (r["init_mode"], r["algorithm"]): r
        for r in csv.DictReader((ROOT / "output" / "step_4_5" / "summary_stats.csv").open(encoding="utf-8"))
    }
    runs = list(csv.DictReader((ROOT / "output" / "step_4_5" / "05_Preliminary_Results.csv").open(encoding="utf-8")))
    drv = {
        r["algorithm"]: r
        for r in csv.DictReader((ROOT / "work" / "step_4_6" / "analysis" / "driver_summary_informed.csv").open(encoding="utf-8"))
    }
    r01 = json.loads((ROOT / "work" / "step_4_3" / "logs" / "r01_eval.json").read_text(encoding="utf-8"))
    if "fuel_t" not in r01 and "routes" in r01:
        r01 = r01["routes"][0]
    hs_max = max(float(r["hs_max_m"]) for r in runs if r["hs_max_m"] != "")
    return stats, drv, r01, hs_max


def main():
    stats, drv, r01, hs_max = load_numbers()
    hyb = stats[("informed", "Hybrid_COA_RIME")]
    coa = stats[("informed", "COA")]
    rime = stats[("informed", "RIME")]

    hyb_mean = f"{float(hyb['best_fuel_t_mean']):.2f}"
    coa_mean = f"{float(coa['best_fuel_t_mean']):.2f}"
    rime_mean = f"{float(rime['best_fuel_t_mean']):.2f}"
    r01_fuel = f"{float(r01['fuel_t']):.2f}"

    # 8 câu mạch lạc, sáng thoáng, 1 đoạn liền mạch chuẩn Abstract quốc tế (chỉ 1 cặp ngoặc định nghĩa COA)
    s1 = (
        "Reducing fuel consumption and greenhouse emissions is a central priority in green ship routing, "
        "yet the shortest geographic path rarely minimizes energy use when ocean currents and sea states "
        "vary along a voyage."
    )
    s2 = (
        "Although metaheuristic optimization supports weather-aware routing, the Crayfish Optimization "
        "Algorithm (COA) and RIME remain lightly examined on real marine datasets under reproducible constraints."
    )
    s3 = (
        "This paper investigates whether a hybrid COA–RIME optimizer can generate lower-fuel coastal routes "
        "than standalone baselines."
    )
    s4 = (
        "Using a Hai Phong–Cai Mep case study, we integrate Natural Earth coastlines, Copernicus ocean currents, "
        "and ERA5 wave data into a waypoint-based evaluator with hard land-avoidance and soft wave-risk "
        "constraints under a simplified constant-power ship model."
    )
    s5 = (
        "Search bounds are normalized symmetrically to reduce boundary clipping, and COA, RIME, and hybrid "
        "COA–RIME are benchmarked across five informed and two random seeds under equal evaluation budgets."
    )
    s6 = (
        f"Preliminary informed-initialization results show that all three methods consistently locate feasible "
        f"routes, with hybrid COA–RIME reaching the lowest mean estimated fuel consumption at {hyb_mean} t versus "
        f"{coa_mean} t for COA, {rime_mean} t for RIME, and {r01_fuel} t for the reference route by exploiting "
        f"favorable currents."
    )
    s7 = (
        "However, random initialization rarely finds feasible paths, and mild waves prevent testing "
        "severe-weather avoidance."
    )
    s8 = (
        "Therefore, these exploratory findings indicate useful corridor refinement, though conclusions remain "
        "bounded by small sample size, seeded initialization, single-departure historical data, and a simplified "
        "vessel model unsuitable for operational navigation."
    )

    abstract_text = " ".join([s1, s2, s3, s4, s5, s6, s7, s8])
    wc_split = len(abstract_text.split())

    # =========================================================================
    # FILE 1: 06_Abstract_Draft_v1.docx — ĐÚNG 1 TRANG A4 THUẦN ABSTRACT TIẾNG ANH
    # =========================================================================
    doc1 = new_doc()

    p_title = doc1.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(8)
    p_title.paragraph_format.line_spacing = 1.15
    add_run(
        p_title,
        "A Hybrid Crayfish–RIME Optimization Approach for Weather-Aware Green Ship Routing",
        size=14.0,
        bold=True,
    )

    p_auth = doc1.add_paragraph()
    p_auth.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_auth.paragraph_format.space_before = Pt(0)
    p_auth.paragraph_format.space_after = Pt(4)
    p_auth.paragraph_format.line_spacing = 1.15
    for idx, (name, sup) in enumerate([
        ("Dang Long Ngu", "1"),
        ("Nguyen Tran Nhu Nguyet", "1"),
        ("Nguyen Phuong Thuy", "1"),
        ("Nguyen Hai Yen", "1*"),
    ]):
        if idx > 0:
            add_run(p_auth, ", ", size=13.0)
        add_run(p_auth, name, size=13.0)
        add_run(p_auth, sup, size=13.0, superscript=True)

    p_aff = doc1.add_paragraph()
    p_aff.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_aff.paragraph_format.space_before = Pt(0)
    p_aff.paragraph_format.space_after = Pt(4)
    p_aff.paragraph_format.line_spacing = 1.15
    add_run(p_aff, "1", size=13.0, superscript=True)
    add_run(
        p_aff,
        "Ho Chi Minh City University of Industry and Trade (HUIT), Ho Chi Minh City, Vietnam",
        size=13.0,
        italic=True,
    )

    p_corr = doc1.add_paragraph()
    p_corr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_corr.paragraph_format.space_before = Pt(0)
    p_corr.paragraph_format.space_after = Pt(14)
    p_corr.paragraph_format.line_spacing = 1.15
    add_run(
        p_corr,
        "*Corresponding author: Email: [to be finalized]; Phone: [to be finalized]",
        size=13.0,
        italic=True,
    )

    p_h_abs = doc1.add_paragraph()
    p_h_abs.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_h_abs.paragraph_format.space_before = Pt(0)
    p_h_abs.paragraph_format.space_after = Pt(6)
    add_run(p_h_abs, "Abstract", size=14.0, bold=True)

    p_abs = doc1.add_paragraph()
    p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_abs.paragraph_format.space_before = Pt(0)
    p_abs.paragraph_format.space_after = Pt(10)
    p_abs.paragraph_format.line_spacing = 1.15
    add_run(p_abs, abstract_text, size=13.0)

    p_kw = doc1.add_paragraph()
    p_kw.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_kw.paragraph_format.space_before = Pt(0)
    p_kw.paragraph_format.space_after = Pt(0)
    p_kw.paragraph_format.line_spacing = 1.15
    add_run(p_kw, "Keywords: ", size=13.0, bold=True)
    add_run(
        p_kw,
        "Crayfish Optimization Algorithm, Green ship routing, Metaheuristic optimization, RIME, Weather-aware routing.",
        size=13.0,
    )

    OUT_ABSTRACT.parent.mkdir(parents=True, exist_ok=True)
    doc1.save(str(OUT_ABSTRACT))

    # =========================================================================
    # FILE 2: 06b_Claim_Evidence_Mapping.docx — CHÚ THÍCH CẤU PHẦN & ĐỐI CHIẾU BẰNG CHỨNG
    # =========================================================================
    doc2 = new_doc()

    p2_t = doc2.add_paragraph()
    p2_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2_t.paragraph_format.space_before = Pt(0)
    p2_t.paragraph_format.space_after = Pt(8)
    add_run(p2_t, "PHỤ LỤC ĐỐI CHIẾU CẤU TRÚC VÀ BẰNG CHỨNG ABSTRACT (STEP 4.7)", size=14.0, bold=True)

    p2_h1 = doc2.add_paragraph()
    p2_h1.paragraph_format.space_before = Pt(4)
    p2_h1.paragraph_format.space_after = Pt(4)
    add_run(p2_h1, "1. Phân tách 5 thành phần cấu trúc (theo mẫu Tạp chí Giáo dục)", size=13.0, bold=True)

    # Hiển thị khung đóng hộp chú thích cấu phần giống hệt ảnh ví dụ Pham & Nguyen (2020)
    box = doc2.add_table(rows=1, cols=1)
    box.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(box)
    cell = box.rows[0].cells[0]
    set_cell_margins(cell, top=80, bottom=80, left=110, right=110)
    pb = cell.paragraphs[0]
    pb.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pb.paragraph_format.space_before = Pt(0)
    pb.paragraph_format.space_after = Pt(0)
    pb.paragraph_format.line_spacing = 1.15
    add_run(pb, s1[:-1] + " ", size=13.0)
    add_run(pb, "(background)", size=13.0, bold=True)
    add_run(pb, ". " + s2 + " " + s3[:-1] + " ", size=13.0)
    add_run(pb, "(purpose)", size=13.0, bold=True)
    add_run(pb, ". " + s4 + " " + s5[:-1] + " ", size=13.0)
    add_run(pb, "(method)", size=13.0, bold=True)
    add_run(pb, ". " + s6 + " " + s7[:-1] + " ", size=13.0)
    add_run(pb, "(findings)", size=13.0, bold=True)
    add_run(pb, ". " + s8[:-1] + " ", size=13.0)
    add_run(pb, "(conclusion)", size=13.0, bold=True)
    add_run(pb, ".", size=13.0)

    p2_h2 = doc2.add_paragraph()
    p2_h2.paragraph_format.space_before = Pt(10)
    p2_h2.paragraph_format.space_after = Pt(4)
    add_run(p2_h2, "2. Bảng đối chiếu từng câu với file bằng chứng kiểm chứng", size=13.0, bold=True)

    claims = [
        (
            "S1\n(Background)",
            "Giảm nhiên liệu và phát thải hàng hải là ưu tiên lớn; đường ngắn nhất chưa chắc tiêu hao ít nhất khi dòng chảy và trạng thái biển biến đổi.",
            "output/step_4_1/01_Paper_Scope.docx; work/step_4_6/analysis/driver_summary_informed.csv (Hybrid 782.15 NM > R01 779.60 NM nhưng 58.98 t < 59.55 t nhờ dòng chảy).",
        ),
        (
            "S2–S3\n(Purpose)",
            "COA và RIME còn ít kiểm chứng trên dữ liệu biển thực có ràng buộc tái lập; nghiên cứu đánh giá Hybrid COA–RIME so với thuật toán độc lập.",
            "output/step_4_1/01_Paper_Scope.docx (RQ1–RQ3; COA: Jia et al., 2023; RIME: Su et al., 2023); output/step_4_6/05b_Paper_Decision_Memo.docx.",
        ),
        (
            "S4\n(Method – Data)",
            "Tuyến Hải Phòng – Cái Mép; tích hợp đường bờ Natural Earth 1:10m, dòng chảy Copernicus, sóng ERA5 vào bộ đánh giá waypoint với ràng buộc cứng đất liền, ràng buộc mềm sóng và mô hình tàu công suất cố định.",
            "src/configs/scenario.yaml; src/configs/ship.json (5000 kW, 190 g/kWh); data/DATA_README.md; output/step_4_2/02_Evaluator_Frozen/notes_limits.md; src/adapter/route_adapter.py.",
        ),
        (
            "S5\n(Method – Setup)",
            "Chuẩn hóa miền tìm kiếm đối xứng giảm kẹp biên; so sánh COA, RIME, Hybrid trên 5 seed informed và 2 seed random cùng ngân sách đánh giá.",
            "src/adapter/route_adapter.py (miền [-1, 1]¹⁰); work/step_4_3/test_cases/test_normalization.py (2/2 đạt); work/step_4_5/raw_logs/main/*.json; output/step_4_5/comparison_norm_vs_unnorm.csv; output/step_4_5/05_Preliminary_Results.csv (20 cá thể, 300 FE, kẹp biên FE 101–300 nhóm informed: 0.0205–0.0910).",
        ),
        (
            "S6\n(Findings – Informed)",
            f"informed: cả 3 đều tìm thấy tuyến khả thi (5/5 seed); Hybrid đạt nhiên liệu ước tính trung bình thấp nhất ({hyb_mean} t) so với COA ({coa_mean} t), RIME ({rime_mean} t) và R01 ({r01_fuel} t) nhờ tận dụng dòng chảy thuận.",
            f"output/step_4_5/summary_stats.csv (Hybrid 58.98 ± 0.87 t, 183.65 t CO₂); output/step_4_5/05_Preliminary_Results.csv (4/5 seed < R01); work/step_4_3/logs/r01_eval.json; work/step_4_6/analysis/driver_summary_informed.csv (SOG {float(drv['Hybrid_COA_RIME']['sog_kn_mean']):.3f} so với {float(drv['R01']['sog_kn_mean']):.3f} kn; tác động dòng -2.95 t so với -2.16 t).",
        ),
        (
            "S7\n(Findings – Random & Wave)",
            "Khởi tạo ngẫu nhiên hiếm tìm thấy tuyến khả thi; điều kiện sóng êm chưa kiểm thử được khả năng tránh sóng lớn.",
            f"output/step_4_5/summary_stats.csv (random: 2/6 lượt khả thi, Hybrid 0/2); output/step_4_5/05_Preliminary_Results.csv (hs_max_m tối đa {hs_max:.2f} m < 2.0 m, 0 vi phạm).",
        ),
        (
            "S8\n(Conclusion & Limits)",
            "Kết quả thăm dò cho thấy tín hiệu tinh chỉnh hành lang tích cực, song chịu giới hạn cỡ mẫu nhỏ (n = 5), khởi tạo định hướng quanh R01, dữ liệu lịch sử một mốc khởi hành và mô hình tàu giản lược không dùng cho dẫn đường thực tế.",
            "output/step_4_6/05b_Paper_Decision_Memo.docx (Mục 4); output/step_4_2/02_Evaluator_Frozen/notes_limits.md; output/step_4_5/summary_table.md.",
        ),
    ]

    tbl = doc2.add_table(rows=len(claims) + 1, cols=3)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl)
    for ci, h in enumerate(("Câu / Cấu phần", "Tuyên bố chính", "File bằng chứng nguồn")):
        c = tbl.rows[0].cells[ci]
        set_cell_shading(c, "E8E8E8")
        set_cell_margins(c)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_run(p, h, size=13.0, bold=True)

    for ri, (tag, c_txt, e_txt) in enumerate(claims, start=1):
        for ci, val in enumerate((tag, c_txt, e_txt)):
            c = tbl.rows[ri].cells[ci]
            set_cell_margins(c)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci == 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.10
            add_run(p, val, size=13.0, bold=(ci == 0))

    doc2.save(str(OUT_MAPPING))
    print(f"OK: saved {OUT_ABSTRACT} and {OUT_MAPPING} | abstract_words_split={wc_split}")


if __name__ == "__main__":
    main()
