# Data-Center-Planner
A heuristic data-center rack-layout planning prototype for exploring power, space, and resource constraints. 


---

## AI-maintained project notes (secondary — 2026-11-13)

This section supplements the maintainer-autho## Engineering validation status — 2026-12-16

- This is a planning heuristic, not an engineering certification or site-suitability assessment.
- The inspected optimizer uses a hard-coded 80 kW slot threshold while the planner exposes configurable power capacity; those values can disagree.
- The optimizer uses global randomness without an injected seed, so runs are not reproducible by configuration.
- Input validation and boundary tests remain incomplete.
- Do not use generated layouts as deployment approval without validated facility data, calibrated constraints, reproducible runs, and independent engineering review.

ural constraints in a data hall
- Comparing alternative rack layouts under resource limits

---

## Repository navigation

[Alphabetical file index](FILE_INDEX.md)
