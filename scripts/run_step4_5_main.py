"""STEP 4.5 - đợt chạy chính: COA, RIME, Hybrid_COA_RIME; N = 20, 300 FE, nhiều seed.

Hai chế độ khởi tạo (cùng quần thể khởi tạo cho cả ba thuật toán ở mỗi seed):
  informed : 50% quần thể là nhiễu Gauss quanh tuyến khả thi TC01, 50% ngẫu nhiên toàn vùng
  random   : 100% ngẫu nhiên toàn vùng

Tùy chọn --normalized: chạy optimizer trên miền chuẩn hóa [-1, 1]^10 (RouteAdapter giải mã sang
tọa độ địa lý thật). Ghi trực tiếp hs_max_m và hs_mean_m từ evaluator cho các tuyến khả thi.
Mỗi job ghi một file JSON (có vector từng FE). Job đã có file kết quả sẽ được bỏ qua.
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


def _extract_wave_stats(eval_output):
    raw = eval_output.get("raw_eval_result") or {}
    hs_vals = []
    for seg in raw.get("segments", []):
        for si in seg.get("sample_intervals", []):
            w = si.get("weather") or {}
            if w.get("valid") and w.get("wave_hs_m") is not None:
                hs_vals.append(float(w["wave_hs_m"]))
    if not hs_vals:
        return None, None, 0
    return round(max(hs_vals), 4), round(sum(hs_vals) / len(hs_vals), 4), len(hs_vals)


def run_job(job):
    import numpy as np
    from adapter.route_adapter import RouteAdapter
    from algorithms import CountedObjective, optimize_coa, optimize_hybrid_coa_rime, optimize_rime
    from run_step4_5_trial import SEED_VECTOR, SIGMA_DEG, make_init_population

    algos = {"COA": optimize_coa, "RIME": optimize_rime, "Hybrid_COA_RIME": optimize_hybrid_coa_rime}
    algo, seed, mode, max_fe, pop, out_dir, normalized = job
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    final = out_dir / f"{mode}_{algo}_S{seed}.json"
    if final.exists():
        return {"job": f"{mode}_{algo}_S{seed}", "skipped": True}
    partial = out_dir / f"{mode}_{algo}_S{seed}.partial.jsonl"
    fh = partial.open("w", encoding="utf-8")
    rows = []

    with RouteAdapter(normalized_space=normalized) as adp:
        phys_lb, phys_ub = adp.get_physical_bounds_arrays()
        opt_lb, opt_ub = adp.get_bounds_arrays()
        bounds = list(zip(opt_lb, opt_ub))
        frac = 0.5 if mode == "informed" else 0.0
        init_phys = make_init_population(seed, pop, phys_lb, phys_ub, informed_fraction=frac)
        init_pop = (
            np.array([adp.normalize_vector(r) for r in init_phys], dtype=float)
            if normalized
            else init_phys
        )

        def obj(vec):
            idx = len(rows) + 1
            res = adp.evaluate_vector(vec.tolist(), route_id=f"{mode}_{algo}_S{seed}_FE{idx}", early_reject_land=True)
            m = res["metrics"]
            phys_vec = adp.denormalize_vector(vec.tolist()) if normalized else vec.tolist()
            hs_max, hs_mean, hs_n = _extract_wave_stats(res) if res["feasible"] else (None, None, 0)
            row = {
                "fe_idx": idx,
                "vector": [round(float(x), 6) for x in phys_vec],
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
                "hs_max_m": hs_max,
                "hs_mean_m": hs_mean,
                "wave_samples_count": hs_n,
                "fe_runtime_s": m["runtime_s"],
            }
            if normalized:
                row["norm_vector"] = [round(float(x), 6) for x in vec]
            rows.append(row)
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
            fh.flush()
            return float(res["adapter_fitness"])

        counted = CountedObjective(obj, budget=max_fe)
        t0 = time.perf_counter()
        best_opt, best_f, hist_fe, hist_best = algos[algo](
            counted, bounds, population_size=pop, max_fe=max_fe, seed=seed, init_population=init_pop
        )
        total = round(time.perf_counter() - t0, 2)
        best_phys = adp.denormalize_vector(best_opt.tolist()) if normalized else best_opt.tolist()
    fh.close()

    feas = [r for r in rows if r["feasible"]]
    best_row = min(rows, key=lambda r: r["fitness"])

    def clip_ratio(sub):
        if not sub or not normalized:
            return None
        vals = [sum(1 for z in r["norm_vector"] if abs(abs(z) - 1.0) < 1e-6) / len(r["norm_vector"]) for r in sub]
        return round(sum(vals) / len(vals), 4)

    summary = {
        "algorithm": algo, "seed": seed, "init_mode": mode, "normalized_space": normalized,
        "population_size": pop, "max_fe": max_fe, "fe_used": counted.fe,
        "feasible_evaluations": len(feas),
        "feasible_rate_over_evaluations": round(len(feas) / max(1, len(rows)), 4),
        "distinct_vectors": len({tuple(r["vector"]) for r in rows}),
        "distinct_feasible_vectors": len({tuple(r["vector"]) for r in feas}),
        "found_feasible": bool(feas),
        "best_fitness": float(best_f),
        "best_row_fe_idx": best_row["fe_idx"],
        "best_row_feasible": best_row["feasible"],
        "best_vector": [round(float(x), 6) for x in best_phys],
        "bound_clip_ratio_fe21_100": clip_ratio(rows[20:100]),
        "bound_clip_ratio_fe101_end": clip_ratio(rows[100:]),
        "total_runtime_s": total,
        "init": {"mode": mode, "informed_fraction": frac, "sigma_deg": SIGMA_DEG,
                 "seed_vector": SEED_VECTOR.tolist() if mode == "informed" else None},
    }
    final.write_text(json.dumps({"summary": summary, "history_best": hist_best, "per_fe": rows},
                                ensure_ascii=False), encoding="utf-8")
    partial.unlink(missing_ok=True)
    return {"job": f"{mode}_{algo}_S{seed}", "skipped": False, "runtime_s": total,
            "feasible": len(feas), "distinct_feas": summary["distinct_feasible_vectors"],
            "best_fitness": round(float(best_f), 4),
            "clip_late": summary["bound_clip_ratio_fe101_end"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--informed-seeds", default="1,42,100,2024,9999")
    ap.add_argument("--random-seeds", default="1,42")
    ap.add_argument("--max-fe", type=int, default=300)
    ap.add_argument("--pop", type=int, default=20)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--out", default=str(ROOT_DIR / "work" / "step_4_5" / "raw_logs" / "main"))
    ap.add_argument("--algos", default=",".join(ALGO_NAMES))
    ap.add_argument("--normalized", action="store_true")
    a = ap.parse_args()
    algos = a.algos.split(",")
    jobs = []
    for s in [int(x) for x in a.informed_seeds.split(",") if x.strip().isdigit()]:
        for al in algos:
            jobs.append((al, s, "informed", a.max_fe, a.pop, a.out, a.normalized))
    for s in [int(x) for x in a.random_seeds.split(",") if x.strip().isdigit()]:
        for al in algos:
            jobs.append((al, s, "random", a.max_fe, a.pop, a.out, a.normalized))
    print(f"jobs={len(jobs)} workers={a.workers} max_fe={a.max_fe} pop={a.pop} normalized={a.normalized} out={a.out}", flush=True)
    t0 = time.perf_counter()
    with ProcessPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(run_job, j): j for j in jobs}
        for f in as_completed(futs):
            print(json.dumps(f.result(), ensure_ascii=False), f"| elapsed_s={round(time.perf_counter() - t0)}", flush=True)
    print("ALL DONE", round(time.perf_counter() - t0), "s", flush=True)


if __name__ == "__main__":
    main()
