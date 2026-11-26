"""Chạy thử chuẩn hóa miền biến [-1, 1]^10 cho COA, RIME, Hybrid (N=20, 150 FE, seed=42).

Mục đích: kiểm chứng xem RIME có hết lỗi văng biên (53% ở bản cũ) và nửa RIME trong Hybrid
có bắt đầu đóng góp cải thiện hay không. Giữ nguyên log cũ, ghi vào work/step_4_5/raw_logs/norm_trial/.
"""

import argparse
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
for p in (str(ROOT_DIR / "src"), str(ROOT_DIR / "scripts")):
    if p not in sys.path:
        sys.path.insert(0, p)

ALGO_NAMES = ["COA", "RIME", "Hybrid_COA_RIME"]


def run_norm_job(job):
    import numpy as np
    from adapter.route_adapter import RouteAdapter
    from algorithms import CountedObjective, optimize_coa, optimize_hybrid_coa_rime, optimize_rime
    from run_step4_5_trial import SEED_VECTOR, SIGMA_DEG, make_init_population

    algos = {"COA": optimize_coa, "RIME": optimize_rime, "Hybrid_COA_RIME": optimize_hybrid_coa_rime}
    algo, seed, mode, max_fe, pop, out_dir = job
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    final = out_dir / f"norm_{mode}_{algo}_S{seed}_FE{max_fe}.json"
    if final.exists():
        return {"job": final.stem, "skipped": True}

    rows = []
    with RouteAdapter(normalized_space=True) as adp:
        phys_lb, phys_ub = adp.get_physical_bounds_arrays()
        norm_lb, norm_ub = adp.get_bounds_arrays()
        bounds = list(zip(norm_lb, norm_ub))

        # Sinh cùng quần thể địa lý như đợt cũ rồi ánh xạ sang [-1, 1]^10 để so sánh công bằng tuyệt đối
        frac = 0.5 if mode == "informed" else 0.0
        init_phys = make_init_population(seed, pop, phys_lb, phys_ub, informed_fraction=frac)
        init_norm = np.array([adp.normalize_vector(row) for row in init_phys], dtype=float)

        def obj(z_vec):
            idx = len(rows) + 1
            res = adp.evaluate_vector(
                z_vec.tolist(),
                route_id=f"norm_{mode}_{algo}_S{seed}_FE{idx}",
                early_reject_land=True,
            )
            phys_vec = adp.denormalize_vector(z_vec.tolist())
            m = res["metrics"]
            row = {
                "fe_idx": idx,
                "norm_vector": [round(float(x), 6) for x in z_vec],
                "vector": [round(float(x), 6) for x in phys_vec],
                "fitness": res["adapter_fitness"],
                "feasible": res["feasible"],
                "early_rejected": res["early_rejected"],
                "hard_violations": res["violations_summary"]["hard_violation_count"],
                "fuel_t": m["fuel_t"],
                "duration_h": m["duration_h"],
                "co2_t": m["co2_t"],
                "fe_runtime_s": m["runtime_s"],
            }
            rows.append(row)
            return float(res["adapter_fitness"])

        counted = CountedObjective(obj, budget=max_fe)
        t0 = time.perf_counter()
        best_z, best_f, hist_fe, hist_best = algos[algo](
            counted, bounds, population_size=pop, max_fe=max_fe, seed=seed, init_population=init_norm
        )
        total = round(time.perf_counter() - t0, 2)
        best_phys = adp.denormalize_vector(best_z.tolist())

    feas = [r for r in rows if r["feasible"]]
    # Đếm tỷ lệ tọa độ nằm đúng biên [-1, 1] ở FE 21-100 và FE > 100
    def bound_ratio(sub):
        if not sub:
            return None
        vals = [sum(1 for z in r["norm_vector"] if abs(abs(z) - 1.0) < 1e-6) / len(r["norm_vector"]) for r in sub]
        return round(sum(vals) / len(vals), 4)

    summary = {
        "algorithm": algo, "seed": seed, "init_mode": mode, "normalized_space": True,
        "population_size": pop, "max_fe": max_fe, "fe_used": counted.fe,
        "feasible_evaluations": len(feas),
        "distinct_feasible_vectors": len({tuple(r["vector"]) for r in feas}),
        "found_feasible": bool(feas),
        "best_fitness": float(best_f),
        "best_vector": [round(float(x), 6) for x in best_phys],
        "bound_clip_ratio_fe21_100": bound_ratio(rows[20:100]),
        "bound_clip_ratio_fe101_end": bound_ratio(rows[100:]),
        "total_runtime_s": total,
        "init": {"mode": mode, "informed_fraction": frac, "sigma_deg": SIGMA_DEG,
                 "seed_vector": SEED_VECTOR.tolist() if mode == "informed" else None},
    }
    final.write_text(json.dumps({"summary": summary, "history_best": hist_best, "per_fe": rows},
                                ensure_ascii=False), encoding="utf-8")
    return {"job": final.stem, "feasible": len(feas), "distinct_feas": summary["distinct_feasible_vectors"],
            "best_fitness": round(float(best_f), 3),
            "clip_early": summary["bound_clip_ratio_fe21_100"],
            "clip_late": summary["bound_clip_ratio_fe101_end"],
            "runtime_s": total}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--max-fe", type=int, default=150)
    ap.add_argument("--pop", type=int, default=20)
    ap.add_argument("--mode", default="informed")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--out", default=str(ROOT_DIR / "work" / "step_4_5" / "raw_logs" / "norm_trial"))
    a = ap.parse_args()
    jobs = [(al, a.seed, a.mode, a.max_fe, a.pop, a.out) for al in ALGO_NAMES]
    print(f"Running {len(jobs)} normalized jobs | seed={a.seed} | pop={a.pop} | max_fe={a.max_fe}", flush=True)
    t0 = time.perf_counter()
    with ProcessPoolExecutor(max_workers=a.workers) as ex:
        for f in as_completed([ex.submit(run_norm_job, j) for j in jobs]):
            print(json.dumps(f.result(), ensure_ascii=False), flush=True)
    print("DONE in", round(time.perf_counter() - t0, 1), "s", flush=True)


if __name__ == "__main__":
    main()
