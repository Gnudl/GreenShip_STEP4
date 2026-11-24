# -*- coding: utf-8 -*-
"""
GreenShip STEP 4 - Frozen Evaluator Module
Tag: evaluator-frozen-v1
Phụ trách: Nguyễn Trần Như Nguyệt, Đặng Long Ngũ
"""

import sys
from pathlib import Path

_module_dir = Path(__file__).resolve().parent
if str(_module_dir) not in sys.path:
    sys.path.insert(0, str(_module_dir))

from route_geometry import (
    MatNaDatLien,
    doc_cac_tuyen,
    tinh_khoang_cach_trac_dia_nm,
    tinh_khoang_cach_tuyen_nm,
    chia_diem_tren_doan,
    danh_gia_hinh_hoc_tuyen,
)
from weather import (
    KhoDuLieuThoiTiet,
    doi_sang_thoi_diem_utc,
    dinh_dang_utc,
)
from constraints import (
    kiem_tra_rang_buoc,
    tao_vi_pham,
)
from evaluator import (
    evaluate_route,
    doc_tham_so_tau,
    check_arrival_coverage,
    tinh_nhien_lieu_tan,
    tinh_co2_tan,
    tinh_dong_chay_doc_tuyen_kn,
    goi_tra_cuu_thoi_tiet,
    tao_vi_pham_dau_vao,
)

__all__ = [
    "MatNaDatLien",
    "doc_cac_tuyen",
    "tinh_khoang_cach_trac_dia_nm",
    "tinh_khoang_cach_tuyen_nm",
    "chia_diem_tren_doan",
    "danh_gia_hinh_hoc_tuyen",
    "KhoDuLieuThoiTiet",
    "doi_sang_thoi_diem_utc",
    "dinh_dang_utc",
    "kiem_tra_rang_buoc",
    "tao_vi_pham",
    "evaluate_route",
    "doc_tham_so_tau",
    "check_arrival_coverage",
    "tinh_nhien_lieu_tan",
    "tinh_co2_tan",
    "tinh_dong_chay_doc_tuyen_kn",
    "goi_tra_cuu_thoi_tiet",
    "tao_vi_pham_dau_vao",
]
