"""Rule-based pre-screening for data-center sites and server racks."""

import math
from typing import Any


def _finite_number(value: Any, field: str) -> float:
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
    ):
        raise ValueError(f"{field} must be a finite numeric value")
    return float(value)


class DataCenterAreaPlanner:
    def __init__(
        self,
        max_temp_c: float = 35.0,
        min_power_reliability: float = 0.8,
        max_flood_risk: float = 0.2,
    ):
        self.max_temp_c = _finite_number(max_temp_c, "max_temp_c")
        self.min_power_reliability = _finite_number(
            min_power_reliability, "min_power_reliability"
        )
        self.max_flood_risk = _finite_number(max_flood_risk, "max_flood_risk")

        if not 0.0 <= self.min_power_reliability <= 1.0:
            raise ValueError("min_power_reliability must be between 0 and 1")
        if not 0.0 <= self.max_flood_risk <= 1.0:
            raise ValueError("max_flood_risk must be between 0 and 1")

    def evaluate_area(self, area_data: dict[str, Any]):
        if not isinstance(area_data, dict):
            raise ValueError("area_data must be an object")

        required = ("flood_risk", "power_reliability", "avg_temp_c", "land_cost_millions")
        missing = [field for field in required if field not in area_data]
        if missing:
            raise ValueError(f"area_data missing required fields: {', '.join(missing)}")

        flood_risk = _finite_number(area_data["flood_risk"], "flood_risk")
        power_reliability = _finite_number(
            area_data["power_reliability"], "power_reliability"
        )
        avg_temp_c = _finite_number(area_data["avg_temp_c"], "avg_temp_c")
        land_cost = _finite_number(area_data["land_cost_millions"], "land_cost_millions")

        if not 0.0 <= flood_risk <= 1.0:
            raise ValueError("flood_risk must be between 0 and 1")
        if not 0.0 <= power_reliability <= 1.0:
            raise ValueError("power_reliability must be between 0 and 1")
        if land_cost < 0:
            raise ValueError("land_cost_millions must be non-negative")

        reasons = []
        is_safe = True
        score = 100

        if flood_risk > self.max_flood_risk:
            is_safe = False
            reasons.append(
                f"CRITICAL: Flood risk too high ({flood_risk * 100}%)"
            )
            score -= 50

        if power_reliability < self.min_power_reliability:
            is_safe = False
            reasons.append(
                f"CRITICAL: Power grid unreliable ({power_reliability * 100}%)"
            )
            score -= 40

        if avg_temp_c > self.max_temp_c:
            reasons.append(
                f"WARNING: High ambient temperature ({avg_temp_c}C)."
            )
            score -= 15

        if land_cost < 10.0:
            reasons.append(f"BONUS: Cheap land (${land_cost}M).")
            score += 10

        # Keep the published score within the documented 0–110 display range.
        score = max(0, min(110, score))
        return is_safe, score, reasons


class DataCenterRackPlanner:
    def __init__(
        self,
        thermal_limit_c: float = 25.0,
        max_weight_kg: float = 1200.0,
        power_capacity_kw: float = 80.0,
    ):
        self.thermal_limit_c = _finite_number(thermal_limit_c, "thermal_limit_c")
        self.max_weight_kg = _finite_number(max_weight_kg, "max_weight_kg")
        self.power_capacity_kw = _finite_number(power_capacity_kw, "power_capacity_kw")

        if self.max_weight_kg <= 0:
            raise ValueError("max_weight_kg must be greater than zero")
        if self.power_capacity_kw <= 0:
            raise ValueError("power_capacity_kw must be greater than zero")

    def evaluate_rack(self, rack_data: dict[str, Any]):
        if not isinstance(rack_data, dict):
            raise ValueError("rack_data must be an object")

        required = ("ambient_temp_c", "weight_kg", "power_draw_kw")
        missing = [field for field in required if field not in rack_data]
        if missing:
            raise ValueError(f"rack_data missing required fields: {', '.join(missing)}")

        ambient_temp = _finite_number(rack_data["ambient_temp_c"], "ambient_temp_c")
        weight = _finite_number(rack_data["weight_kg"], "weight_kg")
        power_draw = _finite_number(rack_data["power_draw_kw"], "power_draw_kw")

        if weight < 0:
            raise ValueError("weight_kg must be non-negative")
        if power_draw < 0:
            raise ValueError("power_draw_kw must be non-negative")

        reasons = []
        is_safe = True

        if ambient_temp > self.thermal_limit_c:
            is_safe = False
            reasons.append(
                f"Thermal limit exceeded: {ambient_temp}C > {self.thermal_limit_c}C"
            )

        if weight > self.max_weight_kg:
            is_safe = False
            reasons.append(
                f"Structural limit exceeded: {weight}kg > {self.max_weight_kg}kg"
            )

        if power_draw > self.power_capacity_kw:
            is_safe = False
            reasons.append(
                f"Power capacity exceeded: {power_draw}kW > {self.power_capacity_kw}kW"
            )

        return is_safe, reasons
