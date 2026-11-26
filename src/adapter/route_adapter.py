"""Route Adapter chuyển đổi vector nghiệm liên tục 10 chiều sang lộ trình tàu biển WGS84.

Chuỗi xử lý chuẩn (STEP 4.3):
    vector (10D) -> 5 waypoints [lon, lat] -> ghép cảng đi/đích
    -> kiểm tra tọa độ & thứ tự -> evaluate_route() -> fitness (feasibility-first) + violations
"""

import json
import math
import sys
import time
from copy import deepcopy
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import yaml

# Đảm bảo import được các module trong src/evaluator/
_EVALUATOR_DIR = Path(__file__).resolve().parents[1] / "evaluator"
if str(_EVALUATOR_DIR) not in sys.path:
    sys.path.insert(0, str(_EVALUATOR_DIR))

from constraints import tao_vi_pham  # noqa: E402
from evaluator import evaluate_route  # noqa: E402
from route_geometry import (  # noqa: E402
    MatNaDatLien,
    danh_gia_hinh_hoc_tuyen,
    doc_cac_tuyen,
    tinh_khoang_cach_tuyen_nm,
)
from weather import KhoDuLieuThoiTiet  # noqa: E402

NUM_INTERMEDIATE_WAYPOINTS = 5
VECTOR_DIM = 2 * NUM_INTERMEDIATE_WAYPOINTS  # D = 10

# Tọa độ mặc định khóa theo src/configs/scenario.yaml, chuẩn [longitude, latitude] WGS84
ORIGIN_DEFAULT: Tuple[float, float] = (106.8333, 20.6667)       # Hai Phong approach point
DESTINATION_DEFAULT: Tuple[float, float] = (107.0800, 10.4200)  # Cai Mep-Thi Vai approach point

BOUNDS_DEFAULT: Dict[str, float] = {
    "lon_min": 105.0,
    "lon_max": 111.0,
    "lat_min": 9.0,
    "lat_max": 22.0,
}

PENALTY_BASE = 1_000_000.0


def _tim_thu_muc_goc() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "data").exists() and (parent / "src" / "configs").exists():
            return parent
    return Path(__file__).resolve().parents[2]


class RouteAdapter:
    """Bộ chuyển đổi giữa vector quyết định liên tục của optimizer và evaluator đóng băng."""

    def __init__(
        self,
        origin: Sequence[float] = ORIGIN_DEFAULT,
        destination: Sequence[float] = DESTINATION_DEFAULT,
        num_intermediate: int = NUM_INTERMEDIATE_WAYPOINTS,
        bounds: Optional[Dict[str, float]] = None,
        cfg: Optional[Dict[str, Any]] = None,
        ship: Optional[Dict[str, Any]] = None,
        weather: Optional[Any] = None,
        land: Optional[Any] = None,
        auto_load_resources: bool = True,
        normalized_space: bool = False,
    ) -> None:
        self.origin = [float(origin[0]), float(origin[1])]
        self.destination = [float(destination[0]), float(destination[1])]
        self.num_intermediate = int(num_intermediate)
        self.vector_dim = 2 * self.num_intermediate
        self.bounds = dict(bounds) if bounds is not None else dict(BOUNDS_DEFAULT)
        self.normalized_space = bool(normalized_space)

        self._owns_weather = False
        root = _tim_thu_muc_goc()

        if cfg is None and auto_load_resources:
            cfg_path = root / "src" / "configs" / "scenario.yaml"
            raw_cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
            self.cfg = deepcopy(raw_cfg)
            # Nạp khoảng cách tham chiếu R01 nếu chưa có
            routes_path = root / "data" / "routes" / "manual_routes.json"
            if routes_path.exists():
                routes = doc_cac_tuyen(routes_path)
                ref_id = self.cfg["constraints"]["detour"]["reference_route_id"]
                ref_route = next((r for r in routes if r["route_id"] == ref_id), None)
                if ref_route is not None:
                    self.cfg["reference_distance_nm"] = tinh_khoang_cach_tuyen_nm(
                        ref_route["waypoints"]
                    )
        else:
            self.cfg = deepcopy(cfg) if cfg is not None else {}

        if ship is None and auto_load_resources:
            ship_path = root / "src" / "configs" / "ship.json"
            self.ship = json.loads(ship_path.read_text(encoding="utf-8"))
        else:
            self.ship = deepcopy(ship) if ship is not None else {}

        if land is None and auto_load_resources:
            shp_path = root / "data" / "land" / "ne_10m_land" / "ne_10m_land.shp"
            self.land = MatNaDatLien.doc_tu_shapefile(shp_path)
        else:
            self.land = land

        if weather is None and auto_load_resources:
            processed_dir = root / "data" / "processed"
            self.weather = KhoDuLieuThoiTiet(processed_dir)
            self._owns_weather = True
        else:
            self.weather = weather

        self.departure_utc = self.cfg.get("departure_utc", "2024-10-10T00:00:00Z")

    def close(self) -> None:
        if self._owns_weather and self.weather is not None and hasattr(self.weather, "close"):
            self.weather.close()
            self._owns_weather = False

    def __enter__(self) -> "RouteAdapter":
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.close()

    def get_physical_bounds_arrays(self) -> Tuple[List[float], List[float]]:
        """Trả về biên địa lý (lb, ub) độ dài D=2K theo thứ tự [lon_1, lat_1, ..., lon_K, lat_K]."""
        lb: List[float] = []
        ub: List[float] = []
        for _ in range(self.num_intermediate):
            lb.extend([self.bounds["lon_min"], self.bounds["lat_min"]])
            ub.extend([self.bounds["lon_max"], self.bounds["lat_max"]])
        return lb, ub

    def get_bounds_arrays(self) -> Tuple[List[float], List[float]]:
        """Trả về (lb, ub) cho optimizer: [-1, 1]^D nếu normalized_space=True, ngược lại là biên địa lý."""
        if self.normalized_space:
            return [-1.0] * self.vector_dim, [1.0] * self.vector_dim
        return self.get_physical_bounds_arrays()

    def normalize_vector(self, physical_vector: Sequence[float]) -> List[float]:
        """Ánh xạ tuyến tính vector địa lý [lb, ub] -> miền đối xứng [-1, 1]^D."""
        if len(physical_vector) != self.vector_dim:
            raise ValueError(
                f"Vector phải có đúng {self.vector_dim} phần tử (nhận được {len(physical_vector)})."
            )
        lb, ub = self.get_physical_bounds_arrays()
        return [
            2.0 * (float(x) - lo) / (hi - lo) - 1.0
            for x, lo, hi in zip(physical_vector, lb, ub)
        ]

    def denormalize_vector(self, norm_vector: Sequence[float]) -> List[float]:
        """Ánh xạ tuyến tính ngược vector chuẩn hóa [-1, 1]^D -> tọa độ địa lý [lb, ub]."""
        if len(norm_vector) != self.vector_dim:
            raise ValueError(
                f"Vector phải có đúng {self.vector_dim} phần tử (nhận được {len(norm_vector)})."
            )
        lb, ub = self.get_physical_bounds_arrays()
        return [
            lo + 0.5 * (float(z) + 1.0) * (hi - lo)
            for z, lo, hi in zip(norm_vector, lb, ub)
        ]

    def decode_vector(self, vector: Sequence[float]) -> List[List[float]]:
        """Giải mã vector 1D độ dài 2K thành K waypoint [[lon, lat], ...]."""
        if len(vector) != self.vector_dim:
            raise ValueError(
                f"Vector phải có đúng {self.vector_dim} phần tử (nhận được {len(vector)})."
            )
        raw_vals = [float(v) for v in vector]
        if not all(math.isfinite(v) for v in raw_vals):
            raise ValueError("Vector chứa giá trị không hữu hạn (NaN hoặc Inf).")
        phys_vals = self.denormalize_vector(raw_vals) if self.normalized_space else raw_vals
        waypoints: List[List[float]] = []
        for idx in range(self.num_intermediate):
            lon = phys_vals[2 * idx]
            lat = phys_vals[2 * idx + 1]
            waypoints.append([round(lon, 6), round(lat, 6)])
        return waypoints

    def validate_coordinates_and_order(
        self, waypoints: Sequence[Sequence[float]]
    ) -> Dict[str, Any]:
        """Kiểm tra chuẩn thứ tự [longitude, latitude], biên miền tìm kiếm và cảnh báo đảo trục."""
        out_of_bounds = []
        swapped_warnings = []

        for idx, pt in enumerate(waypoints):
            lon, lat = float(pt[0]), float(pt[1])
            # Phát hiện khả năng đảo ngược [lat, lon] tại vùng biển Việt Nam
            if 8.0 <= lon <= 24.0 and 100.0 <= lat <= 115.0:
                swapped_warnings.append(
                    {
                        "waypoint_index": idx,
                        "coord": [lon, lat],
                        "reason": "Tọa độ có dấu hiệu bị đảo ngược [lat, lon] thay vì chuẩn [lon, lat].",
                    }
                )
            if not (
                self.bounds["lon_min"] <= lon <= self.bounds["lon_max"]
                and self.bounds["lat_min"] <= lat <= self.bounds["lat_max"]
            ):
                out_of_bounds.append(
                    {
                        "waypoint_index": idx,
                        "coord": [lon, lat],
                        "bounds": self.bounds,
                    }
                )

        return {
            "valid_crs_order": len(swapped_warnings) == 0,
            "within_bounds": len(out_of_bounds) == 0,
            "swapped_warnings": swapped_warnings,
            "out_of_bounds": out_of_bounds,
        }

    def build_route(
        self,
        vector: Sequence[float],
        route_id: str = "CANDIDATE",
        name: str = "Optimizer candidate route",
    ) -> Tuple[Dict[str, Any], Dict[str, Any]]:
        """Thực hiện chuỗi: vector -> waypoints -> ghép cảng đi/đích -> kiểm tra tọa độ & thứ tự."""
        intermediate = self.decode_vector(vector)
        full_waypoints = [list(self.origin)] + intermediate + [list(self.destination)]
        coord_check = self.validate_coordinates_and_order(full_waypoints)
        route_dict = {
            "route_id": route_id,
            "name": name,
            "coordinate_order": ["longitude", "latitude"],
            "crs": "WGS84",
            "waypoints": full_waypoints,
        }
        return route_dict, coord_check

    @staticmethod
    def compute_wave_risk_index(eval_result: Dict[str, Any]) -> Dict[str, Any]:
        """Tính chỉ số rủi ro sóng vượt ngưỡng Hs > 2m từ danh sách vi phạm mềm."""
        soft_violations = eval_result.get("violations", {}).get("soft", [])
        wave_viols = [v for v in soft_violations if v.get("code") == "WAVE_HEIGHT_EXCEEDED"]
        if not wave_viols:
            return {
                "wave_exceedance_count": 0,
                "wave_risk_severity_sum": 0.0,
                "max_wave_hs_m": None,
            }
        max_hs = max(
            float(v.get("details", {}).get("wave_hs_m", 0.0)) for v in wave_viols
        )
        sev_sum = sum(float(v.get("normalized_severity", 0.0)) for v in wave_viols)
        return {
            "wave_exceedance_count": len(wave_viols),
            "wave_risk_severity_sum": round(sev_sum, 6),
            "max_wave_hs_m": round(max_hs, 4),
        }

    @staticmethod
    def compute_feasibility_first_fitness(eval_result: Dict[str, Any]) -> float:
        """Quy tắc feasibility-first:
        - Nghiệm khả thi: trả về fuel_t (càng nhỏ càng tốt).
        - Nghiệm không khả thi: trả về PENALTY_BASE + 1000 * hard_count + 100 * total_normalized_violation.
          Đảm bảo mọi nghiệm không khả thi luôn kém hơn mọi nghiệm khả thi, đồng thời vẫn phân biệt
          mức độ vi phạm để dẫn hướng tìm kiếm về miền hợp lệ.
        """
        feasible = bool(eval_result.get("feasible", False))
        fuel_t = eval_result.get("fuel_t")
        if feasible and fuel_t is not None and math.isfinite(float(fuel_t)):
            return round(float(fuel_t), 6)

        hard_count = int(eval_result.get("hard_violation_count", 1))
        if hard_count <= 0:
            hard_count = 1
        norm_viol = float(eval_result.get("total_normalized_violation", 1.0))
        return round(PENALTY_BASE + 1000.0 * hard_count + 100.0 * norm_viol, 6)

    def evaluate_vector(
        self,
        vector: Sequence[float],
        route_id: str = "CANDIDATE",
        name: str = "Optimizer candidate route",
        early_reject_land: bool = False,
    ) -> Dict[str, Any]:
        """Đánh giá đầy đủ một vector nghiệm qua Route Adapter & Evaluator đóng băng."""
        t0 = time.perf_counter()

        try:
            route_dict, coord_check = self.build_route(
                vector, route_id=route_id, name=name
            )
        except Exception as exc:
            elapsed = time.perf_counter() - t0
            err_viol = tao_vi_pham(
                "INPUT_INVALID",
                "hard",
                f"Vector đầu vào không hợp lệ: {exc}",
                {"error": str(exc)},
                1.0,
            )
            fake_res = {
                "route_id": route_id,
                "route_name": name,
                "feasible": False,
                "violations": {"hard": [err_viol], "soft": []},
                "hard_violation_count": 1,
                "soft_violation_count": 0,
                "total_normalized_violation": 1.0,
                "distance_nm": None,
                "duration_h": None,
                "fuel_t": None,
                "co2_t": None,
                "fitness": None,
            }
            return self._format_output(fake_res, {}, elapsed, early_rejected=False)

        # Kiểm tra Early Rejection (dành cho pha tối ưu Step 4.4 khi bật cờ)
        if early_reject_land:
            spacing_nm = float(self.cfg["route_sampling"]["maximum_spacing_nm"])
            geom_info = danh_gia_hinh_hoc_tuyen(route_dict, self.land, spacing_nm)
            if geom_info.get("crosses_land", False):
                elapsed = time.perf_counter() - t0
                viol_segs = geom_info.get("land_violating_segments", [])
                n_viol_segs = max(1, len(viol_segs))
                dist_nm = float(geom_info["distance_nm"])
                # Tạo mức phạt phân cấp theo số đoạn cắt đất và cự ly để tránh flat fitness plateau
                norm_viol = round(float(n_viol_segs) + 0.0001 * dist_nm, 6)
                land_viol = tao_vi_pham(
                    "LAND_CROSSING",
                    "hard",
                    "Tuyến cắt polygon đất liền (loại sớm tại bộ kiểm tra hình học).",
                    {
                        "segment_indices": viol_segs,
                        "violating_segment_count": n_viol_segs,
                        "distance_nm": round(dist_nm, 6),
                    },
                    1.0,
                )
                early_res = {
                    "route_id": route_id,
                    "route_name": name,
                    "feasible": False,
                    "violations": {"hard": [land_viol], "soft": []},
                    "hard_violation_count": n_viol_segs,
                    "soft_violation_count": 0,
                    "total_normalized_violation": norm_viol,
                    "distance_nm": round(dist_nm, 6),
                    "duration_h": None,
                    "fuel_t": None,
                    "co2_t": None,
                    "fitness": None,
                    "geometry": geom_info,
                }
                return self._format_output(
                    early_res, coord_check, elapsed, early_rejected=True, route_dict=route_dict
                )

        # Đánh giá thống nhất qua evaluate_route() đóng băng
        eval_result = evaluate_route(
            route=route_dict,
            departure_utc=self.departure_utc,
            ship=self.ship,
            weather=self.weather,
            land=self.land,
            cfg=self.cfg,
        )

        # Nếu tọa độ vượt bounding box của miền dữ liệu, đảm bảo ghi nhận rõ trong adapter_check
        if not coord_check["within_bounds"]:
            oob_viol = tao_vi_pham(
                "OUT_OF_DOMAIN_BOUNDS",
                "hard",
                "Một hoặc nhiều waypoint nằm ngoài bounding box kịch bản [105..111E, 9..22N].",
                {"out_of_bounds": coord_check["out_of_bounds"]},
                1.0,
            )
            eval_result["violations"]["hard"].append(oob_viol)
            eval_result["hard_violation_count"] += 1
            eval_result["total_normalized_violation"] = round(
                float(eval_result["total_normalized_violation"]) + 1.0, 6
            )
            eval_result["feasible"] = False

        if not coord_check["valid_crs_order"]:
            crs_viol = tao_vi_pham(
                "COORDINATE_ORDER_SUSPECTED_SWAP",
                "hard",
                "Phát hiện tọa độ có dấu hiệu đảo thứ tự [lat, lon] thay vì [lon, lat].",
                {"swapped_warnings": coord_check["swapped_warnings"]},
                1.0,
            )
            eval_result["violations"]["hard"].append(crs_viol)
            eval_result["hard_violation_count"] += 1
            eval_result["total_normalized_violation"] = round(
                float(eval_result["total_normalized_violation"]) + 1.0, 6
            )
            eval_result["feasible"] = False

        elapsed = time.perf_counter() - t0
        return self._format_output(
            eval_result, coord_check, elapsed, early_rejected=False, route_dict=route_dict
        )

    def _format_output(
        self,
        eval_result: Dict[str, Any],
        coord_check: Dict[str, Any],
        runtime_s: float,
        early_rejected: bool,
        route_dict: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        adapter_fitness = self.compute_feasibility_first_fitness(eval_result)
        wave_risk = self.compute_wave_risk_index(eval_result)
        hard_codes = [v.get("code") for v in eval_result.get("violations", {}).get("hard", [])]
        soft_codes = [v.get("code") for v in eval_result.get("violations", {}).get("soft", [])]

        return {
            "route_id": eval_result.get("route_id"),
            "route_name": eval_result.get("route_name"),
            "waypoints": route_dict["waypoints"] if route_dict else None,
            "feasible": bool(eval_result.get("feasible", False)),
            "adapter_fitness": adapter_fitness,
            "evaluator_fitness": eval_result.get("fitness"),
            "early_rejected": early_rejected,
            "coordinate_check": coord_check,
            "metrics": {
                "feasible": bool(eval_result.get("feasible", False)),
                "distance_nm": eval_result.get("distance_nm"),
                "fuel_t": eval_result.get("fuel_t"),
                "duration_h": eval_result.get("duration_h"),
                "co2_t": eval_result.get("co2_t"),
                "wave_risk_index": wave_risk,
                "runtime_s": round(runtime_s, 4),
            },
            "violations_summary": {
                "hard_violation_count": eval_result.get("hard_violation_count", 0),
                "soft_violation_count": eval_result.get("soft_violation_count", 0),
                "total_normalized_violation": eval_result.get(
                    "total_normalized_violation", 0.0
                ),
                "hard_codes": sorted(set(hard_codes)),
                "soft_codes": sorted(set(soft_codes)),
            },
            "raw_eval_result": eval_result,
        }
