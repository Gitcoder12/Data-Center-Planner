# AI Infrastructure Scale — 2026 Reference

**Snapshot date:** 2026-12-07  
**Purpose:** Reference data for data-center capacity planning, scenario analysis, and infrastructure research.  
**Status:** Research reference, not a live inventory or engineering design standard.

This document separates measured/estimated site capacity, annual electricity forecasts, and long-range investment scenarios. Do not combine these into one "AI power" number.

## 1. Largest tracked AI data centers

Epoch AI's AI data-center dataset was updated **2026-12-02**. It covers 101 sites and reports 16.3 GW of combined IT power. The five largest sites in its current-power ranking are:

| Facility | Operator / associated organization as listed | Current IT power |
|---|---|---:|
| Colossus 2 | SpaceXAI | 1,246 MW |
| Anthropic–Amazon New Carlisle | Amazon | 1,037 MW |
| OpenAI Stargate Abilene | Oracle | 824 MW |
| Meta Prometheus | Meta | 676 MW |
| Microsoft Fairwater Atlanta | Microsoft | 636 MW |

**Important:** These are estimates of **IT power capacity**, not necessarily measured average electricity consumption or total utility/facility demand. Ownership, operator, tenant and primary user can differ; the table uses the dataset's labels rather than asserting a simple ownership relationship.

Epoch estimates that the 101 tracked sites' 16.3 GW of IT capacity corresponds to approximately **21.2 GW of total facility capacity**, using a 20–50% overhead range for cooling and other infrastructure. It also notes that average consumption is typically 60–80% of capacity because of idle time and maintenance. Treat these as dataset-level estimates, not a universal PUE or a site-specific design factor.

Source: [Epoch AI — AI data centers](https://epoch.ai/data/ai-data-centers) (updated 2026-12-02; includes methodology, downloadable data and site directory).

## 2. Global data-center electricity outlook

Gartner's June 2026 forecast estimates:

| Measure | 2025 | 2026 estimate | 2027 forecast |
|---|---:|---:|---:|
| Total data-center electricity | 447 TWh | 565 TWh | 702 TWh |
| Conventional-server electricity | 193 TWh | 195 TWh | 200 TWh |
| AI-optimized-server electricity | 95 TWh | 175 TWh | 258 TWh |
| Cooling and other infrastructure | 159 TWh | 195 TWh | 243 TWh |

Gartner estimates 2026 total data-center power demand at **132 GW**, up from 104 GW in 2025, and forecasts 290 GW by 2030. It expects AI-optimized server electricity use to exceed conventional-server use in 2027.

**Scope warning:** 565 TWh is the forecast for all data centers, not AI alone. The 175 TWh figure is AI-optimized server electricity, not total AI-facility electricity; cooling and other infrastructure are a separate category in Gartner's table. The 132 GW figure is global data-center power demand, not an AI-only hardware footprint.

Source: [Gartner — Data Center Electricity Consumption to Grow 26% in 2026](https://www.gartner.com/en/newsroom/press-releases/2026-06-10-gartner-says-data-center-electricity-demand-to-grow-26-percent-in-2026) (2026-06-10).

## 3. Long-range capital expenditure outlook

PwC's Global Data Centre Outlook, produced with Oxford Economics, gives a central scenario of **US$31.6 trillion** in cumulative global data-center capital expenditure through 2050, across 46 countries and territories. Its scenario range is approximately US$22 trillion to US$50 trillion.

The report estimates annual data-center capex of roughly US$800 billion in 2026, US$1.1 trillion in 2030 and US$1.8 trillion in 2050. It projects ICT equipment's share of total capex to rise from 70% in 2026 to 93% in 2050, partly because servers, GPUs, storage and networking equipment need periodic refreshes.

**Scope warning:** This is a modeled data-center capex outlook, not committed investment, not AI-only spend, and not a forecast of power capacity. The 2050 figures are scenarios, not observed outcomes.

Source: [PwC — Where $31.6 trillion of capex flows in the era-defining AI build-out](https://www.pwc.com/gx/en/1/services/consulting/technology/data-centre-outlook.html) (2026-09-02).

## 4. How the planner should use these figures

These references are useful for setting scenario envelopes and asking better engineering questions. They must not be treated as default design constants.

1. **Keep IT load and facility load separate.** Model compute/IT demand first, then add explicit power-delivery, cooling and auxiliary assumptions. Where possible, use site-specific PUE and measured operating data.
2. **Distinguish capacity from consumption.** MW is a rate/capacity measure; MWh and TWh describe energy over time. A site rated at 1 GW does not continuously consume 1 GW.
3. **Represent uncertainty.** Store low/base/high cases, source dates, confidence and whether a value is observed, estimated, announced or forecast.
4. **Model utilization.** Installed capacity, available capacity, peak draw and average draw are different quantities. Include utilization and maintenance assumptions explicitly.
5. **Treat grid access as a constraint.** Evaluate available utility capacity, interconnection timeline, redundancy, power quality and local grid constraints independently of rack layout.
6. **Model cooling as a coupled system.** Cooling overhead depends on climate, technology, water strategy, heat rejection, redundancy and workload. Do not use a universal fixed overhead for detailed design.
7. **Track equipment refresh.** Long-term capex scenarios should account for server/GPU replacement cycles, not just building construction.

The existing planner is a heuristic layout and constraint-planning tool. This research reference does **not** certify a site, establish a grid interconnection, or replace electrical, mechanical, structural, fire-safety, water, environmental or regulatory engineering.

## 5. Complete supplied 2026 data inventory — retained, not yet validated

The following is the full set of additional figures supplied for this project. They are retained as a **user-supplied research snapshot**, not silently discarded. Unless a primary source and matching definition are recorded, use `evidence_type=user_supplied`, `validation_status=unverified`. These values must not drive site approval, facility sizing or map heatmaps as if they were confirmed measurements.

### Project pipeline and aggregate footprint

| Supplied claim | Supplied value | Current handling |
|---|---:|---|
| Tracked AI data centers | 101 sites | Cross-check against Epoch AI dataset; source-backed count is retained above |
| Tracked AI-site IT power | 16.3 GW | Cross-check against Epoch AI dataset; source-backed estimate is retained above |
| Tracked sites' facility power | ~21.2 GW | Dataset-derived facility-capacity estimate; do not equate with measured draw |
| Global AI data-center pipeline | 866 projects / 64 countries | Retain as unverified aggregate; require project-level source records |
| Planned pipeline capacity | 270.4 GW | Retain as unverified; define IT vs facility vs grid capacity |
| Announced investment | US$2.25 trillion | Retain as unverified; define committed vs announced and AI-only vs all data centers |
| Global AI hardware estate peak capacity | ~132 GW | Retain as supplied claim only; scope conflicts with Gartner's 132 GW all-data-center demand estimate and must be resolved |
| Nuclear-reactor equivalence | ~130 reactors | Derived analogy; requires stated reactor output assumption and must not be treated as a physical count |

### Individual facilities — supplied labels and values

| Supplied facility label | Supplied owner / associated parties | Supplied IT power |
|---|---|---:|
| Colossus 2 | xAI | 1,246 MW |
| New Carlisle | Anthropic / Amazon | 1,037 MW |
| Stargate Abilene | OpenAI / Oracle | 824 MW |
| Prometheus | Meta | 676 MW |
| Fairwater Atlanta | Microsoft | 636 MW |

These supplied role labels are preserved for reconciliation. Operator, owner, tenant, developer, site host and primary customer are not interchangeable. Compare them against the Epoch AI record and primary company announcements before publishing an ownership field. Do not create a facility pin until a source-backed location and coordinate precision are available.

### Energy and growth claims

| Supplied claim | Supplied value | Current handling |
|---|---:|---|
| Global data-center electricity in 2026 | 565 TWh (+26%) | Gartner's all-data-center forecast is retained in Section 2 |
| AI-optimized server electricity in 2026 | 175 TWh (+84%) | Gartner's AI-server forecast is retained in Section 2 |
| AI servers exceed conventional servers | By 2027 | Gartner forecast retained in Section 2 |
| Five facilities exceed 1 GW total facility power | During 2026 | Unverified; clarify whether IT or total facility power and whether operational or planned |

### Rack, module and construction economics

| Supplied claim | Supplied value | Current handling |
|---|---:|---|
| AI rack density | 80–120 kW/rack | Unverified range; technology and cooling configuration required |
| Traditional rack density | ~10 kW/rack | Unverified comparison baseline; define market and date |
| New AI data-center construction cost | US$15–20 million/MW | Unverified; define geography, scope, land, grid, cooling and equipment inclusions |
| Traditional data-center cost | ~US$10 million/MW | Unverified comparison baseline; same scope required |
| 4,096-GPU super-pod power | 2.8–5.5 MW | Unverified; workload, GPU model, networking and cooling boundary required |
| 4,096-GPU super-pod footprint | 4,000–6,000 sq ft | Unverified; define IT floor vs support space and layout |

### Long-range capex claims

| Supplied claim | Supplied value | Current handling |
|---|---:|---|
| Global AI buildout capex through 2050 | US$31.6 trillion | PwC central data-center capex scenario retained in Section 3; not AI-only |
| ICT equipment share of capex | 70% rising to 93% by 2050 | Supplied interpretation; reconcile against exact PwC report definitions and years |

### Mapping implications

Aggregate totals such as 270.4 GW and US$2.25 trillion cannot be plotted as individual facility markers. To map the pipeline, the underlying 866 project records are needed with at least project name, country, city/region, coordinates or a declared location precision, status, capacity basis, source URL and announcement date. Until then, show aggregate pipeline values in a dashboard with an explicit **unverified / aggregate** label, not as a geographic heatmap.

Do not turn the reactor-equivalence analogy into a map layer. It is explanatory context, not a geospatial asset dataset.

## 6. Data provenance checklist

Every future imported or manually entered infrastructure record should carry:

- `source_name` and `source_url`
- `published_at` and `retrieved_at`
- `geography` and `facility_or_market_scope`
- `metric`, `value`, and `unit`
- `power_basis`: IT, facility, grid demand, or unknown
- `status`: operational, under construction, announced, proposed, or forecast
- `evidence_type`: measured, reported, estimated, modeled, or user-supplied
- `confidence` and `notes`

Prefer the original downloadable dataset over manually transcribed tables. Preserve source snapshots and never overwrite observed data with synthetic scenarios.
