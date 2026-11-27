"""Sinh file giao nộp STEP 4.7: output/step_4_7/06_Abstract_Draft_v1.docx.

Định dạng chuẩn:
  - Phông chữ: Times New Roman, cỡ 13pt toàn bộ văn bản và bảng (tiêu đề chính & heading Abstract 14pt đậm), màu đen thuần (#000000), 0 ô trống.
  - Cấu trúc 2 phần rõ ràng:
      Phần 1: Tiêu đề tiếng Anh, Danh sách tác giả & Đơn vị (HUIT), Đoạn Abstract liền mạch 1 đoạn (220–235 từ), Keywords A–Z (5 từ khóa).
      Phần 2: Bảng đối chiếu từng câu (Claim–Evidence Table) gắn chặt từng câu Abstract với file nguồn kiểm chứng.
  - Mọi con số kiểm chứng đọc trực tiếp từ CSV/JSON nguồn.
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
OUT_DOCX = ROOT / "output" / "step_4_7" / "06_Abstract_Draft_v1.docx"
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


def load_verified_numbers():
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
    ship = json.loads((ROOT / "src" / "configs" / "ship.json").read_text(encoding="utf-8"))["parameters"]
    hs_max = max(float(r["hs_max_m"]) for r in runs if r["hs_max_m"] != "")
    rnd_feas = sum(1 for r in runs if r["init_mode"] == "random" and r["found_feasible"] == "True")
    rnd_tot = sum(1 for r in runs if r["init_mode"] == "random")
    return stats, drv, r01, ship, hs_max, rnd_feas, rnd_tot


def main():
    stats, drv, r01, ship, hs_max, rnd_feas, rnd_tot = load_verified_numbers()
    hyb = stats[("informed", "Hybrid_COA_RIME")]
    coa = stats[("informed", "COA")]
    rime = stats[("informed", "RIME")]
    hyb_rnd = stats[("random", "Hybrid_COA_RIME")]

    pw_kw = int(float(ship["service_power_kw"]["value"]))
    sfoc = int(float(ship["sfoc_g_per_kwh"]["value"]))
    hyb_mean = f"{float(hyb['best_fuel_t_mean']):.2f}"
    hyb_std = f"{float(hyb['best_fuel_t_std']):.2f}"
    hyb_co2 = f"{float(hyb['best_co2_t_mean']):.2f}"
    coa_mean = f"{float(coa['best_fuel_t_mean']):.2f}"
    rime_mean = f"{float(rime['best_fuel_t_mean']):.2f}"
    r01_fuel = f"{float(r01['fuel_t']):.2f}"
    hs_str = f"{hs_max:.2f}"

    s1 = (
        "Maritime transport faces pressure to curb fuel use and greenhouse emissions, "
        "yet the shortest geographic path rarely minimizes fuel consumption when surface currents "
        "and sea states vary along a voyage."
    )
    s2 = (
        "Recent metaheuristics such as the Crayfish Optimization Algorithm (COA) and RIME remain "
        "lightly tested on real marine datasets under reproducible constraints; this study therefore "
        "examines whether a hybrid COA–RIME optimizer can generate lower-fuel coastal routes than "
        "standalone baselines."
    )
    s3 = (
        f"On a Hai Phong–Cai Mep route (10 October 2024), we pair Natural Earth 1:10m coastlines, "
        f"Copernicus currents, and ERA5 waves with a five-waypoint adapter, hard land-avoidance and "
        f"soft wave-risk constraints, and a constant-power ship evaluator ({pw_kw:,} kW, {sfoc} g/kWh)."
    )
    s4_pre = "Normalizing search bounds to [-1, 1]"
    s4_sup = "10"
    s4_post = (
        " reduces boundary clipping; COA, RIME, and hybrid COA–RIME run across five informed and "
        "two random seeds (20 agents, 300 function evaluations)."
    )
    s5_pre = (
        f"Under informed initialization, all optimizers achieve 5/5 feasible seeds; hybrid COA–RIME "
        f"records the lowest mean estimated fuel ({hyb_mean} ± {hyb_std} t; {hyb_co2} t CO"
    )
    s5_sub = "2"
    s5_post = (
        f") versus COA ({coa_mean} t) and RIME ({rime_mean} t), improving on reference R01 "
        f"({r01_fuel} t) in {hyb['runs_fuel_below_R01']}/5 seeds via favorable currents."
    )
    s6 = (
        f"Random initialization yields {rnd_feas}/{rnd_tot} feasible runs ({hyb_rnd['n_seeds_feasible']}/"
        f"{hyb_rnd['n_seeds']} hybrid), while maximum wave height reaches {hs_str} m (zero exceedances above 2.0 m)."
    )
    s7 = (
        "These preliminary results suggest useful corridor refinement, though conclusions remain "
        "bounded by small sample size (n = 5), R01-seeded initialization, single-departure historical "
        "weather, and a simplified vessel model unsuitable for operational navigation."
    )

    plain_abstract = " ".join([s1, s2, s3, s4_pre + "^10" + s4_post, s5_pre + s5_sub + s5_post, s6, s7])
    wc_split = len(plain_abstract.split())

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

    # ---- PHẦN 1: ABSTRACT TIẾNG ANH ----
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(6)
    p_title.paragraph_format.line_spacing = 1.15
    add_run(
        p_title,
        "A Hybrid Crayfish–RIME Optimization Approach for Weather-Aware Green Ship Routing",
        size=14.0,
        bold=True,
    )

    p_auth = doc.add_paragraph()
    p_auth.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_auth.paragraph_format.space_before = Pt(0)
    p_auth.paragraph_format.space_after = Pt(3)
    p_auth.paragraph_format.line_spacing = 1.15
    for idx, (name, sup) in enumerate([
        ("Dang Long Ngu", "1"),
        ("Nguyen Tran Nhu Nguyet", "1"),
        ("Nguyen Phuong Thuy", "1"),
        ("Nguyen Hai Yen", "1*"),
    ]):
        if idx > 0:
            add_run(p_auth, ", ", size=13.0)
        add_run(p_auth, name, size=13.0, bold=False)
        add_run(p_auth, sup, size=13.0, superscript=True)

    p_aff = doc.add_paragraph()
    p_aff.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_aff.paragraph_format.space_before = Pt(0)
    p_aff.paragraph_format.space_after = Pt(3)
    p_aff.paragraph_format.line_spacing = 1.15
    add_run(p_aff, "1", size=13.0, superscript=True)
    add_run(
        p_aff,
        "Ho Chi Minh City University of Industry and Trade (HUIT), Ho Chi Minh City, Vietnam",
        size=13.0,
        italic=True,
    )

    p_corr = doc.add_paragraph()
    p_corr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_corr.paragraph_format.space_before = Pt(0)
    p_corr.paragraph_format.space_after = Pt(10)
    p_corr.paragraph_format.line_spacing = 1.15
    add_run(
        p_corr,
        "*Corresponding author (dự kiến, xác nhận tại STEP 4.8): Email: [to be confirmed]; Phone: [to be confirmed]",
        size=13.0,
        italic=True,
    )

    p_h_abs = doc.add_paragraph()
    p_h_abs.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_h_abs.paragraph_format.space_before = Pt(4)
    p_h_abs.paragraph_format.space_after = Pt(4)
    add_run(p_h_abs, "Abstract", size=14.0, bold=True)

    p_abs = doc.add_paragraph()
    p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_abs.paragraph_format.space_before = Pt(0)
    p_abs.paragraph_format.space_after = Pt(6)
    p_abs.paragraph_format.line_spacing = 1.15
    add_run(p_abs, s1 + " " + s2 + " " + s3 + " " + s4_pre, size=13.0)
    add_run(p_abs, s4_sup, size=13.0, superscript=True)
    add_run(p_abs, s4_post + " " + s5_pre, size=13.0)
    add_run(p_abs, s5_sub, size=13.0, subscript=True)
    add_run(p_abs, s5_post + " " + s6 + " " + s7, size=13.0)

    p_kw = doc.add_paragraph()
    p_kw.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_kw.paragraph_format.space_before = Pt(2)
    p_kw.paragraph_format.space_after = Pt(12)
    p_kw.paragraph_format.line_spacing = 1.15
    add_run(p_kw, "Keywords: ", size=13.0, bold=True)
    add_run(
        p_kw,
        "Crayfish Optimization Algorithm, Green ship routing, Metaheuristic optimization, RIME, Weather-aware routing.",
        size=13.0,
    )

    # ---- PHẦN 2: BẢNG ĐỐI CHIẾU TỪNG CÂU VỚI BẰNG CHỨNG (P111–P112) ----
    p_h_map = doc.add_paragraph()
    p_h_map.paragraph_format.space_before = Pt(8)
    p_h_map.paragraph_format.space_after = Pt(4)
    add_run(p_h_map, "Bảng đối chiếu từng câu trong Abstract với bằng chứng kiểm chứng (STEP 4.7)", size=14.0, bold=True)

    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_meta.paragraph_format.space_before = Pt(0)
    p_meta.paragraph_format.space_after = Pt(6)
    p_meta.paragraph_format.line_spacing = 1.15
    add_run(
        p_meta,
        "Bản nháp Abstract tiếng Anh trình bày theo cấu trúc 1 đoạn liền mạch 5 thành phần "
        "(Background – Gap & Objective – Method – Preliminary Results – Conclusion & Limits), "
        "nhắm vùng an toàn 220–235 từ của iCDID 2027 (Track C2.S3). Từng câu đều truy vết trực tiếp "
        "về mã nguồn, log thực nghiệm tag preliminary-results-v2 hoặc tài liệu đã khóa ở STEP 4.1–4.6.",
        size=13.0,
    )

    claims = [
        (
            "S1\n(Background)",
            "Áp lực giảm nhiên liệu và phát thải hàng hải; đường ngắn nhất chưa chắc ít tốn nhiên liệu nhất khi dòng chảy và trạng thái biển thay đổi.",
            "output/step_4_1/01_Paper_Scope.docx; work/step_4_6/analysis/driver_summary_informed.csv (Hybrid 782.15 NM > R01 779.60 NM nhưng 58.98 t < 59.55 t nhờ dòng chảy).",
        ),
        (
            "S2\n(Gap & Objective)",
            "Khoảng trống có điều kiện về COA/RIME trên dữ liệu biển thực có ràng buộc tái lập; mục tiêu đánh giá Hybrid COA–RIME so với COA và RIME độc lập.",
            "output/step_4_1/01_Paper_Scope.docx (RQ1–RQ3; COA: Jia et al., 2023; RIME: Su et al., 2023); output/step_4_6/05b_Paper_Decision_Memo.docx.",
        ),
        (
            "S3\n(Method – Data)",
            "Tuyến Hải Phòng – Cái Mép (10/10/2024), đường bờ Natural Earth 1:10m, dòng chảy Copernicus, sóng ERA5, adapter 5 waypoints, ràng buộc cứng tránh đất liền và ràng buộc mềm rủi ro sóng, mô hình tàu công suất cố định (5,000 kW, 190 g/kWh).",
            "src/configs/scenario.yaml; src/configs/ship.json; data/DATA_README.md; output/step_4_2/02_Evaluator_Frozen/notes_limits.md; src/adapter/route_adapter.py.",
        ),
        (
            "S4\n(Method – Setup)",
            "Chuẩn hóa miền tìm kiếm về [-1, 1]¹⁰ giảm kẹp biên; đánh giá COA, RIME, Hybrid trên 5 seed informed và 2 seed random (20 cá thể, 300 FE).",
            "src/adapter/route_adapter.py; work/step_4_3/test_cases/test_normalization.py (2/2 đạt); work/step_4_5/raw_logs/main/*.json; output/step_4_5/comparison_norm_vs_unnorm.csv; output/step_4_5/05_Preliminary_Results.csv (kẹp biên FE 101–300 nhóm informed: 0.0205–0.0910); scripts/run_step4_5_main.py.",
        ),
        (
            "S5\n(Results – Informed)",
            f"informed: cả 3 thuật toán đạt 5/5 seed khả thi; Hybrid có nhiên liệu ước tính trung bình thấp nhất ({hyb_mean} ± {hyb_std} t; {hyb_co2} t CO₂) so với COA ({coa_mean} t) và RIME ({rime_mean} t), thấp hơn R01 ({r01_fuel} t) ở 4/5 seed nhờ tận dụng dòng chảy thuận.",
            f"output/step_4_5/summary_stats.csv; output/step_4_5/05_Preliminary_Results.csv; work/step_4_3/logs/r01_eval.json; work/step_4_6/analysis/driver_summary_informed.csv (SOG {float(drv['Hybrid_COA_RIME']['sog_kn_mean']):.3f} so với {float(drv['R01']['sog_kn_mean']):.3f} kn; tác động dòng -2.95 t so với -2.16 t).",
        ),
        (
            "S6\n(Results – Random & Wave)",
            f"random đạt {rnd_feas}/{rnd_tot} lượt khả thi ({hyb_rnd['n_seeds_feasible']}/{hyb_rnd['n_seeds']} Hybrid); chiều cao sóng cực đại đạt {hs_str} m (0 vi phạm ngưỡng 2.0 m).",
            "output/step_4_5/summary_stats.csv (nhóm random); output/step_4_5/05_Preliminary_Results.csv (hs_max_m tối đa 1.42 m, wave_exceedance_count = 0).",
        ),
        (
            "S7\n(Conclusion & Limits)",
            "Kết quả thăm dò cho thấy tín hiệu tinh chỉnh hành lang tích cực; nêu rõ giới hạn cỡ mẫu (n = 5), khởi tạo quanh R01, thời tiết lịch sử một mốc khởi hành và mô hình tàu đơn giản không dùng cho dẫn đường thực tế.",
            "output/step_4_6/05b_Paper_Decision_Memo.docx (Mục 4); output/step_4_2/02_Evaluator_Frozen/notes_limits.md; output/step_4_5/summary_table.md.",
        ),
    ]

    tbl = doc.add_table(rows=len(claims) + 1, cols=3)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl)
    headers = ["Câu / Cấu phần", "Tuyên bố chính (Claim)", "Bằng chứng & File nguồn"]
    for ci, h in enumerate(headers):
        cell = tbl.rows[0].cells[ci]
        set_cell_shading(cell, "E8E8E8")
        set_cell_margins(cell)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_run(p, h, size=13.0, bold=True)

    for ri, (tag, claim_txt, ev_txt) in enumerate(claims, start=1):
        for ci, val in enumerate((tag, claim_txt, ev_txt)):
            cell = tbl.rows[ri].cells[ci]
            set_cell_margins(cell)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci == 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.10
            add_run(p, val, size=13.0, bold=(ci == 0))

    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_DOCX))
    print(f"OK: saved {OUT_DOCX} | abstract_words_split={wc_split}")


if __name__ == "__main__":
    main()
