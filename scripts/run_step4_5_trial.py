"""STEP 4.5 - lần chạy thử ngắn: khởi tạo có kiểm soát quanh tuyến khả thi TC01.

Mục đích: đo tỷ lệ khả thi và thời gian thực tế trước khi chốt cấu hình chạy chính.
Quần thể khởi tạo giống nhau cho mọi thuật toán (cùng seed).
"""

import csv
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from adapter.route_adapter import RouteAdapter
from algorithms import CountedObjective, optimize_coa, optimize_hybrid_coa_rime, optimize_rime

# Vector 5 waypoint trung gian của tuyến khả thi TC01 (work/step_4_3, 775.55 NM, 0 vi phạm)
SEED_VECTOR = np.array([107.5, 20.2, 109.5, 15.0, 109.8, 12.0, 107.8, 10.2, 106.97, 10.34])
INFORMED_FRACTION = 0.5
SIGMA_DEG = 0.3

ALGOS = {"COA": optimize_coa, "RIME": optimize_rime, "Hybrid_COA_RIME": optimize_hybrid_coa_rime}


def make_init_population(seed, pop_size, lb, ub, informed_fraction=INFORMED_FRACTION):
    rng = np.random.default_rng(10_000 + seed)
    lb, ub = np.array(lb), np.array(ub)
    pop = lb + rng.uniform(0.0, 1.0, (pop_size, len(lb))) * (ub - lb)
    n_inf = int(round(pop_size * informed_fraction))
    for i in range(n_inf):
        pop[i] = SEED_VECTOR + rng.normal(0.0, SIGMA_DEG, len(lb))
    return np.clip(pop, lb, ub)


def main():
    args = sys.argv[1:]
    algo_name = args[0] if args else "Hybrid_COA_RIME"
    max_fe = int(args[1]) if len(args) > 1 else 100
    seed = int(args[2]) if len(args) > 2 else 42
    pop_size = int(args[3]) if len(args) > 3 else 10

    log_dir = ROOT_DIR / "work" / "step_4_5" / "raw_logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    rows = []

    with RouteAdapter() as adp:
        lb, ub = adp.get_bounds_arrays()
        bounds = list(zip(lb, ub))
        init_pop = make_init_population(seed, pop_size, lb, ub)

        def obj(vec):
            idx = len(rows) + 1
            t0 = time.perf_counter()
            res = adp.evaluate_vector(vec.tolist(), route_id=f"{algo_name}_S{seed}_FE{idx}", early_reject_land=True)
            rows.append({
                "fe_idx": idx,
                "fitness": res["adapter_fitness"],
                "feasible": res["feasible"],
                "early_rejected": res["early_rejected"],
                "hard_violations": res["violations_summary"]["hard_violation_count"],
                "fuel_t": res["metrics"]["fuel_t"],
                "duration_h": res["metrics"]["duration_h"],
                "co2_t": res["metrics"]["co2_t"],
                "wave_exceedance_count": (res["metrics"]["wave_risk_index"] or {}).get("wave_exceedance_count", 0),
                "fe_runtime_s": round(time.perf_counter() - t0, 3),
            })
            print(f"FE {idx}/{max_fe} feasible={res['feasible']} fit={res['adapter_fitness']:.2f} t={rows[-1]['fe_runtime_s']}s", flush=True)
            return float(res["adapter_fitness"])

        counted = CountedObjective(obj, budget=max_fe)
        t0 = time.perf_counter()
        best_x, best_f, hist_fe, hist_best = ALGOS[algo_name](
            counted, bounds, population_size=pop_size, max_fe=max_fe, seed=seed, init_population=init_pop
        )
        total = round(time.perf_counter() - t0, 2)

    n_feas = sum(r["feasible"] for r in rows)
    summary = {
        "algorithm": algo_name, "seed": seed, "population_size": pop_size, "max_fe": max_fe, "fe_used": counted.fe,
        "feasible_evaluations": n_feas, "feasible_rate": round(n_feas / max(1, len(rows)), 4),
        "best_fitness": float(best_f), "total_runtime_s": total,
        "mean_fe_runtime_s": round(sum(r["fe_runtime_s"] for r in rows) / max(1, len(rows)), 3),
        "init": {"informed_fraction": INFORMED_FRACTION, "sigma_deg": SIGMA_DEG, "seed_vector": SEED_VECTOR.tolist()},
        "best_vector": [round(float(x), 6) for x in best_x],
    }
    tag = f"trial_{algo_name}_S{seed}_FE{max_fe}_N{pop_size}"
    (log_dir / f"{tag}.json").write_text(json.dumps({"summary": summary, "per_fe": rows}, indent=2), encoding="utf-8")
    with (log_dir / f"{tag}.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
