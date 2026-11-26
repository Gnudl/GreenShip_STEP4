"""Kiểm thử tính đúng đắn của COA, RIME và Hybrid COA-RIME (STEP 4.4 - Bước 4 & Bước 5)."""

import sys
from pathlib import Path

import numpy as np

ROOT_DIR = Path(__file__).resolve().parents[3]
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from algorithms import (
    CountedObjective,
    check_bounds,
    optimize_coa,
    optimize_hybrid_coa_rime,
    optimize_rime,
)


def _sphere(x: np.ndarray) -> float:
    return float(np.sum((x - 1.5) ** 2))


def test_clipping_bounds():
    """Kiểm tra check_bounds luôn cắt nghiệm về trong [lb, ub]."""
    bounds = [(105.0, 111.0), (9.0, 22.0)] * 5
    x_out = np.array([100.0, 25.0, 115.0, 5.0, 108.0, 15.0, 104.9, 22.1, 111.1, 8.9])
    x_clipped = check_bounds(x_out, bounds)
    for idx, (lo, hi) in enumerate(bounds):
        assert lo <= x_clipped[idx] <= hi


def test_fe_budget_strict_equality_and_no_overflow():
    """Kiểm tra đếm FE chính xác, không thuật toán nào vượt quá max_fe."""
    bounds = [(-5.0, 5.0)] * 10
    max_fe = 55
    pop_size = 10

    for opt_fn in (optimize_coa, optimize_rime, optimize_hybrid_coa_rime):
        obj = CountedObjective(_sphere, budget=max_fe)
        best_x, best_f, hist_fe, hist_best = opt_fn(
            obj, bounds, population_size=pop_size, max_fe=max_fe, seed=42
        )
        assert obj.fe == max_fe
        assert len(hist_fe) == max_fe
        assert len(hist_best) == max_fe
        assert best_x.shape == (10,)
        # Kiểm tra best-so-far không bao giờ tăng
        assert all(hist_best[i] <= hist_best[i - 1] + 1e-12 for i in range(1, len(hist_best)))
        assert np.isclose(best_f, hist_best[-1])


def test_seed_reproducibility():
    """Kiểm tra tính tái lập tuyệt đối khi chạy cùng seed."""
    bounds = [(105.0, 111.0), (9.0, 22.0)] * 5
    max_fe = 40
    pop_size = 10

    for opt_fn in (optimize_coa, optimize_rime, optimize_hybrid_coa_rime):
        obj1 = CountedObjective(_sphere, budget=max_fe)
        x1, f1, _, hb1 = opt_fn(obj1, bounds, population_size=pop_size, max_fe=max_fe, seed=123)

        obj2 = CountedObjective(_sphere, budget=max_fe)
        x2, f2, _, hb2 = opt_fn(obj2, bounds, population_size=pop_size, max_fe=max_fe, seed=123)

        assert np.allclose(x1, x2)
        assert np.isclose(f1, f2)
        assert np.allclose(hb1, hb2)
