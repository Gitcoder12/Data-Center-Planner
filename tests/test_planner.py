"""Input-validation and score-bound tests for the site/rack rule engine."""

import math
import unittest

from planner import DataCenterAreaPlanner, DataCenterRackPlanner


class DataCenterAreaPlannerTests(unittest.TestCase):
    def setUp(self):
        self.planner = DataCenterAreaPlanner()
        self.valid_area = {
            "flood_risk": 0.1,
            "power_reliability": 0.9,
            "avg_temp_c": 30.0,
            "land_cost_millions": 20.0,
        }

    def test_safe_area_passes_without_critical_flags(self):
        is_safe, score, reasons = self.planner.evaluate_area(self.valid_area)
        self.assertTrue(is_safe)
        self.assertEqual(score, 100)
        self.assertEqual(reasons, [])

    def test_hot_area_warns_without_marking_site_unsafe(self):
        area = {**self.valid_area, "avg_temp_c": 40.0}
        is_safe, score, reasons = self.planner.evaluate_area(area)
        self.assertTrue(is_safe)
        self.assertEqual(score, 85)
        self.assertTrue(any("WARNING" in reason for reason in reasons))

    def test_risk_and_reliability_failures_mark_area_unsafe(self):
        area = {**self.valid_area, "flood_risk": 0.5, "power_reliability": 0.5}
        is_safe, score, reasons = self.planner.evaluate_area(area)
        self.assertFalse(is_safe)
        self.assertEqual(score, 10)
        self.assertEqual(len(reasons), 2)

    def test_score_is_clamped_to_documented_range(self):
        area = {
            "flood_risk": 1.0,
            "power_reliability": 0.0,
            "avg_temp_c": 50.0,
            "land_cost_millions": 10.0,
        }
        _, score, _ = self.planner.evaluate_area(area)
        self.assertEqual(score, 0)

    def test_rejects_missing_area_fields(self):
        with self.assertRaisesRegex(ValueError, "missing required fields"):
            self.planner.evaluate_area({"flood_risk": 0.1})

    def test_rejects_non_finite_and_non_numeric_area_fields(self):
        for value in (float("nan"), float("inf"), "warm", True):
            with self.subTest(value=value):
                area = {**self.valid_area, "avg_temp_c": value}
                with self.assertRaisesRegex(ValueError, "avg_temp_c"):
                    self.planner.evaluate_area(area)

    def test_rejects_out_of_range_probability_inputs(self):
        for field, value in (("flood_risk", -0.1), ("flood_risk", 1.1),
                             ("power_reliability", -0.1), ("power_reliability", 1.1)):
            with self.subTest(field=field, value=value):
                area = {**self.valid_area, field: value}
                with self.assertRaisesRegex(ValueError, "between 0 and 1"):
                    self.planner.evaluate_area(area)

    def test_rejects_negative_land_cost(self):
        area = {**self.valid_area, "land_cost_millions": -1.0}
        with self.assertRaisesRegex(ValueError, "non-negative"):
            self.planner.evaluate_area(area)

    def test_rejects_invalid_threshold_configuration(self):
        for kwargs in (
            {"min_power_reliability": -0.1},
            {"min_power_reliability": 1.1},
            {"max_flood_risk": -0.1},
            {"max_flood_risk": 1.1},
            {"max_temp_c": float("nan")},
        ):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    DataCenterAreaPlanner(**kwargs)


class DataCenterRackPlannerTests(unittest.TestCase):
    def setUp(self):
        self.planner = DataCenterRackPlanner()
        self.valid_rack = {
            "ambient_temp_c": 22.0,
            "weight_kg": 900.0,
            "power_draw_kw": 60.0,
        }

    def test_valid_rack_passes(self):
        is_safe, reasons = self.planner.evaluate_rack(self.valid_rack)
        self.assertTrue(is_safe)
        self.assertEqual(reasons, [])

    def test_over_limit_rack_is_rejected(self):
        rack = {**self.valid_rack, "power_draw_kw": 90.0}
        is_safe, reasons = self.planner.evaluate_rack(rack)
        self.assertFalse(is_safe)
        self.assertTrue(any("Power capacity exceeded" in reason for reason in reasons))

    def test_rejects_missing_rack_fields(self):
        with self.assertRaisesRegex(ValueError, "missing required fields"):
            self.planner.evaluate_rack({"weight_kg": 100})

    def test_rejects_non_finite_or_non_numeric_rack_fields(self):
        for field, value in (
            ("ambient_temp_c", float("-inf")),
            ("weight_kg", float("nan")),
            ("power_draw_kw", "high"),
            ("power_draw_kw", True),
        ):
            with self.subTest(field=field, value=value):
                rack = {**self.valid_rack, field: value}
                with self.assertRaisesRegex(ValueError, field):
                    self.planner.evaluate_rack(rack)

    def test_rejects_negative_weight_and_power(self):
        for field in ("weight_kg", "power_draw_kw"):
            with self.subTest(field=field):
                rack = {**self.valid_rack, field: -1.0}
                with self.assertRaisesRegex(ValueError, "non-negative"):
                    self.planner.evaluate_rack(rack)

    def test_rejects_non_positive_rack_limits(self):
        for kwargs in (
            {"max_weight_kg": 0},
            {"max_weight_kg": -1},
            {"power_capacity_kw": 0},
            {"power_capacity_kw": -1},
            {"thermal_limit_c": float("nan")},
        ):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    DataCenterRackPlanner(**kwargs)


if __name__ == "__main__":
    unittest.main()
