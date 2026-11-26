"""Unit tests cho tính năng chuẩn hóa miền biến [-1, 1]^10 trong RouteAdapter."""

import sys
from pathlib import Path

import numpy as np

ROOT_DIR = Path(__file__).resolve().parents[3]
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from adapter.route_adapter import RouteAdapter


def test_default_backward_compatibility():
    adp = RouteAdapter(auto_load_resources=False)
    assert adp.normalized_space is False
    lb, ub = adp.get_bounds_arrays()
    assert lb == [105.0, 9.0] * 5
    assert ub == [111.0, 22.0] * 5


def test_normalized_bounds_and_bijection():
    adp = RouteAdapter(auto_load_resources=False, normalized_space=True)
    lb, ub = adp.get_bounds_arrays()
    assert lb == [-1.0] * 10
    assert ub == [1.0] * 10

    # Biên dưới -1 -> (105, 9), biên trên +1 -> (111, 22), tâm 0 -> (108, 15.5)
    assert np.allclose(adp.denormalize_vector([-1.0] * 10), [105.0, 9.0] * 5)
    assert np.allclose(adp.denormalize_vector([1.0] * 10), [111.0, 22.0] * 5)
    assert np.allclose(adp.denormalize_vector([0.0] * 10), [108.0, 15.5] * 5)

    # Tính khả nghịch với TC01
    tc01 = [107.5, 20.2, 109.5, 15.0, 109.8, 12.0, 107.8, 10.2, 106.97, 10.34]
    z = adp.normalize_vector(tc01)
    assert all(-1.0 <= v <= 1.0 for v in z)
    recovered = adp.denormalize_vector(z)
    assert np.allclose(recovered, tc01)

    # decode_vector giải mã đúng về tọa độ địa lý
    wps = adp.decode_vector(z)
    expected = [[tc01[2 * i], tc01[2 * i + 1]] for i in range(5)]
    assert np.allclose(wps, expected, atol=1e-6)
