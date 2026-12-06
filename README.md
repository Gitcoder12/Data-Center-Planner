# Data Center Planner

A Python-based data-center layout planner for exploring rack placement under power, thermal, structural and resource constraints. It is intended as an engineering decision-support tool: it helps compare layouts and expose constraint violations, but it is **not** a substitute for detailed facility engineering or regulatory approval.

## What it is for

- Explore rack and server placement within configured capacity limits.
- Compare alternative layouts against planner constraints.
- Reason about power and thermal envelopes as explicit planning inputs.
- Use reproducible, source-attributed infrastructure assumptions in planning scenarios.

The optimizer and planner are heuristic software. A result marked feasible by the code is only feasible under the inputs and checks implemented in that version; it is not a safety certification or proof that a real site can support the deployment.

## Project areas

| Area | Purpose |
|---|---|
| Rack planning | Model rack placement and configured capacity constraints |
| Optimization | Explore candidate layouts using heuristic optimization |
| Infrastructure research | Keep dated, sourced reference data for AI/data-center scale |
| Validation and audit | Record assumptions, constraints, limitations and verification status |

See the source tree and tests for the exact implemented behavior. Roadmap ideas and research references should not be interpreted as shipped functionality.

## 2026 AI infrastructure reference

The project now includes a sourced reference snapshot covering large AI data-center sites, global electricity forecasts and long-range capex scenarios.

**Selected figures (different scopes; do not add them together):**

- **101 tracked AI data-center sites** and **16.3 GW of estimated IT power** in Epoch AI's dataset, updated 2026-12-02.
- The same dataset estimates approximately **21.2 GW of total facility capacity** for those sites after cooling and other infrastructure overhead.
- Gartner forecasts **565 TWh** of electricity use across all data centers in 2026; its estimate for AI-optimized servers is **175 TWh**.
- PwC's central scenario projects **US$31.6 trillion** in cumulative global data-center capex through 2050.

These numbers have different definitions and scopes: tracked AI-site capacity, all-data-center electricity, AI-server electricity and modeled global capex. The detailed notes explain the distinctions, sources and caveats.

**Read:** [AI Infrastructure Scale — 2026](docs/AI_INFRASTRUCTURE_2026.md). The complete supplied figure set is retained with explicit validation labels, including values not yet independently verified.

## Global map integration

The next planned direction is a geospatial infrastructure map: global facility and project footprints, cloud regions, grid and power context, fibre/connectivity, climate, hazards and candidate-site screening. The architecture proposal recommends GeoJSON as the portable data format and MapLibre GL JS as the first map renderer, with provider-neutral data and explicit source/coordinate precision. This is a design plan, not an implemented map feature.

**Read:** [Geospatial Map Integration Plan](docs/MAP_INTEGRATION_PLAN.md)

## Data integrity rules

- Preserve original engineering inputs. Never silently replace real records with fabricated or synthetic examples.
- Label synthetic scenarios and fixtures clearly.
- Store units, source URL, publication/retrieval dates, geography, status and evidence type with imported data.
- Distinguish IT power from total facility power, capacity from consumption, and announced projects from operational facilities.
- Keep measured, estimated, modeled, forecast and user-supplied values distinguishable.
- Verify technical claims and test results against the exact commit before relying on them.

## Important limitations

A planning result is only as reliable as its inputs and implemented constraints. Historical static review identified areas requiring careful verification, including optimizer/planner power-limit consistency, seeded reproducibility and validation of optimizer inputs. These findings were recorded in the November 2026 engineering handover and should be checked against the current source before assuming they remain unresolved or have been fixed.

The planner does not independently establish:
- Utility interconnection availability or delivery dates.
- Site-specific PUE, cooling performance or water availability.
- Structural, fire, electrical or mechanical code compliance.
- Environmental permits, community consent or regulatory approval.
- Real-world operational safety of a facility.

Use qualified electrical, mechanical, structural, fire-safety and regulatory professionals for real deployments.

## Repository navigation

- [AI infrastructure 2026 reference](docs/AI_INFRASTRUCTURE_2026.md)
- [Alphabetical file index](FILE_INDEX.md)
- [Model audit router](MODEL_AUDIT_ROUTER.md)

## Verification status

Documentation and reference-data changes should not be confused with a fresh test run. Check the latest CI status and run the repository's documented test suite on the target commit before release or operational use.
