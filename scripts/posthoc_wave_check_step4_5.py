"""Đo lại (post-hoc) Hs dọc tuyến cho nghiệm khả thi tốt nhất của mỗi lượt chạy.

Đây là đánh giá bổ sung NGOÀI ngân sách FE của thuật toán (chỉ để báo cáo chỉ tiêu rủi ro sóng).
Đầu ra: work/step_4_5/raw_logs/posthoc_wave_check.csv
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from adapter.route_adapter import RouteAdapter  # noqa: E402

RAW = ROOT / "work" / "step_4_5" / "raw_logs" / "main"
rows_out = []
with RouteAdapter() as adp:
    for f in sorted(RAW.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        s, rows = d["summary"], d["per_fe"]
        feas = [r for r in rows if r["feasible"]]
        if not feas:
            continue
        b = min(feas, key=lambda r: r["fitness"])
        res = adp.evaluate_vector(b["vector"], route_id=f"posthoc_{f.stem}", early_reject_land=False)
        hs = []
        for seg in res["raw_eval_result"]["segments"]:
            for si in seg["sample_intervals"]:
                w = si["weather"]
                if w.get("valid") and w.get("wave_hs_m") is not None:
                    hs.append(float(w["wave_hs_m"]))
        rec = {
            "run": f.stem, "algorithm": s["algorithm"], "init_mode": s["init_mode"], "seed": s["seed"],
            "fuel_t_logged": b["fuel_t"], "fuel_t_recomputed": res["metrics"]["fuel_t"],
            "feasible_recomputed": res["feasible"], "samples": len(hs),
            "hs_max_m": round(max(hs), 4) if hs else "", "hs_mean_m": round(sum(hs) / len(hs), 4) if hs else "",
            "samples_hs_gt_2m": sum(1 for x in hs if x > 2.0),
        }
        rows_out.append(rec)
        print(rec, flush=True)
out = ROOT / "work" / "step_4_5" / "raw_logs" / "posthoc_wave_check.csv"
with out.open("w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows_out[0].keys()))
    w.writeheader()
    w.writerows(rows_out)
print("saved", out)
