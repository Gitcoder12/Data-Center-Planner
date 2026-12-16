# Data-Center-Planner
A heuristic data-center rack-layout planning prototype for exploring power, space, and resource constraints. 


---

## AI-maintained project notes (secondary — 2026-11-13)

This section supplements the maintainer-autho## Engineering validation status — 2026-12-16

- This is a planning heuristic, not an engineering certification or site-suitability assessment.
- The rack optimizer now uses the configured `power_capacity_kw` and an injected seeded random generator; the current test suite covers reproducibility, capacity-sensitive fitness, slot assignment, and invalid inputs.
- The area/rack scoring layer still uses simple thresholds and is not calibrated against real facility measurements.
- Facility schema validation, thermal/structural boundary coverage, and real-site validation remain incomplete.
- Do not use generated layouts as deployment approval without validated facility data, calibrated constraints, reproducible runs, and independent engineering review.

ural constraints in a data hall
- Comparing alternative rack layouts under resource limits

---

## Repository navigation

[Alphabetical file index](FILE_INDEX.md)
