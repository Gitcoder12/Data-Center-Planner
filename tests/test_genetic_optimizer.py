"""Regression tests for reproducible rack placement optimization."""

from __future__ import annotations

import unittest

from genetic_optimizer import RackOptimizer


class RackOptimizerTests(unittest.TestCase):
    def setUp(self):
        self.racks = [
            {"id": "A", "power_draw_kw": 35.0},
            {"id": "B", "power_draw_kw": 30.0},
            {"id": "C", "power_draw_kw": 25.0},
            {"id": "D", "power_draw_kw": 20.0},
        ]

    def test_same_seed_reproduces_same_plan(self):
        first = RackOptimizer(self.racks, 3, seed=19).run()
        second = RackOptimizer(self.racks, 3, seed=19).run()
        self.assertEqual(first, second)

    def test_different_power_capacity_changes_fitness_baseline(self):
        plan = [0, 0, 1, 1]
        low_capacity = RackOptimizer(self.racks, 2, power_capacity_kw=40.0)
        high_capacity = RackOptimizer(self.racks, 2, power_capacity_kw=100.0)
        self.assertLess(low_capacity._fitness(plan), high_capacity._fitness(plan))

    def test_plan_has_one_valid_slot_per_rack(self):
        optimizer = RackOptimizer(self.racks, 2, seed=7)
        plan = optimizer.run()
        self.assertEqual(len(plan), len(self.racks))
        self.assertTrue(all(0 <= slot < 2 for slot in plan))

    def test_rejects_empty_racks_and_invalid_slots(self):
        with self.assertRaises(ValueError):
            RackOptimizer([], 2)
        with self.assertRaises(ValueError):
            RackOptimizer(self.racks, 0)

    def test_rejects_invalid_power_value(self):
        with self.assertRaises(ValueError):
            RackOptimizer([{"power_draw_kw": float("nan")}], 2)

    def test_run_never_returns_overloaded_slot_assignments(self):
        optimizer = RackOptimizer(
            self.racks,
            2,
            power_capacity_kw=60.0,
            seed=13,
        )
        plan = optimizer.run()
        slot_totals = [0.0, 0.0]
        for rack, slot in zip(self.racks, plan):
            slot_totals[slot] += rack["power_draw_kw"]

        self.assertTrue(all(total <= 60.0 + 1e-9 for total in slot_totals))

    def test_run_rejects_total_power_above_aggregate_capacity(self):
        racks = [
            {"id": "A", "power_draw_kw": 50.0},
            {"id": "B", "power_draw_kw": 50.0},
            {"id": "C", "power_draw_kw": 50.0},
        ]
        optimizer = RackOptimizer(racks, 2, power_capacity_kw=70.0)
        with self.assertRaisesRegex(ValueError, "exceeds total slot capacity"):
            optimizer.run()

    def test_run_rejects_bin_packing_infeasibility_even_when_total_fits(self):
        racks = [
            {"id": "A", "power_draw_kw": 50.0},
            {"id": "B", "power_draw_kw": 50.0},
            {"id": "C", "power_draw_kw": 50.0},
        ]
        optimizer = RackOptimizer(racks, 2, power_capacity_kw=80.0)
        with self.assertRaisesRegex(ValueError, "No feasible rack-to-slot assignment"):
            optimizer.run()

    def test_feasibility_search_budget_stops_pathological_search(self):
        optimizer = RackOptimizer(
            [{"id": "A", "power_draw_kw": 10.0}],
            1,
            power_capacity_kw=20.0,
            feasibility_search_limit=1,
        )
        with self.assertRaisesRegex(RuntimeError, "node limit"):
            optimizer.run()

    def test_feasibility_search_budget_must_be_positive_integer(self):
        for value in (0, -1, True, 1.5):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "feasibility_search_limit"):
                    RackOptimizer(self.racks, 2, feasibility_search_limit=value)


if __name__ == "__main__":
    unittest.main()
