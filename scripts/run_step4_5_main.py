"""STEP 4.5 - đợt chạy chính: COA, RIME, Hybrid_COA_RIME; N = 20, 300 FE, nhiều seed.

Hai chế độ khởi tạo (cùng quần thể khởi tạo cho cả ba thuật toán ở mỗi seed):
  informed : 50% quần thể là nhiễu Gauss quanh tuyến khả thi TC01, 50% ngẫu nhiên toàn vùng
  random   : 100% ngẫu nhiên toàn vùng

Mỗi job ghi một file JSON (có vector từng FE). Job đã có file kết quả sẽ được bỏ qua (chạy lại được).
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


def run_job(job):
    import numpy as np
    from adapter.route_adapter import RouteAdapter
    from algorithms import CountedObjective, optimize_coa, optimize_hybrid_coa_rime, optimize_rime
    from run_step4_5_trial import SEED_VECTOR, SIGMA_DEG, make_init_population

    algos = {"COA": optimize_coa, "RIME": optimize_rime, "Hybrid_COA_RIME": optimize_hybrid_coa_rime}
    algo, seed, mode, max_fe, pop, out_dir = job
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    final = out_dir / f"{mode}_{algo}_S{seed}.json"
    if final.exists():
        return {"job": f"{mode}_{algo}_S{seed}", "skipped": True}
    partial = out_dir / f"{mode}_{algo}_S{seed}.partial.jsonl"
    fh = partial.open("w", encoding="utf-8")
    rows = []

    with RouteAdapter() as adp:
        lb, ub = adp.get_bounds_arrays()
        bounds = list(zip(lb, ub))
        frac = 0.5 if mode == "informed" else 0.0
        init_pop = make_init_population(seed, pop, lb, ub, informed_fraction=frac)

        def obj(vec):
            idx = len(rows) + 1
            res = adp.evaluate_vector(vec.tolist(), route_id=f"{mode}_{algo}_S{seed}_FE{idx}", early_reject_land=True)
            m = res["metrics"]
            row = {
                "fe_idx": idx,
                "vector": [round(float(x), 6) for x in vec],
                "fitness": res["adapter_fitness"],
                "feasible": res["feasible"],
                "early_rejected": res["early_rejected"],
                "hard_violations": res["violations_summary"]["hard_violation_count"],
                "hard_codes": res["violations_summary"]["hard_codes"],
                "distance_nm": m["distance_nm"],
                "fuel_t": m["fuel_t"],
                "duration_h": m["duration_h"],
                "co2_t": m["co2_t"],
                "wave_risk_index": m["wave_risk_index"],
                "fe_runtime_s": m["runtime_s"],
            }
            rows.append(row)
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
            fh.flush()
            return float(res["adapter_fitness"])

        counted = CountedObjective(obj, budget=max_fe)
        t0 = time.perf_counter()
        best_x, best_f, hist_fe, hist_best = algos[algo](
            counted, bounds, population_size=pop, max_fe=max_fe, seed=seed, init_population=init_pop
        )
        total = round(time.perf_counter() - t0, 2)
    fh.close()

    feas = [r for r in rows if r["feasible"]]
    best_row = min(rows, key=lambda r: r["fitness"])
    summary = {
        "algorithm": algo, "seed": seed, "init_mode": mode, "population_size": pop,
        "max_fe": max_fe, "fe_used": counted.fe,
        "feasible_evaluations": len(feas),
        "feasible_rate_over_evaluations": round(len(feas) / max(1, len(rows)), 4),
        "distinct_vectors": len({tuple(r["vector"]) for r in rows}),
        "distinct_feasible_vectors": len({tuple(r["vector"]) for r in feas}),
        "found_feasible": bool(feas),
        "best_fitness": float(best_f),
        "best_row_fe_idx": best_row["fe_idx"],
        "best_row_feasible": best_row["feasible"],
        "best_vector": [round(float(x), 6) for x in best_x],
        "total_runtime_s": total,
        "init": {"mode": mode, "informed_fraction": frac, "sigma_deg": SIGMA_DEG,
                 "seed_vector": SEED_VECTOR.tolist() if mode == "informed" else None},
    }
    final.write_text(json.dumps({"summary": summary, "history_best": hist_best, "per_fe": rows},
                                ensure_ascii=False), encoding="utf-8")
    partial.unlink(missing_ok=True)
    return {"job": f"{mode}_{algo}_S{seed}", "skipped": False, "runtime_s": total,
            "feasible": len(feas), "best_fitness": float(best_f)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--informed-seeds", default="1,42,100,2024,9999")
    ap.add_argument("--random-seeds", default="1,42")
    ap.add_argument("--max-fe", type=int, default=300)
    ap.add_argument("--pop", type=int, default=20)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--out", default=str(ROOT_DIR / "work" / "step_4_5" / "raw_logs" / "main"))
    ap.add_argument("--algos", default=",".join(ALGO_NAMES))
    a = ap.parse_args()
    algos = a.algos.split(",")
    jobs = []
    for s in [int(x) for x in a.informed_seeds.split(",") if x.strip().isdigit()]:
        for al in algos:
            jobs.append((al, s, "informed", a.max_fe, a.pop, a.out))
    for s in [int(x) for x in a.random_seeds.split(",") if x.strip().isdigit()]:
        for al in algos:
            jobs.append((al, s, "random", a.max_fe, a.pop, a.out))
    print(f"jobs={len(jobs)} workers={a.workers} max_fe={a.max_fe} pop={a.pop} out={a.out}", flush=True)
    t0 = time.perf_counter()
    with ProcessPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(run_job, j): j for j in jobs}
        for f in as_completed(futs):
            print(json.dumps(f.result(), ensure_ascii=False), f"| elapsed_s={round(time.perf_counter() - t0)}", flush=True)
    print("ALL DONE", round(time.perf_counter() - t0), "s", flush=True)


if __name__ == "__main__":
    main()
