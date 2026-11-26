"""Chạy thí nghiệm Pilot STEP 4.4: COA vs RIME vs Hybrid COA-RIME trên tuyến tàu biển."""

import csv
import json
import shutil
import sys
import time
from pathlib import Path

import numpy as np
import yaml

ROOT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from adapter.route_adapter import RouteAdapter
from algorithms import (
    CountedObjective,
    optimize_coa,
    optimize_hybrid_coa_rime,
    optimize_rime,
)


def main() -> None:
    cfg_path = SRC_DIR / "configs" / "pilot_config.yaml"
    pilot_cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))

    pop_size = int(pilot_cfg["algorithm_budget"]["population_size"])
    max_fe = int(pilot_cfg["algorithm_budget"]["max_fe"])
    seeds = [int(s) for s in pilot_cfg["algorithm_budget"]["seeds"]]
    early_reject = bool(pilot_cfg["algorithm_budget"]["early_reject_land"])

    out_dir = ROOT_DIR / "output" / "step_4_4" / "04_COA_RIME_Pilot"
    out_cfg_dir = out_dir / "configs"
    work_log_dir = ROOT_DIR / "work" / "step_4_4" / "pilot_logs"
    for d in (out_dir, out_cfg_dir, work_log_dir):
        d.mkdir(parents=True, exist_ok=True)

    # Lưu tag & config
    (out_dir / "code_tag.txt").write_text("hybrid-pilot-v1\n", encoding="utf-8")
    shutil.copy2(cfg_path, out_cfg_dir / "pilot_config.yaml")

    algos = [
        ("COA", optimize_coa),
        ("RIME", optimize_rime),
        ("Hybrid_COA_RIME", optimize_hybrid_coa_rime),
    ]

    fe_audit_rows = []
    exploration_rows = []
    full_json_records = []

    with RouteAdapter() as adp:
        lb, ub = adp.get_bounds_arrays()
        bounds = list(zip(lb, ub))

        for seed in seeds:
            for algo_name, algo_fn in algos:
                print(f"[Pilot] Running {algo_name} | seed={seed} | pop={pop_size} | max_fe={max_fe}...")
                step_logs = []

                def wrapped_obj(vec: np.ndarray) -> float:
                    fe_idx = len(step_logs) + 1
                    res = adp.evaluate_vector(
                        vec.tolist(),
                        route_id=f"{algo_name}_S{seed}_FE{fe_idx}",
                        name=f"{algo_name} candidate FE {fe_idx}",
                        early_reject_land=early_reject,
                    )
                    step_logs.append({
                        "fe_idx": fe_idx,
                        "fitness": res["adapter_fitness"],
                        "feasible": res["feasible"],
                        "early_rejected": res["early_rejected"],
                        "hard_violations": res["violations_summary"]["hard_violation_count"],
                        "runtime_s": res["metrics"]["runtime_s"],
                    })
                    return float(res["adapter_fitness"])

                counted = CountedObjective(wrapped_obj, budget=max_fe)
                t0 = time.perf_counter()
                best_x, best_f, hist_fe, hist_best = algo_fn(
                    counted, bounds, population_size=pop_size, max_fe=max_fe, seed=seed
                )
                total_runtime_s = round(time.perf_counter() - t0, 3)

                # Ghi log từng FE vào fe_audit_log
                for idx, item in enumerate(step_logs):
                    fe_audit_rows.append({
                        "algorithm": algo_name,
                        "seed": seed,
                        "fe_idx": item["fe_idx"],
                        "fitness": item["fitness"],
                        "best_so_far": hist_best[idx] if idx < len(hist_best) else best_f,
                        "feasible": item["feasible"],
                        "early_rejected": item["early_rejected"],
                        "hard_violations": item["hard_violations"],
                        "fe_runtime_s": item["runtime_s"],
                    })

                # Đánh giá lại nghiêm ngặt best_x qua full pipeline (early_reject_land=False)
                final_eval = adp.evaluate_vector(
                    best_x.tolist(),
                    route_id=f"{algo_name}_S{seed}_BEST",
                    name=f"{algo_name} best pilot route (seed {seed})",
                    early_reject_land=False,
                )
                m = final_eval["metrics"]
                v = final_eval["violations_summary"]
                wr = m["wave_risk_index"]

                exploration_rows.append({
                    "algorithm": algo_name,
                    "seed": seed,
                    "population_size": pop_size,
                    "fe_used": counted.fe,
                    "max_fe": max_fe,
                    "feasible": final_eval["feasible"],
                    "best_adapter_fitness": round(float(best_f), 4),
                    "distance_nm": m["distance_nm"],
                    "fuel_t": m["fuel_t"],
                    "duration_h": m["duration_h"],
                    "co2_t": m["co2_t"],
                    "wave_exceedance_count": wr["wave_exceedance_count"] if wr else 0,
                    "hard_violations": v["hard_violation_count"],
                    "hard_codes": ";".join(v["hard_codes"]),
                    "total_runtime_s": total_runtime_s,
                })

                full_json_records.append({
                    "algorithm": algo_name,
                    "seed": seed,
                    "fe_used": counted.fe,
                    "max_fe": max_fe,
                    "total_runtime_s": total_runtime_s,
                    "best_vector": [round(float(x), 6) for x in best_x.tolist()],
                    "best_fitness": float(best_f),
                    "history_fe": hist_fe,
                    "history_best": hist_best,
                    "final_route_evaluation": {
                        "route_id": final_eval["route_id"],
                        "waypoints": final_eval["waypoints"],
                        "feasible": final_eval["feasible"],
                        "metrics": final_eval["metrics"],
                        "violations_summary": final_eval["violations_summary"],
                    },
                })
                print(
                    f"  -> Done {algo_name}: FE={counted.fe}/{max_fe}, feasible={final_eval['feasible']}, "
                    f"best_f={best_f:.2f}, runtime={total_runtime_s:.1f}s"
                )

    # Xuất CSV & JSON
    fe_csv_path = out_dir / "fe_audit_log.csv"
    with fe_csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(fe_audit_rows[0].keys()))
        writer.writeheader()
        writer.writerows(fe_audit_rows)

    exp_csv_path = out_dir / "pilot_exploration.csv"
    with exp_csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(exploration_rows[0].keys()))
        writer.writeheader()
        writer.writerows(exploration_rows)

    (work_log_dir / "pilot_full_results.json").write_text(
        json.dumps(full_json_records, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("Saved all STEP 4.4 pilot artifacts!")


if __name__ == "__main__":
    main()
