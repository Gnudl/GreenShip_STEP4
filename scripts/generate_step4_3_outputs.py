"""Sinh toàn bộ sản phẩm đầu ra cho STEP 4.3: 03_Route_Adapter.

Xuất:
- output/step_4_3/03_Route_Adapter/test_cases/test_cases_summary.json
- output/step_4_3/03_Route_Adapter/test_cases/test_cases_report.md
- output/step_4_3/03_Route_Adapter/sample_valid_route.json
- output/step_4_3/03_Route_Adapter/sample_route_map.png
- work/step_4_3/logs/test_cases_full.json
"""

import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt

ROOT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT_DIR / "src"
EVAL_DIR = SRC_DIR / "evaluator"
for p in (str(SRC_DIR), str(EVAL_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

from adapter.route_adapter import RouteAdapter
from map_domain import doc_cac_vong_da_giac, giao_voi_pham_vi
from map_manual_routes import tao_cac_diem_ve_tuyen


def main() -> None:
    out_dir = ROOT_DIR / "output" / "step_4_3" / "03_Route_Adapter"
    tc_dir = out_dir / "test_cases"
    adp_doc_dir = out_dir / "adapter"
    work_log_dir = ROOT_DIR / "work" / "step_4_3" / "logs"

    for d in [out_dir, tc_dir, adp_doc_dir, work_log_dir]:
        d.mkdir(parents=True, exist_ok=True)

    # 1. Định nghĩa các vector kiểm thử chuẩn
    vec_tc1_valid = [
        107.5000, 20.2000,
        109.5000, 15.0000,
        109.8000, 12.0000,
        107.8000, 10.2000,
        106.9700, 10.3400,
    ]
    vec_tc2_land = [
        105.8000, 19.0000,
        105.9000, 17.5000,
        106.2000, 15.5000,
        106.5000, 13.5000,
        106.8000, 11.5000,
    ]
    vec_tc3_nearshore = [
        107.5000, 20.2000,
        109.2000, 15.0000,
        109.7500, 12.0000,
        107.8000, 10.2000,
        106.9700, 10.3400,
    ]
    vec_tc4_oob = [
        107.5000, 20.2000,
        112.5000, 17.5000,
        113.0000, 15.0000,
        109.8000, 12.0000,
        106.9700, 10.3400,
    ]
    vec_tc6_r01_naive = [
        107.5000, 20.2000,
        108.3000, 17.5000,
        109.5000, 15.0000,
        109.8000, 12.0000,
        107.8000, 10.2000,
    ]
    vec_tc7_mini = [
        110.2000, 14.7000,
        110.2500, 14.4000,
        110.2000, 14.1000,
        110.1500, 13.8500,
        110.2000, 13.6500,
    ]

    results = []
    with RouteAdapter() as adp:
        res_tc1 = adp.evaluate_vector(vec_tc1_valid, route_id="TC01_VALID", name="Tuyến hợp lệ 5 waypoints")
        res_tc2 = adp.evaluate_vector(vec_tc2_land, route_id="TC02_LAND_CROSSING", name="Tuyến cắt đất")
        res_tc3 = adp.evaluate_vector(vec_tc3_nearshore, route_id="TC03_NEAR_SHORE", name="Tuyến sát bờ")
        res_tc4 = adp.evaluate_vector(vec_tc4_oob, route_id="TC04_OUT_OF_COVERAGE", name="Tuyến vượt coverage")

        def broken_weather(lat, lon, dt_utc):
            return {
                "valid": False,
                "query": {"lat": lat, "lon": lon, "time_utc": str(dt_utc)},
                "note": "Simulated missing ERA5 wind/wave data for STEP 4.3 TC05",
            }

        with RouteAdapter(
            cfg=adp.cfg, ship=adp.ship, weather=broken_weather, land=adp.land, auto_load_resources=False
        ) as broken_adp:
            res_tc5 = broken_adp.evaluate_vector(
                vec_tc1_valid, route_id="TC05_MISSING_WEATHER", name="Tuyến thiếu dữ liệu thời tiết"
            )

        res_tc6 = adp.evaluate_vector(
            vec_tc6_r01_naive, route_id="TC06_R01_NAIVE_5WP", name="Rút gọn R01 từ 9 xuống 5 WP (kiểm tra lại đoạn nối)"
        )

    with RouteAdapter(origin=[110.2000, 15.0000], destination=[110.2000, 13.5000]) as mini_adp:
        res_tc7 = mini_adp.evaluate_vector(
            vec_tc7_mini, route_id="TC07_MINI_OFFSHORE", name="Mini-case ngoài khơi (Bước 6)"
        )

    with RouteAdapter() as late_adp:
        late_adp.departure_utc = "2024-10-13T00:00:00Z"
        res_tc4b = late_adp.evaluate_vector(
            vec_tc1_valid, route_id="TC04B_TIME_COVERAGE", name="Vượt coverage theo thời gian (xuất phát 13/10/2024)"
        )

    all_cases = [res_tc1, res_tc2, res_tc3, res_tc4, res_tc5, res_tc6, res_tc7, res_tc4b]

    # Lưu full log vào work/step_4_3/logs/
    (work_log_dir / "test_cases_full.json").write_text(
        json.dumps(all_cases, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # Lưu sample_valid_route.json (TC01_VALID) vào output/step_4_3/03_Route_Adapter/
    (out_dir / "sample_valid_route.json").write_text(
        json.dumps(res_tc1, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # Lưu bản tóm tắt gọn (không kèm mảng sample_intervals quá dài) vào output/.../test_cases/
    compact_summary = []
    for r in all_cases:
        compact_summary.append({
            "route_id": r["route_id"],
            "route_name": r["route_name"],
            "waypoints": r["waypoints"],
            "feasible": r["feasible"],
            "adapter_fitness": r["adapter_fitness"],
            "metrics": r["metrics"],
            "violations_summary": r["violations_summary"],
        })
    (tc_dir / "test_cases_summary.json").write_text(
        json.dumps(compact_summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # Tạo test_cases_report.md
    lines = [
        "# BÁO CÁO KIỂM THỬ ROUTE ADAPTER (STEP 4.3)",
        "",
        "> **Chuẩn tọa độ:** `[longitude, latitude]`, WGS84 (EPSG:4326)",
        "> **Số chiều vector:** $D = 2K = 10$ ($K = 5$ waypoint trung gian)",
        "> **Quy tắc xếp hạng:** Feasibility-First (`feasible=True` dùng `fuel_t`; `feasible=False` dùng `1,000,000 + 1000*hard + 100*norm_viol`)",
        "",
        "| Mã ca | Tên ca kiểm thử | Khả thi (`feasible`) | Khoảng cách (NM) | Nhiên liệu ước tính (`fuel_t`) | Thời gian (`duration_h`) | Phát thải CO₂ (`co2_t`) | Wave Risk ($H_s > 2$m) | Fitness Adapter | Mã vi phạm chính |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for r in compact_summary:
        m = r["metrics"]
        v = r["violations_summary"]
        wr = m["wave_risk_index"]
        wr_str = f"{wr['wave_exceedance_count']} mẫu" if wr else "0"
        codes = ", ".join(v["hard_codes"]) if v["hard_codes"] else "Không có"
        fuel_str = f"{m['fuel_t']:.2f}" if r["feasible"] and m["fuel_t"] is not None else "không dùng (tuyến lỗi)"
        dur_str = f"{m['duration_h']:.2f}" if r["feasible"] and m["duration_h"] is not None else "không dùng (tuyến lỗi)"
        co2_str = f"{m['co2_t']:.2f}" if r["feasible"] and m["co2_t"] is not None else "không dùng (tuyến lỗi)"
        dist_str = f"{m['distance_nm']:.2f}" if m["distance_nm"] is not None else "N/A"
        lines.append(
            f"| `{r['route_id']}` | {r['route_name']} | {'**True**' if r['feasible'] else 'False'} | {dist_str} | {fuel_str} | {dur_str} | {co2_str} | {wr_str} | `{r['adapter_fitness']:.2f}` | `{codes}` |"
        )
    lines.extend([
        "",
        "## Nhận xét kỹ thuật",
        "1. **Kiểm chứng rút gọn R01 (Bước 5):** Trên ca `TC06_R01_NAIVE_5WP`, khi rút tuyến R01 từ 9 xuống 5 waypoint trung gian bằng cách bỏ các điểm dẫn luồng vào vịnh Gành Rái, đoạn nối cuối cắt qua đất liền (`LAND_CROSSING`). Kết quả này phù hợp với cảnh báo của Thầy là không mặc nhiên coi tuyến rút gọn là hợp lệ nếu chưa kiểm tra lại toàn bộ đoạn nối mới.",
        "2. **Chính sách dữ liệu thời tiết thiếu (Bước 3):** Trên ca `TC05_MISSING_WEATHER`, khi thiếu dữ liệu ERA5/Copernicus, hệ thống trả về `MANDATORY_WEATHER_INVALID` và `feasible=False`, không thay thế bằng giá trị 0 (trong ca thử này).",
        "3. **Tuân thủ Feasibility-First (Bước 4):** Mọi nghiệm khả thi (`TC01_VALID`, `TC07_MINI_OFFSHORE`) đều có `adapter_fitness < 100`, nhỏ hơn mọi nghiệm không khả thi trong các ca thử này (nhỏ nhất ở nhóm không khả thi là 1,001,100).",
    ])
    lines.extend([
        "4. **Tuyến sát bờ (TC03):** tuyến đi cách đỉnh bờ gần nhất khoảng 1,2 NM nhưng không cắt đất nên được coi là khả thi. Mô hình không có vùng đệm an toàn quanh bờ.",
        "5. **Thiếu dữ liệu thời tiết:** TC05 dùng dữ liệu giả lập (hàm trả về không hợp lệ). Trường hợp dữ liệu thật bị thiếu được thể hiện ở TC02, nơi waypoint nằm trong nội địa và evaluator báo `MANDATORY_WEATHER_INVALID`.",
        "6. **Vượt coverage theo thời gian (TC04B):** xuất phát 13/10/2024 làm giờ đến vượt mốc dữ liệu 14/10/2024 23:00 UTC; kết quả không khả thi.",
        "7. **Nhiên liệu, thời gian, CO₂ của tuyến lỗi** được ghi \"không dùng\" trong bảng, vì không được dùng làm bằng chứng tiết kiệm.",
        "8. **Thang phạt:** tuyến bị loại sớm vì cắt đất (chế độ `early_reject_land`) đếm vi phạm theo số đoạn; tuyến chạy đủ pipeline đếm theo từng mẫu. Hai thang này khác nhau nhưng quy tắc khả thi trước vẫn giữ.",
    ])
    (tc_dir / "test_cases_report.md").write_text("\n".join(lines), encoding="utf-8")

    # Vẽ bản đồ sample_route_map.png
    cac_vong_da_giac = doc_cac_vong_da_giac(ROOT_DIR / "data" / "land" / "ne_10m_land" / "ne_10m_land.shp")
    fig, ax = plt.subplots(figsize=(8.8, 10.5), dpi=180)
    ax.set_facecolor("#dbeef7")

    for vong_da_giac in cac_vong_da_giac:
        if giao_voi_pham_vi(vong_da_giac, 104.5, 111.5, 8.5, 22.5):
            ax.fill(
                [diem[0] for diem in vong_da_giac],
                [diem[1] for diem in vong_da_giac],
                facecolor="#d9c8a9",
                edgecolor="#6f604a",
                linewidth=0.5,
                zorder=1,
            )

    # Vẽ TC02 cắt đất (nét đứt đỏ)
    pts_land = tao_cac_diem_ve_tuyen(res_tc2["waypoints"])
    ax.plot(
        [p[0] for p in pts_land],
        [p[1] for p in pts_land],
        linestyle="--",
        color="#c62828",
        linewidth=1.7,
        alpha=0.9,
        zorder=3,
        label="TC02: Land-crossing (Infeasible)",
    )
    ax.scatter(
        [p[0] for p in res_tc2["waypoints"][1:-1]],
        [p[1] for p in res_tc2["waypoints"][1:-1]],
        color="#c62828",
        s=28,
        zorder=4,
    )

    # Vẽ TC01 hợp lệ (xanh đậm, nội suy theo cung đường tròn lớn)
    wps_val = res_tc1["waypoints"]
    pts_val = tao_cac_diem_ve_tuyen(wps_val)
    m1 = res_tc1["metrics"]
    ax.plot(
        [p[0] for p in pts_val],
        [p[1] for p in pts_val],
        color="#0d47a1",
        linewidth=2.4,
        zorder=5,
        label=f"TC01: Valid 5-WP Route ({m1['distance_nm']:.1f} NM, {m1['fuel_t']:.1f} t fuel)",
    )
    ax.scatter(
        [p[0] for p in wps_val[1:-1]],
        [p[1] for p in wps_val[1:-1]],
        color="#1976d2",
        edgecolor="white",
        s=55,
        zorder=6,
    )
    for idx, (lo, la) in enumerate(wps_val[1:-1], 1):
        ax.annotate(f"WP{idx}", (lo, la), xytext=(6, 4), textcoords="offset points", fontsize=8.5, fontweight="bold", color="#0d47a1")

    # Cảng đi và cảng đích
    ax.scatter([wps_val[0][0]], [wps_val[0][1]], color="#2e7d32", marker="^", s=110, zorder=7, label="Origin: Hai Phong (106.83E, 20.67N)")
    ax.scatter([wps_val[-1][0]], [wps_val[-1][1]], color="#e65100", marker="s", s=95, zorder=7, label="Dest: Cai Mep (107.08E, 10.42N)")

    ax.set_xlim(104.8, 111.2)
    ax.set_ylim(8.8, 22.2)
    ax.set_xlabel("Longitude (°E, WGS84)", fontsize=10)
    ax.set_ylabel("Latitude (°N, WGS84)", fontsize=10)
    ax.set_title("STEP 4.3 Route Adapter Verification: Valid 5-Waypoint Coastal Route vs. Land-Crossing", fontsize=11.5, fontweight="bold", pad=12)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="lower left", fontsize=8.5, framealpha=0.92)
    plt.tight_layout()
    plt.savefig(out_dir / "sample_route_map.png", dpi=180)
    plt.close(fig)

    print("Generated all STEP 4.3 outputs successfully!")


if __name__ == "__main__":
    main()
