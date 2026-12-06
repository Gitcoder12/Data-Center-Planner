# Geospatial Map Integration Plan

**Status:** Architecture proposal; no map UI or provider integration is implemented by this document.  
**Goal:** Turn Data-Center-Planner into a global infrastructure intelligence and site-screening tool while preserving evidence quality and location precision.

## 1. Recommended foundation

Use **GeoJSON as the canonical interchange format** and keep the map renderer replaceable. For a first web map, prefer **MapLibre GL JS** with a separately selected basemap/tile provider. This avoids coupling the planner's engineering data model to one commercial map vendor and supports GeoJSON, vector tiles, interactive layers and feature styling.

- Map renderer: [MapLibre GL JS](https://maplibre.org/maplibre-gl-js/docs/)
- Canonical spatial format: [GeoJSON](https://www.rfc-editor.org/rfc/rfc7946)
- Optional commercial alternatives: [Mapbox GL JS](https://docs.mapbox.com/mapbox-gl-js/api/) or [Google Maps JavaScript API Data Layer](https://developers.google.com/maps/documentation/javascript/datalayer)
- Existing repository context: `docs/REGION_AND_SITE_PLANNING.md` already documents city/region-level cloud footprints in India and warns against implying exact building locations.

MapLibre is the recommended renderer, not a commitment to a specific tile host. Basemap licensing, attribution, usage limits, service reliability, offline requirements and costs must be reviewed before deployment. Do not treat public demo tiles or the public OpenStreetMap tile endpoint as a production tile service.

## 2. Map layers

Build the map as independently switchable layers. Never merge unrelated entities into one generic "data center" marker.

| Layer | Features | Geometry precision | Initial use |
|---|---|---|---|
| AI data-center sites | Named tracked facilities and reported capacity | Exact site only when source provides verified coordinates; otherwise approximate/region | Global infrastructure footprint |
| Cloud regions | AWS, Azure, Google Cloud region footprints | City/region centroid or polygon | Cloud availability context |
| Availability zones / local zones | Provider-published zone locations | Only published granularity | Regional resilience context |
| Announced projects | Proposed, announced, under-construction projects | City/region or site, according to evidence | Pipeline map |
| Power infrastructure | Substations, transmission lines, generation, interconnect points | Source-dependent; often restricted or incomplete | Grid feasibility |
| Fibre and connectivity | Carrier routes, landing stations, IXPs, network hubs | Publicly verified route/point only | Connectivity and latency |
| Climate and cooling | Temperature, wet-bulb, humidity, water stress, heat | Raster grids or regional polygons | Cooling suitability |
| Hazards | Flood, cyclone, seismic, wildfire and other hazards | Authoritative raster/polygon | Risk screening |
| Land and planning | Land-use, zoning, protected areas, slope, elevation | Parcel or regional polygon | Site constraints |
| Existing planner sites | User-entered candidate sites | User coordinate / drawn polygon | Compare candidate locations |

## 3. Data model: preserve facts and uncertainty

Every mapped feature should have a stable ID and a provenance record. Suggested fields:

- `feature_id`, `feature_type`, `name`, `operator`, `owner`, `tenant` (keep these roles separate).
- `geometry`, `coordinate_precision`, `location_method`, `location_confidence`.
- `status`: operational, under_construction, announced, proposed, retired, unknown.
- `metric_name`, `metric_value`, `unit`, `power_basis` (IT, facility, grid, unknown), `time_basis` (instantaneous, peak, average, annual energy, forecast horizon).
- `evidence_type`: measured, official_report, third_party_estimate, modeled_forecast, user_supplied, synthetic.
- `source_name`, `source_url`, `published_at`, `retrieved_at`, `valid_from`, `valid_to`.
- `confidence`, `uncertainty_low`, `uncertainty_high`, `notes`.

A feature can have multiple metrics and multiple sources. Do not overwrite a prior observation when a new forecast arrives; append a dated observation. Missing values remain null/unknown, never zero.

## 4. Location precision rules

1. Never geocode a facility name to an exact-looking coordinate and present it as a verified facility location.
2. Store the source's actual precision: building, parcel, campus, city, region, country, or unknown.
3. For city/region-level cloud footprints, use an explicitly labeled approximate marker or region polygon. The current India region inventory is not a list of individual data-center buildings.
4. If a location is approximate, visually distinguish it (for example, hollow/halo marker) and show its precision in the detail panel.
5. Do not infer a facility location from a company headquarters, customer office, city name, or a search-result pin.
6. Respect sensitive infrastructure restrictions and source terms. Do not expose non-public grid, fibre, security or facility data.

## 5. Map interactions

- Global overview with clustering and density/choropleth modes.
- Filters for status, operator, country, source quality, power basis, capacity range and date.
- Layer controls for sites, cloud regions, projects, power, connectivity, climate, hazards and land.
- Click a feature to open a detail panel showing values, units, source, retrieval date, precision and uncertainty.
- Time slider for project status and forecast snapshots.
- Compare up to several candidate regions side by side.
- Draw an area of interest and run a transparent site-screening report.
- Export filtered results and map geometry as GeoJSON/CSV with provenance.
- Map legends must disclose whether displayed values are IT capacity, facility capacity, grid demand or annual energy.

## 6. Site suitability: map first, engineering checks second

A map can identify candidates; it cannot declare a site safe or buildable. Candidate scoring should use separate criteria with explicit missing-data penalties and sensitivity analysis:

- Power availability, grid connection, redundancy, tariff and delivery timeline.
- Cooling climate, wet-bulb conditions, water availability and water stress.
- Fibre diversity, latency, carrier options and route concentration.
- Flood, seismic, cyclone, wildfire, heat and other hazards.
- Land use, zoning, slope, protected areas, access and permitting.
- Workforce, operations, supply chain, local regulations and community impacts.

Display the component scores and evidence coverage. Never let a single opaque score conceal missing or low-confidence inputs. Require qualified local engineering and regulatory review before any real site decision.

## 7. Suggested implementation sequence

**Phase 0 — data readiness**
- Normalize the existing India cloud-region JSON.
- Create a versioned site/project dataset and a provenance schema.
- Import only records with explicit evidence and coordinate precision.
- Keep user-supplied estimates in a separate unverified collection.

**Phase 1 — map proof of concept**
- Add a small web map using MapLibre GL JS.
- Load GeoJSON for the existing India cloud regions and a small sample of verified global sites.
- Implement popups/detail panels, layer toggles, filters, attribution and precision styling.
- Test missing coordinates, duplicate sites, approximate locations and invalid geometry.

**Phase 2 — global data ingestion**
- Import source datasets with source snapshots and update dates.
- Add deduplication, entity resolution and change history.
- Add climate, hazard, grid and connectivity datasets only when licensing and spatial coverage are clear.

**Phase 3 — planning workflows**
- Add region comparison, candidate-area drawing and suitability reports.
- Connect map selections to the existing rack/layout planner only after site-level inputs and units are validated.
- Add export and reproducible scenario snapshots.

**Phase 4 — scale**
- For large global datasets, move from large monolithic GeoJSON to vector tiles or a spatial database. Keep the canonical source records and provenance outside the rendered tiles.
- Add role-based access, audit logs, caching, data freshness monitoring and production tile hosting.

## 8. Acceptance criteria for the first map release

- The existing India cloud-region entries render at city/region precision and are not mislabeled as facility buildings.
- Each feature has a stable ID, source, status, coordinate precision and last-updated timestamp.
- IT power and facility power are separate fields and separate visual encodings.
- Unknown coordinates do not get fabricated.
- Filters and layer toggles work without changing underlying source records.
- Clicking a feature shows provenance, units, uncertainty and location precision.
- GeoJSON export round-trips without dropping source metadata.
- Attribution and provider terms are visible and respected.
- Tests cover invalid geometry, missing fields, duplicates, approximate locations and unit/scope confusion.

## 9. References

- [MapLibre GL JS documentation](https://maplibre.org/maplibre-gl-js/docs/) — interactive vector maps and GeoJSON sources.
- [MapLibre GeoJSON source API](https://maplibre.org/maplibre-gl-js/docs/API/classes/GeoJSONSource/) — GeoJSON source behavior.
- [Mapbox GL JS API](https://docs.mapbox.com/mapbox-gl-js/api/) — alternative hosted mapping ecosystem.
- [Google Maps Data Layer](https://developers.google.com/maps/documentation/javascript/datalayer) — GeoJSON rendering and feature styling.
- [RFC 7946 GeoJSON](https://www.rfc-editor.org/rfc/rfc7946) — geographic data interchange standard.
- [Existing India region and site planning notes](REGION_AND_SITE_PLANNING.md) — current provider-region inventory and precision rules.
