"""Reproducible rack-placement genetic optimizer with configured power limits."""

from __future__ import annotations

import logging
import math
import random
from typing import Any

logger = logging.getLogger("Planner.Genetic")


class RackOptimizer:
    """Optimize rack-to-slot assignments under a shared power-capacity limit."""

    def __init__(
        self,
        racks: list[dict[str, Any]],
        max_slots: int,
        population_size: int = 50,
        generations: int = 20,
        power_capacity_kw: float = 80.0,
        seed: int = 42,
        feasibility_search_limit: int = 100_000,
    ) -> None:
        if not isinstance(racks, list) or not racks:
            raise ValueError("racks must be a non-empty list")
        if isinstance(max_slots, bool) or not isinstance(max_slots, int) or max_slots < 1:
            raise ValueError("max_slots must be a positive integer")
        if (
            isinstance(population_size, bool)
            or not isinstance(population_size, int)
            or population_size < 2
        ):
            raise ValueError("population_size must be at least 2")
        if isinstance(generations, bool) or not isinstance(generations, int) or generations < 1:
            raise ValueError("generations must be a positive integer")
        if (
            isinstance(power_capacity_kw, bool)
            or not isinstance(power_capacity_kw, (int, float))
            or not math.isfinite(power_capacity_kw)
            or power_capacity_kw <= 0
        ):
            raise ValueError("power_capacity_kw must be a positive finite number")
        if isinstance(seed, bool) or not isinstance(seed, int):
            raise ValueError("seed must be an integer")

        if (
            isinstance(feasibility_search_limit, bool)
            or not isinstance(feasibility_search_limit, int)
            or feasibility_search_limit < 1
        ):
            raise ValueError("feasibility_search_limit must be a positive integer")

        normalized = []
        for index, rack in enumerate(racks):
            if not isinstance(rack, dict):
                raise ValueError(f"rack {index} must be an object")
            power = rack.get("power_draw_kw")
            if (
                isinstance(power, bool)
                or not isinstance(power, (int, float))
                or not math.isfinite(power)
                or power < 0
            ):
                raise ValueError(f"rack {index} power_draw_kw must be finite and non-negative")
            normalized.append(dict(rack))

        self.racks = normalized
        self.max_slots = max_slots
        self.pop_size = population_size
        self.generations = generations
        self.power_capacity_kw = float(power_capacity_kw)
        self.feasibility_search_limit = feasibility_search_limit
        self.rng = random.Random(seed)

    def _generate_chromosome(self) -> list[int]:
        """Return one slot index per rack."""
        return [self.rng.randrange(self.max_slots) for _ in self.racks]

    def _slot_power(self, chromosome: list[int]) -> list[float]:
        """Calculate aggregate rack power per slot."""
        if len(chromosome) != len(self.racks):
            raise ValueError("chromosome length must match rack count")
        if any(
            isinstance(slot, bool) or not isinstance(slot, int) or not 0 <= slot < self.max_slots
            for slot in chromosome
        ):
            raise ValueError("chromosome contains an invalid slot index")

        slot_power = [0.0] * self.max_slots
        for rack, slot in zip(self.racks, chromosome):
            slot_power[slot] += float(rack["power_draw_kw"])
        return slot_power

    def _is_feasible(self, chromosome: list[int]) -> bool:
        """Return whether every slot stays within the configured power cap."""
        tolerance = 1e-9
        return all(
            power <= self.power_capacity_kw + tolerance
            for power in self._slot_power(chromosome)
        )

    def _find_feasible_assignment(self) -> list[int]:
        """Find a valid bin-packing assignment or report that none exists."""
        total_power = sum(float(rack["power_draw_kw"]) for rack in self.racks)
        aggregate_capacity = self.max_slots * self.power_capacity_kw
        if total_power > aggregate_capacity + 1e-9:
            raise ValueError(
                f"Rack power demand ({total_power:.3f} kW) exceeds total slot "
                f"capacity ({aggregate_capacity:.3f} kW)."
            )

        ordered_racks = sorted(
            enumerate(self.racks),
            key=lambda item: (-float(item[1]["power_draw_kw"]), item[0]),
        )
        slot_power = [0.0] * self.max_slots
        assignment = [-1] * len(self.racks)
        failed_states: set[tuple[int, tuple[float, ...]]] = set()
        search_nodes = 0

        def place(position: int) -> bool:
            nonlocal search_nodes
            search_nodes += 1
            if search_nodes > self.feasibility_search_limit:
                raise RuntimeError(
                    "Feasibility search reached its configured node limit "
                    f"({self.feasibility_search_limit}); no conclusion about "
                    "layout feasibility was reached."
                )

            if position == len(ordered_racks):
                return True

            state = (
                position,
                tuple(sorted(round(self.power_capacity_kw - load, 9) for load in slot_power)),
            )
            if state in failed_states:
                return False

            original_index, rack = ordered_racks[position]
            rack_power = float(rack["power_draw_kw"])
            tried_loads: set[float] = set()

            for slot_index, current_load in enumerate(slot_power):
                if current_load in tried_loads:
                    continue
                tried_loads.add(current_load)

                next_load = current_load + rack_power
                if next_load > self.power_capacity_kw + 1e-9:
                    continue

                slot_power[slot_index] = next_load
                assignment[original_index] = slot_index
                if place(position + 1):
                    return True
                slot_power[slot_index] = current_load
                assignment[original_index] = -1

            failed_states.add(state)
            return False

        if not place(0):
            raise ValueError(
                "No feasible rack-to-slot assignment exists for the configured "
                f"{self.max_slots} slots at {self.power_capacity_kw:.3f} kW each."
            )
        return assignment

    def _fitness(self, chromosome: list[int]) -> float:
        """Penalize overloads and prefer balanced utilization across slots."""
        if len(chromosome) != len(self.racks):
            raise ValueError("chromosome length must match rack count")
        if any(
            isinstance(slot, bool) or not isinstance(slot, int) or not 0 <= slot < self.max_slots
            for slot in chromosome
        ):
            raise ValueError("chromosome contains an invalid slot index")

        slot_power = self._slot_power(chromosome)

        utilization_penalty = sum(
            (power / self.power_capacity_kw) ** 2 for power in slot_power
        )
        overload_penalty = sum(
            1000.0 + 100.0 * (power - self.power_capacity_kw) / self.power_capacity_kw
            for power in slot_power
            if power > self.power_capacity_kw
        )
        return -(utilization_penalty + overload_penalty)

    def run(self) -> list[int]:
        """Return the best feasible assignment; identical seeds reproduce the plan."""
        logger.info("Running genetic optimizer for rack placement...")
        feasible_seed = self._find_feasible_assignment()
        population = [feasible_seed]

        # Seed the search only with feasible candidates. If random assignments
        # are rare, repeated feasible seeds are safer than admitting overloads.
        attempts = 0
        max_attempts = self.pop_size * 100
        while len(population) < self.pop_size and attempts < max_attempts:
            candidate = self._generate_chromosome()
            if self._is_feasible(candidate):
                population.append(candidate)
            attempts += 1
        while len(population) < self.pop_size:
            population.append(feasible_seed.copy())

        survivor_count = max(2, int(self.pop_size * 0.2))
        for _ in range(self.generations):
            population.sort(key=self._fitness, reverse=True)
            survivors = population[:survivor_count]
            next_generation = list(survivors)
            while len(next_generation) < self.pop_size:
                parent = self.rng.choice(survivors)
                child = parent.copy()
                mutation_index = self.rng.randrange(len(child))
                child[mutation_index] = self.rng.randrange(self.max_slots)
                next_generation.append(child if self._is_feasible(child) else parent.copy())
            population = next_generation

        population = [candidate for candidate in population if self._is_feasible(candidate)]
        if not population:
            # The initial feasible seed is always retained in the population,
            # so this guard documents and protects the run contract.
            raise RuntimeError("Optimizer lost all feasible rack assignments.")

        population.sort(key=self._fitness, reverse=True)
        best = population[0]
        logger.info("Optimization complete. Best feasible fitness: %.4f", self._fitness(best))
        return best
