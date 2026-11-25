"""Module Adapter cho phép chuyển đổi vector nghiệm tối ưu hóa sang lộ trình tàu biển."""

from .route_adapter import (
    BOUNDS_DEFAULT,
    DESTINATION_DEFAULT,
    NUM_INTERMEDIATE_WAYPOINTS,
    ORIGIN_DEFAULT,
    PENALTY_BASE,
    RouteAdapter,
)

__all__ = [
    "RouteAdapter",
    "NUM_INTERMEDIATE_WAYPOINTS",
    "ORIGIN_DEFAULT",
    "DESTINATION_DEFAULT",
    "BOUNDS_DEFAULT",
    "PENALTY_BASE",
]
