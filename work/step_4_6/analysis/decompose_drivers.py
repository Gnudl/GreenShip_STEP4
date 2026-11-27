"""STEP 4.6 (P94): Bóc tách định lượng nguyên nhân chênh lệch nhiên liệu giữa các thuật toán và R01.

Cơ sở mô hình (src/configs/ship.json):
  - speed_through_water = 12.0 kn
  - service_power = 5000.0 kW, sfoc = 190.0 g/kWh => fuel_rate = 0.95 t/h (cố định)
  - fuel_t = 0.95 * duration_h
  - Tách chính xác tổng chênh lệch nhiên liệu so với R01:
      delta_fuel_vs_R01 = delta_fuel_distance + delta_fuel_current
    trong đó:
      still_fuel_t        = 0.95 * (distance_nm / 12.0)
      current_fuel_effect = fuel_t - still_fuel_t   (< 0: thuận dòng, > 0: ngược dòng)
      delta_fuel_distance = still_fuel_t - still_fuel_R01
      delta_fuel_current  = current_fuel_effect - current_fuel_effect_R01
"""

import csv
import json
import statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = ROOT / "work" / "step_4_6" / "analysis"
CSV_IN = ROOT / "output" / "step_4_5" / "05_Preliminary_Results.csv"
R01_IN = ROOT / "work" / "step_4_3" / "logs" / "r01_eval.json"
SHIP_IN = ROOT / "src" / "configs" / "ship.json"


def main():
    ship = json.loads(SHIP_IN.read_text(encoding="utf-8"))["parameters"]
    v_stw = float(ship["speed_through_water_kn"]["value"])
    fuel_rate = float(ship["service_power_kw"]["value"]) * float(ship["sfoc_g_per_kwh"]["value"]) / 1e6

    r01 = json.loads(R01_IN.read_text(encoding="utf-8"))
    if "fuel_t" not in r01 and "routes" in r01:
        r01 = r01["routes"][0]
    r01_dist = float(r01["distance_nm"])
    r01_dur = float(r01["duration_h"])
    r01_fuel = float(r01["fuel_t"])
    r01_sog = r01_dist / r01_dur
    r01_still_fuel = fuel_rate * (r01_dist / v_stw)
    r01_curr_eff = r01_fuel - r01_still_fuel

    rows = []
    rows.append({
        "init_mode": "baseline", "algorithm": "R01", "seed": "R01",
        "distance_nm": round(r01_dist, 4), "duration_h": round(r01_dur, 4),
        "fuel_t": round(r01_fuel, 4), "sog_kn": round(r01_sog, 4),
        "curr_along_kn": round(r01_sog - v_stw, 4),
        "still_fuel_t": round(r01_still_fuel, 4),
        "current_fuel_effect_t": round(r01_curr_eff, 4),
        "delta_fuel_vs_R01_t": 0.0,
        "delta_fuel_distance_t": 0.0,
        "delta_fuel_current_t": 0.0,
        "hs_max_m": "", "wave_exceedance_count": 0,
    })

    for r in csv.DictReader(CSV_IN.open(encoding="utf-8")):
        if r["found_feasible"] != "True":
            continue
        dist = float(r["best_distance_nm"])
        dur = float(r["best_duration_h"])
        fuel = float(r["best_fuel_t"])
        sog = dist / dur
        still_f = fuel_rate * (dist / v_stw)
        curr_eff = fuel - still_f
        df_tot = fuel - r01_fuel
        df_dist = still_f - r01_still_fuel
        df_curr = curr_eff - r01_curr_eff
        rows.append({
            "init_mode": r["init_mode"], "algorithm": r["algorithm"], "seed": r["seed"],
            "distance_nm": round(dist, 4), "duration_h": round(dur, 4),
            "fuel_t": round(fuel, 4), "sog_kn": round(sog, 4),
            "curr_along_kn": round(sog - v_stw, 4),
            "still_fuel_t": round(still_f, 4),
            "current_fuel_effect_t": round(curr_eff, 4),
            "delta_fuel_vs_R01_t": round(df_tot, 4),
            "delta_fuel_distance_t": round(df_dist, 4),
            "delta_fuel_current_t": round(df_curr, 4),
            "hs_max_m": r["hs_max_m"], "wave_exceedance_count": r["wave_exceedance_count"],
        })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_csv = OUT_DIR / "driver_decomposition.csv"
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    # Summary by algorithm (informed)
    summary_rows = []
    for a in ("R01", "COA", "RIME", "Hybrid_COA_RIME"):
        g = [x for x in rows if x["algorithm"] == a and x["init_mode"] in ("baseline", "informed")]
        summary_rows.append({
            "algorithm": a, "n": len(g),
            "distance_nm_mean": round(st.mean(x["distance_nm"] for x in g), 2),
            "duration_h_mean": round(st.mean(x["duration_h"] for x in g), 2),
            "sog_kn_mean": round(st.mean(x["sog_kn"] for x in g), 3),
            "curr_along_kn_mean": round(st.mean(x["curr_along_kn"] for x in g), 3),
            "fuel_t_mean": round(st.mean(x["fuel_t"] for x in g), 2),
            "current_fuel_effect_t_mean": round(st.mean(x["current_fuel_effect_t"] for x in g), 2),
            "delta_fuel_vs_R01_t_mean": round(st.mean(x["delta_fuel_vs_R01_t"] for x in g), 2),
            "delta_fuel_distance_t_mean": round(st.mean(x["delta_fuel_distance_t"] for x in g), 2),
            "delta_fuel_current_t_mean": round(st.mean(x["delta_fuel_current_t"] for x in g), 2),
        })
    sum_csv = OUT_DIR / "driver_summary_informed.csv"
    with sum_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
        w.writeheader()
        w.writerows(summary_rows)

    print("=== DRIVER SUMMARY (informed vs R01) ===")
    for s in summary_rows:
        print(s)

    # Check correlation between distance and fuel across 15 informed runs
    inf_rows = [x for x in rows if x["init_mode"] == "informed"]
    xs = [x["distance_nm"] for x in inf_rows]
    ys = [x["fuel_t"] for x in inf_rows]
    mx, my = st.mean(xs), st.mean(ys)
    r_corr = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (
        (sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** 0.5
    )
    print(f"Pearson r(distance_nm, fuel_t) across 15 informed runs = {r_corr:.4f}")
    best_hyb = min([x for x in inf_rows if x["algorithm"] == "Hybrid_COA_RIME"], key=lambda x: x["fuel_t"])
    print("Best Hybrid run decomposition:", best_hyb)
    (OUT_DIR / "driver_metrics.json").write_text(
        json.dumps({
            "speed_through_water_kn": v_stw,
            "fuel_rate_t_per_h": round(fuel_rate, 4),
            "pearson_r_dist_fuel_informed": round(r_corr, 4),
            "best_hybrid_run": best_hyb,
        }, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
