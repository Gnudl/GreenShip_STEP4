# -*- coding: utf-8 -*-
"""
Bộ kiểm thử bất biến và kiểm chứng tính toàn vẹn của Evaluator đóng băng (STEP 4.2).
Phụ trách kiểm toán: Nguyễn Trần Như Nguyệt, Đặng Long Ngũ
Mục tiêu:
1. Tính tất định (Determinism): Cùng đầu vào bắt buộc ra cùng kết quả (100% khớp).
2. Độ nhạy dòng hải lưu: Dòng thuận giảm duration, dòng nghịch tăng duration.
3. Ràng buộc mềm sóng: Sóng > 2m làm tăng chỉ số rủi ro (weather risk), không đổi feasible.
4. Ràng buộc cứng đất liền: Tuyến cắt đa giác đất liền báo lỗi LAND_CROSSING và feasible=False.
5. Dữ liệu ngoài phạm vi: Dữ liệu thiếu/vượt thời gian báo lỗi rõ ràng, không gán về 0.
6. Cấu trúc đầu ra: Đầy đủ các trường fuel_t, duration_h, co2_t, violations theo hợp đồng.
"""

import sys
import copy
import json
import pytest
import yaml
from pathlib import Path

# Thêm đường dẫn mã nguồn step4
STEP4_ROOT = Path(__file__).resolve().parents[3]
EVAL_DIR = STEP4_ROOT / "src" / "evaluator"
if str(STEP4_ROOT) not in sys.path:
    sys.path.insert(0, str(STEP4_ROOT))
if str(EVAL_DIR) not in sys.path:
    sys.path.insert(0, str(EVAL_DIR))

from src.evaluator import (
    evaluate_route,
    KhoDuLieuThoiTiet,
    MatNaDatLien,
    doc_cac_tuyen,
    doc_tham_so_tau,
)

@pytest.fixture(scope="module")
def env_setup():
    """Khởi tạo môi trường dữ liệu và cấu hình một lần cho toàn bộ module kiểm thử."""
    cfg_path = STEP4_ROOT / "src" / "configs" / "scenario.yaml"
    ship_path = STEP4_ROOT / "src" / "configs" / "ship.json"
    data_dir = STEP4_ROOT / "data" / "processed"
    shape_path = STEP4_ROOT / "data" / "land" / "ne_10m_land" / "ne_10m_land.shp"
    routes_path = STEP4_ROOT / "data" / "routes" / "manual_routes.json"

    with open(cfg_path, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    with open(ship_path, encoding="utf-8") as f:
        ship = json.load(f)

    weather = KhoDuLieuThoiTiet(data_dir)
    land = MatNaDatLien.doc_tu_shapefile(shape_path)
    routes = doc_cac_tuyen(routes_path)
    r01 = next(r for r in routes if r["route_id"] == "R01")

    return {
        "cfg": cfg,
        "ship": ship,
        "weather": weather,
        "land": land,
        "r01": r01,
        "departure_utc": cfg["departure_utc"],
    }


def test_evaluator_determinism(env_setup):
    """Kiểm thử tính bất biến/tất định: chạy 2 lần cùng tham số cho kết quả giống hệt nhau."""
    cfg = env_setup["cfg"]
    ship = env_setup["ship"]
    weather = env_setup["weather"]
    land = env_setup["land"]
    r01 = env_setup["r01"]
    dep_utc = env_setup["departure_utc"]

    res1 = evaluate_route(r01, dep_utc, ship, weather, land, cfg)
    res2 = evaluate_route(r01, dep_utc, ship, weather, land, cfg)

    assert res1["feasible"] is True
    assert res2["feasible"] is True
    assert res1["distance_nm"] == pytest.approx(res2["distance_nm"], abs=1e-6)
    assert res1["duration_h"] == pytest.approx(res2["duration_h"], abs=1e-6)
    assert res1["fuel_t"] == pytest.approx(res2["fuel_t"], abs=1e-6)
    assert res1["co2_t"] == pytest.approx(res2["co2_t"], abs=1e-6)
    assert res1["hard_violation_count"] == res2["hard_violation_count"] == 0
    assert res1["soft_violation_count"] == res2["soft_violation_count"] == 0


def test_r01_baseline_metrics(env_setup):
    """Kiểm chứng số liệu chuẩn của tuyến cơ sở R01."""
    cfg = env_setup["cfg"]
    ship = env_setup["ship"]
    weather = env_setup["weather"]
    land = env_setup["land"]
    r01 = env_setup["r01"]
    dep_utc = env_setup["departure_utc"]

    res = evaluate_route(r01, dep_utc, ship, weather, land, cfg)

    assert res["feasible"] is True
    assert res["distance_nm"] == pytest.approx(779.6024, rel=1e-3)
    assert res["duration_h"] == pytest.approx(62.6890, rel=1e-3)
    assert res["fuel_t"] == pytest.approx(59.5545, rel=1e-3)
    assert res["co2_t"] == pytest.approx(185.4528, rel=1e-3)
    assert res["hard_violation_count"] == 0


def test_current_sensitivity(env_setup):
    """Kiểm thử tác động của dòng chảy đến thời gian hành trình."""
    cfg = env_setup["cfg"]
    ship = env_setup["ship"]
    weather = env_setup["weather"]
    land = env_setup["land"]
    r01 = env_setup["r01"]
    dep_utc = env_setup["departure_utc"]

    res_with_current = evaluate_route(r01, dep_utc, ship, weather, land, cfg)

    # Đánh giá trong trường hợp không có dòng chảy
    # duration với dòng chảy thực tế phải khác biệt hợp lý so với duration thuần (distance / STW)
    speed_through_water_kn = ship["parameters"]["speed_through_water_kn"]["value"]
    duration_calm_h = res_with_current["distance_nm"] / speed_through_water_kn

    # Do dòng chảy dọc tuyến Biển Đông tháng 10 có xu hướng chảy xuống phía Nam (thuận chiều từ Hải Phòng vào Cái Mép)
    # Thời gian thực tế phải thấp hơn thời gian nước tĩnh
    assert res_with_current["duration_h"] < duration_calm_h
    # Tiêu hao nhiên liệu biến thiên tương ứng theo thời gian
    assert res_with_current["fuel_t"] < (duration_calm_h * ship["parameters"]["service_power_kw"]["value"] * ship["parameters"]["sfoc_g_per_kwh"]["value"] / 1e6)


def test_wave_soft_constraint_policy(env_setup):
    """Kiểm thử chính sách sóng vượt ngưỡng 2m: là ràng buộc mềm, không làm mất tính khả thi."""
    cfg = copy.deepcopy(env_setup["cfg"])
    ship = env_setup["ship"]
    weather = env_setup["weather"]
    land = env_setup["land"]
    r01 = env_setup["r01"]
    dep_utc = env_setup["departure_utc"]

    # Giảm ngưỡng sóng xuống 0.5 m để cố tình kích hoạt vi phạm sóng
    cfg["constraints"]["wave"]["swh_threshold_m"] = 0.5

    res = evaluate_route(r01, dep_utc, ship, weather, land, cfg)

    # Phải vẫn khả thi (feasible == True) vì sóng là ràng buộc mềm
    assert res["feasible"] is True
    # Phải ghi nhận soft violations
    assert res["soft_violation_count"] > 0
    assert res["total_normalized_violation"] > 0.0
    # Phải chứa mã WAVE_HEIGHT_EXCEEDED
    soft_codes = [v["code"] for v in res["violations"]["soft"]]
    assert "WAVE_HEIGHT_EXCEEDED" in soft_codes


def test_hard_constraint_land_crossing(env_setup):
    """Kiểm thử ràng buộc cứng đất liền: tuyến cắt đất phải trả feasible=False."""
    cfg = env_setup["cfg"]
    ship = env_setup["ship"]
    weather = env_setup["weather"]
    land = env_setup["land"]
    dep_utc = env_setup["departure_utc"]

    # Tuyến trắc địa trực tiếp cắt đất liền miền Trung Việt Nam
    gc_route = {
        "route_id": "GC_DIRECT",
        "name": "Great Circle Direct",
        "waypoints": [
            (106.8333, 20.6667),  # Hải Phòng
            (107.05, 10.5167),    # Cái Mép
        ]
    }

    res = evaluate_route(gc_route, dep_utc, ship, weather, land, cfg)

    assert res["feasible"] is False
    assert res["hard_violation_count"] > 0
    hard_codes = [v["code"] for v in res["violations"]["hard"]]
    assert "LAND_CROSSING" in hard_codes


def test_missing_weather_policy(env_setup):
    """Kiểm thử dữ liệu thiếu/ngoài vùng: không tự động gán về 0 mà phải báo lỗi cứng."""
    cfg = env_setup["cfg"]
    ship = env_setup["ship"]
    weather = env_setup["weather"]
    land = env_setup["land"]

    # Tọa độ nằm ngoài phạm vi Bounding Box của dữ liệu ERA5/Copernicus (ví dụ giữa Thái Bình Dương)
    out_of_bounds_route = {
        "route_id": "OUT_OF_BOUNDS",
        "name": "Pacific Route",
        "waypoints": [
            (130.0, 15.0),
            (135.0, 15.0),
        ]
    }

    res = evaluate_route(out_of_bounds_route, "2024-10-10T00:00:00Z", ship, weather, land, cfg)

    assert res["feasible"] is False
    hard_codes = [v["code"] for v in res["violations"]["hard"]]
    assert "MANDATORY_WEATHER_INVALID" in hard_codes


def test_eta_out_of_range_policy(env_setup):
    """Kiểm thử thời gian vượt biên dữ liệu: tàu đi quá lâu vượt ngưỡng coverage phải báo lỗi."""
    cfg = env_setup["cfg"]
    ship = env_setup["ship"]
    weather = env_setup["weather"]
    land = env_setup["land"]
    r01 = env_setup["r01"]

    # Khởi hành vào thời điểm sát biên kết thúc dữ liệu (ví dụ 2024-10-14T20:00:00Z)
    late_dep_utc = "2024-10-14T20:00:00Z"

    res = evaluate_route(r01, late_dep_utc, ship, weather, land, cfg)

    assert res["feasible"] is False
    hard_codes = [v["code"] for v in res["violations"]["hard"]]
    assert "WEATHER_TIME_OUT_OF_RANGE" in hard_codes


def test_output_schema_integrity(env_setup):
    """Kiểm thử cấu trúc hợp đồng dữ liệu đầu ra có đầy đủ các trường yêu cầu."""
    cfg = env_setup["cfg"]
    ship = env_setup["ship"]
    weather = env_setup["weather"]
    land = env_setup["land"]
    r01 = env_setup["r01"]
    dep_utc = env_setup["departure_utc"]

    res = evaluate_route(r01, dep_utc, ship, weather, land, cfg)

    expected_keys = [
        "feasible",
        "distance_nm",
        "duration_h",
        "fuel_t",
        "co2_t",
        "hard_violation_count",
        "soft_violation_count",
        "total_normalized_violation",
        "violations",
    ]
    for k in expected_keys:
        assert k in res, f"Thiếu trường kết quả bắt buộc: {k}"

    assert isinstance(res["violations"], dict)
    assert "hard" in res["violations"]
    assert "soft" in res["violations"]
    assert isinstance(res["violations"]["hard"], list)
    assert isinstance(res["violations"]["soft"], list)
