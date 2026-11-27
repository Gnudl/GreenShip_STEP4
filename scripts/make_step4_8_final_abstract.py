"""Sinh sản phẩm cuối STEP 4.8: output/step_4_8/07_Abstract_Final.docx.

Đúng 1 trang A4 thuần tiếng Anh, sạch sẽ, sẵn sàng nộp iCDID 2027:
  - Phông chữ: Times New Roman 13pt (Tiêu đề chính & heading Abstract 14pt đậm), màu đen thuần #000000.
  - Đã áp dụng đủ 3 chỉnh sửa ngôn ngữ Vòng 2 (greenhouse gas emissions; Search variables; Preliminary results under informed initialization).
  - Đủ 5/5 keywords A–Z xuất hiện nguyên văn trong Abstract và đủ 4/4 thuật ngữ chuẩn STEP 4.8 (P118).
  - Mọi số liệu đọc trực tiếp từ CSV/JSON gốc (không gõ tay).
"""

import csv
import json
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
OUT_FINAL = ROOT / "output" / "step_4_8" / "07_Abstract_Final.docx"
BLACK = RGBColor(0x00, 0x00, 0x00)


def add_run(p, text, size=13.0, bold=False, italic=False, superscript=False):
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.font.color.rgb = BLACK
    r.bold = bold
    r.italic = italic
    if superscript:
        r.font.superscript = True
    return r


def load_numbers():
    stats = {
        (r["init_mode"], r["algorithm"]): r
        for r in csv.DictReader((ROOT / "output" / "step_4_5" / "summary_stats.csv").open(encoding="utf-8"))
    }
    r01 = json.loads((ROOT / "work" / "step_4_3" / "logs" / "r01_eval.json").read_text(encoding="utf-8"))
    if "fuel_t" not in r01 and "routes" in r01:
        r01 = r01["routes"][0]
    return (
        f"{float(stats[('informed', 'Hybrid_COA_RIME')]['best_fuel_t_mean']):.2f}",
        f"{float(stats[('informed', 'COA')]['best_fuel_t_mean']):.2f}",
        f"{float(stats[('informed', 'RIME')]['best_fuel_t_mean']):.2f}",
        f"{float(r01['fuel_t']):.2f}",
    )


def main():
    hyb_mean, coa_mean, rime_mean, r01_fuel = load_numbers()

    abstract_text = " ".join([
        "Reducing fuel consumption and greenhouse gas emissions is a central priority in green ship routing, "
        "yet the shortest geographic path rarely minimizes energy use when ocean currents and sea states "
        "vary along a voyage.",
        "Although metaheuristic optimization supports weather-aware routing, the Crayfish Optimization "
        "Algorithm (COA) and RIME remain lightly examined on real marine datasets under reproducible constraints.",
        "This paper investigates whether a hybrid COA–RIME optimizer can generate lower-fuel coastal routes "
        "than standalone baselines.",
        "Using a Hai Phong–Cai Mep case study, we integrate Natural Earth coastlines, Copernicus ocean currents, "
        "and ERA5 wave data into a waypoint-based evaluator with hard land-avoidance and soft wave-risk "
        "constraints under a simplified constant-power ship model.",
        "Search variables are normalized symmetrically to reduce boundary clipping, and COA, RIME, and hybrid "
        "COA–RIME are benchmarked across five informed and two random seeds under equal evaluation budgets.",
        f"Preliminary results under informed initialization show that all three methods locate feasible "
        f"routes in all five seeds, with hybrid COA–RIME reaching the lowest mean estimated fuel consumption at {hyb_mean} t versus "
        f"{coa_mean} t for COA, {rime_mean} t for RIME, and {r01_fuel} t for the reference route by exploiting "
        f"favorable currents.",
        "However, random initialization rarely finds feasible paths, and mild waves prevent testing "
        "severe-weather avoidance.",
        "Therefore, these exploratory findings indicate useful corridor refinement, though conclusions remain "
        "bounded by small sample size, seeded initialization, single-departure historical data, and a simplified "
        "vessel model unsuitable for operational navigation.",
    ])

    low = abstract_text.lower()
    for kw in (
        "crayfish optimization algorithm",
        "green ship routing",
        "metaheuristic optimization",
        "rime",
        "weather-aware routing",
        "weather-aware",
        "estimated fuel consumption",
        "feasible route",
        "hybrid coa–rime",
    ):
        assert kw in low, f"Missing mandatory phrase: {kw}"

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

    p_title = doc.add_paragraph()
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

    p_auth = doc.add_paragraph()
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

    p_aff = doc.add_paragraph()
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

    p_corr = doc.add_paragraph()
    p_corr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_corr.paragraph_format.space_before = Pt(0)
    p_corr.paragraph_format.space_after = Pt(14)
    p_corr.paragraph_format.line_spacing = 1.15
    add_run(
        p_corr,
        "*Corresponding author: Email and phone to be entered at portal submission",
        size=13.0,
        italic=True,
    )

    p_h_abs = doc.add_paragraph()
    p_h_abs.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_h_abs.paragraph_format.space_before = Pt(0)
    p_h_abs.paragraph_format.space_after = Pt(6)
    add_run(p_h_abs, "Abstract", size=14.0, bold=True)

    p_abs = doc.add_paragraph()
    p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_abs.paragraph_format.space_before = Pt(0)
    p_abs.paragraph_format.space_after = Pt(10)
    p_abs.paragraph_format.line_spacing = 1.15
    add_run(p_abs, abstract_text, size=13.0)

    p_kw = doc.add_paragraph()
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

    OUT_FINAL.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_FINAL))
    print(f"OK: saved {OUT_FINAL} | abstract_words_split={len(abstract_text.split())}")


if __name__ == "__main__":
    main()
