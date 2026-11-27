# STEP 4.7 — BẢN NHÁP ABSTRACT TIẾNG ANH (v1 — Chuẩn 1 trang)

- **Tiêu đề:** A Hybrid Crayfish–RIME Optimization Approach for Weather-Aware Green Ship Routing
- **Tác giả (dự kiến):** Dang Long Ngu¹, Nguyen Tran Nhu Nguyet¹, Nguyen Phuong Thuy¹, Nguyen Hai Yen¹*
- **Đơn vị:** ¹Ho Chi Minh City University of Industry and Trade (HUIT), Ho Chi Minh City, Vietnam

## Abstract

Reducing fuel consumption and greenhouse emissions is a central priority in green ship routing, yet the shortest geographic path rarely minimizes energy use when ocean currents and sea states vary along a voyage. Although metaheuristic optimization supports weather-aware routing, the Crayfish Optimization Algorithm (COA) and RIME remain lightly examined on real marine datasets under reproducible constraints. This paper investigates whether a hybrid COA–RIME optimizer can generate lower-fuel coastal routes than standalone baselines. Using a Hai Phong–Cai Mep case study, we integrate Natural Earth coastlines, Copernicus ocean currents, and ERA5 wave data into a waypoint-based evaluator with hard land-avoidance and soft wave-risk constraints under a simplified constant-power ship model. Search bounds are normalized symmetrically to reduce boundary clipping, and COA, RIME, and hybrid COA–RIME are benchmarked across five informed and two random seeds under equal evaluation budgets. Preliminary informed-initialization results show that all three methods consistently locate feasible routes, with hybrid COA–RIME reaching the lowest mean estimated fuel consumption at 58.98 t versus 60.24 t for COA, 61.34 t for RIME, and 59.55 t for the reference route by exploiting favorable currents. However, random initialization rarely finds feasible paths, and mild waves prevent testing severe-weather avoidance. Therefore, these exploratory findings indicate useful corridor refinement, though conclusions remain bounded by small sample size, seeded initialization, single-departure historical data, and a simplified vessel model unsuitable for operational navigation.

**Keywords:** Crayfish Optimization Algorithm, Green ship routing, Metaheuristic optimization, RIME, Weather-aware routing.
