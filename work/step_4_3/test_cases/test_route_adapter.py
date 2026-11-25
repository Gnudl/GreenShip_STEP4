"""Bộ kiểm thử chuẩn hóa STEP 4.3 cho RouteAdapter (5+ ca kiểm thử bắt buộc)."""

import json
import sys
from pathlib import Path

import pytest

ROOT_DIR = Path(__file__).resolve().parents[3]
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from adapter.route_adapter import PENALTY_BASE, RouteAdapter


@pytest.fixture(scope="module")
def adapter():
    with RouteAdapter() as adp:
        yield adp


def test_case_1_valid_coastal_route(adapter):
    """Ca 1: Tuyến hợp lệ (5 waypoint trung gian trên biển, 0 vi phạm cứng)."""
    # 5 waypoints trung gian bám sát hành lang an toàn ngoài khơi Việt Nam
    vec_valid = [
        107.5000, 20.2000,
        109.5000, 15.0000,
        109.8000, 12.0000,
        107.8000, 10.2000,
        106.9700, 10.3400,
    ]
    res = adapter.evaluate_vector(vec_valid, route_id="TC01_VALID", name="Valid 5-WP coastal route")
    assert res["feasible"] is True, f"Tuyến TC01 phải khả thi, vi phạm: {res['violations_summary']}"
    assert res["violations_summary"]["hard_violation_count"] == 0
    assert res["metrics"]["fuel_t"] is not None
    assert res["adapter_fitness"] == res["metrics"]["fuel_t"]
    assert res["adapter_fitness"] < PENALTY_BASE
    assert len(res["waypoints"]) == 7  # Origin + 5 WP + Dest


def test_case_2_land_crossing_route(adapter):
    """Ca 2: Tuyến cắt đất (vi phạm LAND_CROSSING, bị phạt nặng theo feasibility-first)."""
    vec_land = [
        105.8000, 19.0000,
        105.9000, 17.5000,
        106.2000, 15.5000,
        106.5000, 13.5000,
        106.8000, 11.5000,
    ]
    res = adapter.evaluate_vector(vec_land, route_id="TC02_LAND_CROSSING", name="Deliberate land crossing")
    assert res["feasible"] is False
    assert "LAND_CROSSING" in res["violations_summary"]["hard_codes"]
    assert res["adapter_fitness"] >= PENALTY_BASE


def test_case_3_near_shore_route(adapter):
    """Ca 3: Tuyến sát bờ (kiểm tra tính nhất quán khi đi sát đường bờ và đảo ven bờ)."""
    vec_nearshore = [
        107.0500, 20.1000,
        106.9000, 18.2000,
        108.1500, 16.2000,
        109.2500, 13.8000,
        107.2500, 10.3500,
    ]
    res = adapter.evaluate_vector(vec_nearshore, route_id="TC03_NEAR_SHORE", name="Near-shore boundary test")
    # Dù khả thi hay cắt bán đảo nhỏ, hệ thống phải chạy hết pipeline nhất quán và khớp quy tắc
    assert res["metrics"]["distance_nm"] is not None
    if res["feasible"]:
        assert res["adapter_fitness"] == res["metrics"]["fuel_t"]
    else:
        assert res["adapter_fitness"] >= PENALTY_BASE
        assert res["violations_summary"]["hard_violation_count"] > 0


def test_case_4_out_of_coverage_route(adapter):
    """Ca 4: Tuyến vượt coverage (tọa độ nằm ngoài bounding box [105..111E, 9..22N])."""
    vec_oob = [
        107.5000, 20.2000,
        112.5000, 17.5000,  # Vượt east=111.0
        113.0000, 15.0000,  # Vượt east=111.0
        109.8000, 12.0000,
        107.1500, 10.2200,
    ]
    res = adapter.evaluate_vector(vec_oob, route_id="TC04_OUT_OF_COVERAGE", name="Out of spatial coverage")
    assert res["feasible"] is False
    assert res["coordinate_check"]["within_bounds"] is False
    hard_codes = res["violations_summary"]["hard_codes"]
    assert "OUT_OF_DOMAIN_BOUNDS" in hard_codes or "MANDATORY_WEATHER_INVALID" in hard_codes
    assert res["adapter_fitness"] >= PENALTY_BASE


def test_case_5_missing_weather_data(adapter):
    """Ca 5: Tuyến có dữ liệu thời tiết thiếu (không được thay bằng 0, phải báo MANDATORY_WEATHER_INVALID)."""
    def broken_weather(lat, lon, dt_utc):
        return {
            "valid": False,
            "query": {"lat": lat, "lon": lon, "time_utc": str(dt_utc)},
            "note": "Simulated missing ERA5 wind/wave data for STEP 4.3 test case 5",
        }

    with RouteAdapter(
        cfg=adapter.cfg,
        ship=adapter.ship,
        weather=broken_weather,
        land=adapter.land,
        auto_load_resources=False,
    ) as broken_adp:
        vec_valid = [
            107.5000, 20.2000,
            108.3000, 17.5000,
            109.5000, 15.0000,
            109.8000, 12.0000,
            107.1500, 10.2200,
        ]
        res = broken_adp.evaluate_vector(vec_valid, route_id="TC05_MISSING_WEATHER", name="Missing weather policy")
        assert res["feasible"] is False
        assert "MANDATORY_WEATHER_INVALID" in res["violations_summary"]["hard_codes"]
        assert res["adapter_fitness"] >= PENALTY_BASE


def test_step5_r01_reduction_must_recheck(adapter):
    """Bước 5: Rút gọn R01 từ 9 xuống 5 waypoint bằng cách bỏ 4 điểm cuối vịnh Gành Rái -> kiểm tra lại toàn tuyến."""
    # Lấy 5 điểm đầu của R01 và nối thẳng về cảng đích [107.08, 10.42]
    vec_r01_naive_5wp = [
        107.5000, 20.2000,
        108.3000, 17.5000,
        109.5000, 15.0000,
        109.8000, 12.0000,
        107.8000, 10.2000,
    ]
    res = adapter.evaluate_vector(vec_r01_naive_5wp, route_id="TC06_R01_REDUCED_5WP", name="R01 reduced to 5 WP")
    assert res["metrics"]["distance_nm"] is not None
    # Không mặc định hợp lệ; kết quả phải được quyết định thực tế bởi evaluate_route()
    assert isinstance(res["feasible"], bool)


def test_step6_offshore_mini_case():
    """Bước 6: Mini-case ngoài khơi (110.2E, 15.0N -> 110.2E, 13.5N) để kiểm chứng adapter."""
    with RouteAdapter(
        origin=[110.2000, 15.0000],
        destination=[110.2000, 13.5000],
    ) as mini_adp:
        vec_mini = [
            110.2000, 14.7000,
            110.2500, 14.4000,
            110.2000, 14.1000,
            110.1500, 13.8500,
            110.2000, 13.6500,
        ]
        res = mini_adp.evaluate_vector(vec_mini, route_id="TC07_MINI_OFFSHORE", name="Offshore mini-case")
        assert res["feasible"] is True
        assert res["violations_summary"]["hard_violation_count"] == 0
        assert res["adapter_fitness"] == res["metrics"]["fuel_t"]


def test_feasibility_first_ordering(adapter):
    """Bước 4: Đảm bảo mọi nghiệm khả thi đều có fitness nhỏ hơn mọi nghiệm không khả thi."""
    vec_valid = [
        107.5000, 20.2000,
        109.5000, 15.0000,
        109.8000, 12.0000,
        107.8000, 10.2000,
        106.9700, 10.3400,
    ]
    vec_land = [
        105.8000, 19.0000,
        105.9000, 17.5000,
        106.2000, 15.5000,
        106.5000, 13.5000,
        106.8000, 11.5000,
    ]
    r_valid = adapter.evaluate_vector(vec_valid, route_id="ORDER_VALID")
    r_land = adapter.evaluate_vector(vec_land, route_id="ORDER_LAND")
    assert r_valid["adapter_fitness"] < r_land["adapter_fitness"]


def test_early_rejection_flag(adapter):
    """Kiểm chứng tùy chọn early_reject_land cắt tỉa nhanh tuyến cắt đất."""
    vec_land = [
        105.8000, 19.0000,
        105.9000, 17.5000,
        106.2000, 15.5000,
        106.5000, 13.5000,
        106.8000, 11.5000,
    ]
    res_early = adapter.evaluate_vector(vec_land, route_id="EARLY_LAND", early_reject_land=True)
    assert res_early["feasible"] is False
    assert res_early["early_rejected"] is True
    assert "LAND_CROSSING" in res_early["violations_summary"]["hard_codes"]
