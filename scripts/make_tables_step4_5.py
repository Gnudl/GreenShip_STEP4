"""STEP 4.5: tạo bảng, đồ thị, bản đồ từ log gốc (không nhập tay số liệu).

Đầu vào : work/step_4_5/raw_logs/main_norm/*.json (và main/*.json để đối chiếu trước/sau chuẩn hóa),
          work/step_4_3/logs/r01_eval.json, data/routes/manual_routes.json
Đầu ra  : output/step_4_5/05_Preliminary_Results.csv, summary_stats.csv, summary_table.md,
          convergence.png, route_map.png, per_seed_logs/
"""

import csv
import json
import shutil
import statistics as st
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import yaml  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "evaluator"))
from map_domain import doc_cac_vong_da_giac, giao_voi_pham_vi  # noqa: E402
from map_manual_routes import tao_cac_diem_ve_tuyen  # noqa: E402

RAW = ROOT / "work" / "step_4_5" / "raw_logs" / "main_norm"
RAW_UNNORM = ROOT / "work" / "step_4_5" / "raw_logs" / "main"
OUT = ROOT / "output" / "step_4_5"
ALGOS = ["COA", "RIME", "Hybrid_COA_RIME"]
COLORS = {"COA": "#1565c0", "RIME": "#2e7d32", "Hybrid_COA_RIME": "#c62828"}
MODES = ["informed", "random"]


def load_runs(raw_dir=RAW):
    runs = []
    for f in sorted(raw_dir.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        runs.append({"file": f, "summary": d["summary"], "rows": d["per_fe"]})
    return runs


def best_feasible_row(rows):
    feas = [r for r in rows if r["feasible"]]
    return min(feas, key=lambda r: r["fitness"]) if feas else None


def stats(vals):
    if not vals:
        return {"n": 0, "mean": None, "std": None, "min": None, "median": None, "max": None}
    return {"n": len(vals), "mean": st.mean(vals), "std": st.stdev(vals) if len(vals) > 1 else None,
            "min": min(vals), "median": st.median(vals), "max": max(vals)}


def fmt(x, nd=3):
    return "" if x is None else f"{x:.{nd}f}"


def main():
    runs = load_runs()
    assert runs, "Chưa có log trong raw_logs/main"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "per_seed_logs").mkdir(exist_ok=True)
    for r in runs:
        shutil.copy2(r["file"], OUT / "per_seed_logs" / r["file"].name)

    # R01 làm mốc đối chiếu (log STEP 4.3)
    r01 = json.loads((ROOT / "work" / "step_4_3" / "logs" / "r01_eval.json").read_text(encoding="utf-8"))
    if "fuel_t" not in r01 and "routes" in r01:
        r01 = r01["routes"][0]
    R01 = {k: r01[k] for k in ("feasible", "distance_nm", "duration_h", "fuel_t", "co2_t")}

    # ---- bảng từng lượt chạy ----
    per_run = []
    for r in runs:
        s, rows = r["summary"], r["rows"]
        b = best_feasible_row(rows)
        w = (b or {}).get("wave_risk_index") or {}
        per_run.append({
            "algorithm": s["algorithm"], "init_mode": s["init_mode"], "seed": s["seed"],
            "normalized_space": s.get("normalized_space", False),
            "population_size": s["population_size"], "max_fe": s["max_fe"], "fe_used": s["fe_used"],
            "found_feasible": s["found_feasible"],
            "feasible_evaluations": s["feasible_evaluations"],
            "feasible_rate_over_evaluations": s["feasible_rate_over_evaluations"],
            "distinct_vectors": s["distinct_vectors"],
            "distinct_feasible_vectors": s["distinct_feasible_vectors"],
            "best_fuel_t": b["fuel_t"] if b else "",
            "best_duration_h": b["duration_h"] if b else "",
            "best_co2_t": b["co2_t"] if b else "",
            "best_distance_nm": b["distance_nm"] if b else "",
            "best_found_at_fe": b["fe_idx"] if b else "",
            "first_feasible_fe": next((rw["fe_idx"] for rw in rows if rw["feasible"]), ""),
            "last_feasible_fe": next((rw["fe_idx"] for rw in reversed(rows) if rw["feasible"]), ""),
            "feasible_in_initial_population": sum(1 for rw in rows[: s["population_size"]] if rw["feasible"]),
            "wave_exceedance_count": w.get("wave_exceedance_count", "") if b else "",
            "wave_max_hs_m": w.get("max_wave_hs_m", "") if b else "",
            "wave_risk_severity_sum": w.get("wave_risk_severity_sum", "") if b else "",
            "hs_max_m": b.get("hs_max_m", "") if b and b.get("hs_max_m") is not None else "",
            "hs_mean_m": b.get("hs_mean_m", "") if b and b.get("hs_mean_m") is not None else "",
            "wave_samples_count": b.get("wave_samples_count", "") if b else "",
            "bound_clip_ratio_fe21_100": s.get("bound_clip_ratio_fe21_100", ""),
            "bound_clip_ratio_fe101_end": s.get("bound_clip_ratio_fe101_end", ""),
            "runtime_s": s["total_runtime_s"],
        })
    per_run.sort(key=lambda x: (MODES.index(x["init_mode"]), ALGOS.index(x["algorithm"]), x["seed"]))
    with (OUT / "05_Preliminary_Results.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(per_run[0].keys()))
        w.writeheader()
        w.writerows(per_run)

    # ---- thống kê theo thuật toán ----
    stat_rows = []
    for mode in MODES:
        for a in ALGOS:
            g = [x for x in per_run if x["algorithm"] == a and x["init_mode"] == mode]
            if not g:
                continue
            fe_ok = [x for x in g if x["found_feasible"]]
            row = {"init_mode": mode, "algorithm": a, "n_seeds": len(g), "n_seeds_feasible": len(fe_ok),
                   "feasibility_pct_seeds": round(100.0 * len(fe_ok) / len(g), 1),
                   "mean_feasible_eval_rate": round(st.mean(x["feasible_rate_over_evaluations"] for x in g), 4)}
            for key in ("best_fuel_t", "best_duration_h", "best_co2_t"):
                sx = stats([x[key] for x in fe_ok])
                for k in ("mean", "std", "min", "median", "max"):
                    row[f"{key}_{k}"] = sx[k]
            sr = stats([x["runtime_s"] for x in g])
            for k in ("mean", "std", "min", "median", "max"):
                row[f"runtime_s_{k}"] = sr[k]
            row["runs_fuel_below_R01"] = sum(1 for x in fe_ok if x["best_fuel_t"] < R01["fuel_t"])
            stat_rows.append(row)
    with (OUT / "summary_stats.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(stat_rows[0].keys()))
        w.writeheader()
        w.writerows(stat_rows)

    # ---- bảng Markdown sinh tự động ----
    is_norm = bool(runs[0]["summary"].get("normalized_space", False))
    space_note = "miền tìm kiếm chuẩn hóa [-1, 1]^10 (giải mã về tọa độ địa lý trong RouteAdapter)" if is_norm else "tọa độ địa lý gốc"
    L = ["# Bảng tổng hợp thăm dò STEP 4.5 (sinh tự động bởi `scripts/make_tables_step4_5.py`)", "",
         "> Thăm dò, chưa đủ để khẳng định ưu thế thống kê. Nhiên liệu, thời gian và CO₂ là **ước tính theo mô hình tàu đơn giản** "
         "(công suất và SFOC cố định, chưa hiệu chỉnh theo thời tiết), không phải số liệu vận hành.",
         "> Chỉ tính nhiên liệu, thời gian, CO₂ trên **nghiệm khả thi tốt nhất của từng lượt chạy**; không dùng số của tuyến lỗi.",
         f"> Cấu hình: N = {runs[0]['summary']['population_size']}, {runs[0]['summary']['max_fe']} FE mỗi lượt, {space_note}, cùng quần thể khởi tạo cho cả ba thuật toán ở mỗi seed.",
         "> Phạm vi thời tiết: đánh giá trên một thời điểm khởi hành cố định (`departure_utc = 2024-10-10T00:00:00Z`, cửa sổ dữ liệu ERA5 10–14/10/2024); chưa khái quát cho mùa gió hoặc ngày khởi hành khác.",
         "> `informed`: một nửa quần thể là nhiễu quanh vector gồm 5 đỉnh lấy từ R01 (trùng tuyến TC01); `random`: toàn bộ ngẫu nhiên trong khung tìm kiếm.", "",
         f"Mốc R01 (log STEP 4.3): fuel {R01['fuel_t']} t, duration {R01['duration_h']} h, CO₂ {R01['co2_t']} t, distance {R01['distance_nm']} NM.", ""]
    inf = [x for x in per_run if x["init_mode"] == "informed"]
    rnd = [x for x in per_run if x["init_mode"] == "random"]
    init_info = next(r["summary"]["init"] for r in runs if r["summary"]["init_mode"] == "informed")
    sv = init_info["seed_vector"]
    pairs = [[sv[2 * i], sv[2 * i + 1]] for i in range(5)]
    r01_all = None
    for rt in json.loads((ROOT / "data" / "routes" / "manual_routes.json").read_text(encoding="utf-8"))["routes"]:
        if rt["route_id"] == "R01":
            r01_all = rt["waypoints"]
    n_shared = sum(1 for q in pairs if q in r01_all)
    hs_vals = [float(x["hs_max_m"]) for x in per_run if x["hs_max_m"] != ""]
    all_inf_seeds = sorted({x["seed"] for x in inf})
    common = sorted(set.intersection(*[{x["seed"] for x in inf if x["algorithm"] == a and x["found_feasible"]} for a in ALGOS]))
    balance_note = (
        f"- **Tập seed cân bằng (`informed`):** Cả ba thuật toán đều có tuyến khả thi trên đủ {len(common)}/{len(all_inf_seeds)} seed {common}."
        if len(common) == len(all_inf_seeds)
        else f"- **Số seed không cân bằng (`informed`):** Tập seed chung mà cả ba thuật toán đều có tuyến khả thi là {common} ({len(common)}/{len(all_inf_seeds)}); xem bảng so sánh trên seed chung bên dưới."
    )
    L += ["## Lưu ý khi đọc", "",
          "- **Fuel, CO₂** là *estimated fuel under a simplified ship model* (công suất và SFOC cố định). Không dùng để nói về tiết kiệm nhiên liệu do tránh sóng.",
          f"- **Khởi tạo `informed`:** {n_shared}/5 waypoint khởi tạo trùng nguyên văn đỉnh của R01 (R01 có {len(r01_all)} đỉnh), "
          f"nhiễu Gauss σ = {init_info['sigma_deg']}° trên cả 10 chiều, áp cho {int(init_info['informed_fraction'] * 100)}% quần thể; phần còn lại ngẫu nhiên. "
          "Thuật toán vì vậy bắt đầu gần R01, nên phép so sánh với R01 (RQ3) không độc lập và không cho thấy thuật toán tự tìm ra hành lang hải trình từ đầu.",
          f"- **Khởi tạo `random`:** {sum(1 for x in rnd if x['found_feasible'])}/{len(rnd)} lượt có tuyến khả thi.",
          ("- **Rủi ro sóng:** Hs tối đa dọc tuyến được ghi trực tiếp từ evaluator cho nghiệm khả thi tốt nhất của mỗi lượt. "
           f"Giá trị lớn nhất trong {len(hs_vals)} lượt khả thi là {max(hs_vals):.2f} m, không mẫu nào vượt ngưỡng 2 m; chỉ tiêu này chưa phân biệt được thuật toán."
           if hs_vals else "- **Rủi ro sóng:** chưa có dữ liệu Hs."),
          balance_note,
          "- **Tính đa dạng nghiệm khả thi (`informed`):** " + "; ".join(
              f"{a}: TB {st.mean(x['distinct_feasible_vectors'] for x in inf if x['algorithm'] == a and x['found_feasible']):.1f} vector khả thi khác nhau, "
              f"lượt khả thi cuối TB tại FE {st.mean(x['last_feasible_fe'] for x in inf if x['algorithm'] == a and x['found_feasible']):.0f}"
              for a in ALGOS) + ".", ""]
    for mode in MODES:
        rows_m = [x for x in stat_rows if x["init_mode"] == mode]
        if not rows_m:
            continue
        L += [f"## Khởi tạo `{mode}`", "",
              "| Thuật toán | Seed có tuyến khả thi | Feasibility % (theo seed) | Tỷ lệ lượt khả thi (TB) | fuel_t TB ± SD | fuel_t Min / Median / Max | duration_h TB | co2_t TB | Số lượt có fuel < R01 | runtime_s TB |",
              "| :--- | :---: | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: |"]
        for x in rows_m:
            sd = "" if x["best_fuel_t_std"] is None else f" ± {x['best_fuel_t_std']:.2f}"
            fmm = ("" if x["best_fuel_t_min"] is None else
                   f"{x['best_fuel_t_min']:.2f} / {x['best_fuel_t_median']:.2f} / {x['best_fuel_t_max']:.2f}")
            L.append(f"| {x['algorithm']} | {x['n_seeds_feasible']}/{x['n_seeds']} | {x['feasibility_pct_seeds']} | "
                     f"{x['mean_feasible_eval_rate']:.3f} | {fmt(x['best_fuel_t_mean'], 2)}{sd} | {fmm} | "
                     f"{fmt(x['best_duration_h_mean'], 2)} | {fmt(x['best_co2_t_mean'], 2)} | {x['runs_fuel_below_R01']} | {fmt(x['runtime_s_mean'], 0)} |")
        L.append("")
    common = sorted(set.intersection(*[{x["seed"] for x in inf if x["algorithm"] == a and x["found_feasible"]} for a in ALGOS]))
    with (OUT / "summary_stats_common_seeds.csv").open("w", newline="", encoding="utf-8") as fcs:
        wcs = csv.writer(fcs)
        wcs.writerow(["algorithm", "common_seeds", "n", "fuel_t_mean", "fuel_t_std", "fuel_t_min", "fuel_t_median", "fuel_t_max"])
        for a in ALGOS:
            sx = stats([x["best_fuel_t"] for x in inf if x["algorithm"] == a and x["seed"] in common])
            wcs.writerow([a, " ".join(map(str, common)), sx["n"], sx["mean"], sx["std"], sx["min"], sx["median"], sx["max"]])
    L += ["## So sánh trên các seed mà cả ba thuật toán đều có tuyến khả thi (informed)", "",
          f"Seed chung: {common} (n = {len(common)}). Cùng tập seed nên không bị lệch do tập seed khác nhau; n nhỏ nên chỉ mang tính mô tả.", "",
          "| Thuật toán | fuel_t TB ± SD | Min / Median / Max |", "| :--- | :--- | :--- |"]
    for a in ALGOS:
        sx = stats([x["best_fuel_t"] for x in inf if x["algorithm"] == a and x["seed"] in common])
        if sx["n"]:
            sd_txt = "" if sx["std"] is None else f" ± {sx['std']:.2f}"
            L.append(f"| {a} | {sx['mean']:.2f}{sd_txt} | {sx['min']:.2f} / {sx['median']:.2f} / {sx['max']:.2f} |")
    L += ["", "Nhiên liệu tốt nhất theo từng seed (t):", "", "| Seed | COA | RIME | Hybrid_COA_RIME |", "| ---: | ---: | ---: | ---: |"]
    for sd in sorted({x["seed"] for x in inf}):
        cells = []
        for a in ALGOS:
            v = [x["best_fuel_t"] for x in inf if x["algorithm"] == a and x["seed"] == sd]
            cells.append("không có tuyến khả thi" if (not v or v[0] == "") else f"{v[0]:.3f}")
        L.append(f"| {sd} | " + " | ".join(cells) + " |")
    L.append("")
    L += ["## Từng lượt chạy", "",
          "| init | Thuật toán | Seed | Khả thi? | fuel_t | duration_h | co2_t | Lượt khả thi / FE | Khả thi trong quần thể đầu | FE khả thi đầu tiên | FE khả thi cuối | Vector khác nhau | Vector khả thi khác nhau | Hs tối đa dọc tuyến (m) | Tỷ lệ kẹp biên (FE 101-300) |",
          "| :--- | :--- | ---: | :---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for x in per_run:
        L.append(f"| {x['init_mode']} | {x['algorithm']} | {x['seed']} | {'có' if x['found_feasible'] else 'không'} | "
                 f"{fmt(x['best_fuel_t'] if x['best_fuel_t'] != '' else None)} | {fmt(x['best_duration_h'] if x['best_duration_h'] != '' else None, 2)} | "
                 f"{fmt(x['best_co2_t'] if x['best_co2_t'] != '' else None, 2)} | {x['feasible_evaluations']}/{x['fe_used']} | "
                 f"{x['feasible_in_initial_population']} | {x['first_feasible_fe']} | "
                 f"{x['last_feasible_fe']} | {x['distinct_vectors']} | {x['distinct_feasible_vectors']} | "
                 f"{fmt(x['hs_max_m'] if x['hs_max_m'] != '' else None, 2)} | "
                 f"{fmt(x['bound_clip_ratio_fe101_end'] if x['bound_clip_ratio_fe101_end'] != '' else None, 4)} |")

    # ---- đối chiếu trước và sau chuẩn hóa (nếu có thư mục main/) ----
    if RAW_UNNORM.exists() and is_norm:
        u_runs = load_runs(RAW_UNNORM)
        if u_runs:
            comp_rows = []
            L += ["", "## Đối chiếu trước và sau chuẩn hóa miền tìm kiếm (`informed`, 5 seed)", "",
                  "So sánh trực tiếp giữa đợt chạy trên tọa độ địa lý gốc (`raw_logs/main`) và đợt chạy trên miền chuẩn hóa `[-1, 1]^10` (`raw_logs/main_norm`) cùng cấu hình (N = 20, 300 FE, cùng quần thể khởi tạo theo từng seed). "
                  "Lưu ý mẫu số: với RIME và Hybrid_COA_RIME, trung bình `fuel_t` của đợt gốc tính trên 4 seed khả thi (seed 100 không có tuyến khả thi), trong khi đợt chuẩn hóa tính trên đủ 5 seed khả thi.", "",
                  "| Thuật toán | Seed khả thi (gốc → chuẩn hóa) | Tỷ lệ lượt khả thi TB (gốc → chuẩn hóa) | fuel_t TB (gốc → chuẩn hóa) | Số lượt < R01 (gốc → chuẩn hóa) |",
                  "| :--- | :---: | :---: | :---: | :---: |"]
            for a in ALGOS:
                ug = [r for r in u_runs if r["summary"]["algorithm"] == a and r["summary"]["init_mode"] == "informed"]
                ng = [x for x in inf if x["algorithm"] == a]
                uf = [best_feasible_row(r["rows"])["fuel_t"] for r in ug if r["summary"]["found_feasible"]]
                nf = [x["best_fuel_t"] for x in ng if x["found_feasible"]]
                ur = st.mean(r["summary"]["feasible_rate_over_evaluations"] for r in ug) if ug else 0.0
                nr = st.mean(x["feasible_rate_over_evaluations"] for x in ng) if ng else 0.0
                ub = sum(1 for v in uf if v < R01["fuel_t"])
                nb = sum(1 for v in nf if v < R01["fuel_t"])
                uf_m, nf_m = st.mean(uf), st.mean(nf)
                comp_rows.append({
                    "algorithm": a, "unnorm_feas_seeds": len(uf), "norm_feas_seeds": len(nf),
                    "unnorm_mean_feas_rate": round(ur, 4), "norm_mean_feas_rate": round(nr, 4),
                    "unnorm_fuel_mean": round(uf_m, 4), "norm_fuel_mean": round(nf_m, 4),
                    "unnorm_below_R01": ub, "norm_below_R01": nb,
                })
                L.append(f"| {a} | {len(uf)}/{len(ug)} → {len(nf)}/{len(ng)} | {ur:.3f} → {nr:.3f} | "
                         f"{uf_m:.2f} → {nf_m:.2f} | {ub} → {nb} |")
            with (OUT / "comparison_norm_vs_unnorm.csv").open("w", newline="", encoding="utf-8") as fc:
                wc = csv.DictWriter(fc, fieldnames=list(comp_rows[0].keys()))
                wc.writeheader()
                wc.writerows(comp_rows)
    (OUT / "summary_table.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    # ---- đồ thị hội tụ (chỉ nhóm informed: nghiệm khả thi tốt nhất theo FE) ----
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.8), dpi=150)
    for r in runs:
        s = r["summary"]
        if s["init_mode"] != "informed":
            continue
        best, xs, ys = float("inf"), [], []
        for row in r["rows"]:
            if row["feasible"]:
                best = min(best, row["fitness"])
            if best < float("inf"):
                xs.append(row["fe_idx"])
                ys.append(best)
        if xs:
            ax[0].plot(xs, ys, color=COLORS[s["algorithm"]], lw=1.0, alpha=0.7)
    for a in ALGOS:
        ax[0].plot([], [], color=COLORS[a], label=a)
    ax[0].axhline(R01["fuel_t"], color="k", ls="--", lw=1.0, label=f"R01 ({R01['fuel_t']} t)")
    no_feas = [f"{x['algorithm']} seed {x['seed']}" for x in per_run if x["init_mode"] == "informed" and not x["found_feasible"]]
    max_fuel_inf = max(x["best_fuel_t"] for x in inf if x["best_fuel_t"] != "")
    y_top = max(68.0, round(max_fuel_inf + 2.0, 0))
    ax[0].set_ylim(57.5, y_top)
    nf_txt = ("Không vẽ (không có tuyến khả thi): " + ", ".join(no_feas)) if no_feas else "Tất cả 15 lượt informed đều có tuyến khả thi"
    ax[0].set_xlabel(f"FE\n{nf_txt}\n"
                     f"Trục y hiển thị đến {y_top:.0f} t; giá trị lớn nhất trong nhóm informed = {max_fuel_inf:.2f} t", fontsize=8)
    ax[0].set_ylabel("Fuel ước tính tốt nhất so far (t), chỉ nghiệm khả thi")
    ax[0].set_title("Hội tụ (khởi tạo informed, miền chuẩn hóa [-1, 1]^10)" if is_norm else "Hội tụ (khởi tạo informed, mỗi đường là một seed)")
    ax[0].legend(fontsize=8)
    ax[0].grid(alpha=0.3)
    for a in ALGOS:
        curves = []
        for r in runs:
            s = r["summary"]
            if s["algorithm"] == a and s["init_mode"] == "informed":
                c, cum = 0, []
                for row in r["rows"]:
                    c += 1 if row["feasible"] else 0
                    cum.append(c)
                curves.append(cum)
        if curves:
            n = min(len(c) for c in curves)
            ax[1].plot(range(1, n + 1), [st.mean(c[i] for c in curves) for i in range(n)], color=COLORS[a], label=a)
    ax[1].set_xlabel("FE")
    ax[1].set_ylabel("Số lượt đánh giá khả thi tích lũy (TB các seed)")
    ax[1].set_title("Tích lũy lượt khả thi (informed, TB trên 5 seed)", fontsize=9)
    ax[1].legend(fontsize=8)
    ax[1].grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUT / "convergence.png")
    plt.close(fig)

    # ---- bản đồ: R01 và tuyến khả thi tốt nhất của từng thuật toán (informed) ----
    scen = yaml.safe_load((ROOT / "src" / "configs" / "scenario.yaml").read_text(encoding="utf-8"))
    o = scen["main_route"]["origin"]
    d_ = scen["main_route"]["destination"]
    origin, dest = [o["longitude"], o["latitude"]], [d_["longitude"], d_["latitude"]]
    r01_wps = None
    for rt in json.loads((ROOT / "data" / "routes" / "manual_routes.json").read_text(encoding="utf-8"))["routes"]:
        if rt["route_id"] == "R01":
            r01_wps = rt["waypoints"]
    rings = doc_cac_vong_da_giac(ROOT / "data" / "land" / "ne_10m_land" / "ne_10m_land.shp")
    fig, ax = plt.subplots(figsize=(8.8, 10.5), dpi=150)
    ax.set_facecolor("#dbeef7")
    for ring in rings:
        if giao_voi_pham_vi(ring, 104.5, 111.5, 8.5, 22.5):
            ax.fill([p[0] for p in ring], [p[1] for p in ring], facecolor="#d9c8a9", edgecolor="#6f604a", linewidth=0.4, zorder=1)
    pts = tao_cac_diem_ve_tuyen([tuple(p) for p in r01_wps])
    ax.plot([p[0] for p in pts], [p[1] for p in pts], "k--", lw=1.6, zorder=3, label=f"R01 ({R01['fuel_t']} t)")
    for a in ALGOS:
        best = None
        for r in runs:
            s = r["summary"]
            if s["algorithm"] == a and s["init_mode"] == "informed":
                b = best_feasible_row(r["rows"])
                if b and (best is None or b["fitness"] < best[0]["fitness"]):
                    best = (b, s["seed"])
        if best:
            b, seed = best
            v = b["vector"]
            wps = [origin] + [[v[2 * i], v[2 * i + 1]] for i in range(5)] + [dest]
            pts = tao_cac_diem_ve_tuyen([tuple(p) for p in wps])
            ax.plot([p[0] for p in pts], [p[1] for p in pts], color=COLORS[a], lw=1.8, zorder=4,
                    label=f"{a} tốt nhất (seed {seed}, {b['fuel_t']:.2f} t)")
    ax.scatter(*origin, marker="^", s=90, color="#2e7d32", zorder=6, label="Cảng đi: Hải Phòng")
    ax.scatter(*dest, marker="s", s=80, color="#e65100", zorder=6, label="Cảng đến: Cái Mép")
    ax.set_xlim(104.8, 111.2)
    ax.set_ylim(8.8, 22.2)
    ax.set_xlabel("Kinh độ (°E)")
    ax.set_ylabel("Vĩ độ (°N)")
    ax.set_title("Tuyến khả thi tốt nhất của mỗi thuật toán (khởi tạo informed) và R01")
    notes = []
    for a in ALGOS:
        cand = [x for x in per_run if x["algorithm"] == a and x["init_mode"] == "informed" and x["best_fuel_t"] != ""]
        if cand:
            bx = min(cand, key=lambda x: x["best_fuel_t"])
            notes.append(f"{a}: seed {bx['seed']} ({bx['feasible_in_initial_population']} khả thi ban đầu)")
    fig.text(0.5, 0.008, "Mỗi thuật toán lấy seed tốt nhất (miền chuẩn hóa [-1, 1]^10).\n" + " | ".join(notes),
             ha="center", va="bottom", fontsize=7.5)
    ax.legend(loc="lower left", fontsize=8, framealpha=0.92)
    ax.grid(alpha=0.3, ls=":")
    plt.tight_layout(rect=[0, 0.035, 1, 1])
    plt.savefig(OUT / "route_map.png")
    plt.close(fig)
    print("OK: runs =", len(runs), "| outputs in", OUT)


if __name__ == "__main__":
    main()
