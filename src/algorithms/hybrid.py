# -*- coding: utf-8 -*-
"""
Hybrid COA-RIME Pilot (STEP 4.4) - Phiên bản tối thiểu không dùng Q-learning.

Quy tắc thiết kế:
- Chia quần thể thành 2 nhóm (50% sử dụng toán tử COA, 50% sử dụng toán tử RIME).
- Hai nhóm dùng chung một CountedObjective để đếm FE thống nhất và không vượt ngân sách.
- Chia sẻ nghiệm tốt nhất toàn cục (best_solution, best_fitness) giữa hai nhóm sau mỗi lần cập nhật.
"""

from typing import List, Tuple
import numpy as np

from .coa import competition, foraging, summer_resort
from .common import CountedObjective, check_bounds
from .rime import hard_rime_puncture, soft_rime_search


def optimize_hybrid_coa_rime(
    objective: CountedObjective,
    bounds: List[Tuple[float, float]],
    population_size: int = 20,
    max_fe: int = 3000,
    seed: int = 0,
    coa_ratio: float = 0.5,
    init_population=None,
):
    """Giao diện tối ưu hóa chuẩn cho phiên bản lai COA-RIME tối thiểu.

    Trả về: (best_solution, best_fitness, history_fe, history_best)
    """
    if population_size < 2:
        raise ValueError("population_size phải >= 2 để chia hai nhóm COA và RIME.")

    rng = np.random.default_rng(seed)
    dim = len(bounds)
    lb = np.array([b[0] for b in bounds], dtype=float)
    ub = np.array([b[1] for b in bounds], dtype=float)

    n_coa = max(1, min(population_size - 1, int(round(population_size * coa_ratio))))

    # 1. Khởi tạo quần thể chung
    X = lb + rng.uniform(0.0, 1.0, (population_size, dim)) * (ub - lb)
    if init_population is not None:
        # Quần thể khởi tạo do bên ngoài cung cấp (STEP 4.5); mặc định None giữ nguyên hành vi STEP 3.
        X = np.clip(np.array(init_population, dtype=float), lb, ub)
    fitness = np.full(population_size, float("inf"), dtype=float)
    for i in range(population_size):
        if objective.fe >= max_fe:
            break
        fitness[i] = objective(X[i])

    best_idx = int(np.argmin(fitness))
    best_solution = np.copy(X[best_idx])
    best_fitness = float(fitness[best_idx])

    max_iter = max(1, max_fe // population_size)
    t = 0
    while objective.fe < max_fe:
        t += 1

        # --- Nhóm 1: Toán tử COA (0 .. n_coa - 1) ---
        temp = rng.uniform(20.0, 35.0)
        C1 = 2.0 * (1.0 - t / max_iter) if t <= max_iter else 0.05
        X_cave = np.copy(best_solution)
        X_food = np.copy(best_solution)

        for i in range(n_coa):
            if objective.fe >= max_fe:
                break
            if temp > 30.0:
                if rng.uniform(0.0, 1.0) < 0.5:
                    X_cand = summer_resort(X[i], X_cave, C1, rng)
                else:
                    z = int(rng.integers(0, population_size))
                    X_cand = competition(X[i], X[z], X_cave)
            else:
                Q = rng.uniform(0.5, 2.5)
                X_cand = foraging(X[i], X_food, C1, Q, rng)

            X_cand = check_bounds(X_cand, bounds)
            f_new = objective(X_cand)
            if f_new < fitness[i]:
                fitness[i] = f_new
                X[i] = np.copy(X_cand)
                if f_new < best_fitness:
                    best_fitness = float(f_new)
                    best_solution = np.copy(X_cand)

        if objective.fe >= max_fe:
            break

        # --- Nhóm 2: Toán tử RIME (n_coa .. population_size - 1) ---
        R = rng.uniform(-1.0, 1.0) * np.cos((np.pi * t) / (2.0 * max_iter))
        E = np.sqrt(min(1.0, (t + 1.0) / max_iter))

        rime_pop = X[n_coa:]
        rime_fit = fitness[n_coa:]
        new_rime = soft_rime_search(rime_pop, best_solution, E, R, lb, ub, rng)
        new_rime = hard_rime_puncture(new_rime, best_solution, rime_fit, rng)

        for local_idx in range(len(rime_pop)):
            if objective.fe >= max_fe:
                break
            global_idx = n_coa + local_idx
            cand = check_bounds(new_rime[local_idx], bounds)
            f_new = objective(cand)
            if f_new < fitness[global_idx]:
                fitness[global_idx] = f_new
                X[global_idx] = np.copy(cand)
                if f_new < best_fitness:
                    best_fitness = float(f_new)
                    best_solution = np.copy(cand)

    return best_solution, best_fitness, objective.history_fe, objective.history_best
