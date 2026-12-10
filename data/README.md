# Data provenance and repository status

This directory contains only artifacts required by the revised Streamlit prototype. Files used only by the retired Random Forest runtime were intentionally removed.

| File | Size (bytes) | SHA-256 | Status |
|---|---:|---|---|
| `medan_graph.graphml` | 44,957,775 | `2b183c62dc3a594e56df99bfd25ae0a034af6ee3a398a92c5acddf521d136ead` | Runtime road graph; 42,686 nodes and 99,736 directed edges |
| `candidate_facilities_osm.json` | 38,243 | `0ae8e5a907e0c04ea642efcc2607e4ca0144878835d5aaac2d6ce10328a9786d` | 513 OSM-derived candidate destinations; not verified shelters |
| `sar_water_candidates_by_year.json` | 28,637 | `18a8bfbbb81754078a3fdf35f298004180acb1fab76a0e2e2cfb4623dd234850` | 458 inherited Sentinel-1-derived candidate coordinates across 2021–2025; not external flood ground truth |

## OpenStreetMap-derived files

The graph and candidate facilities were created from OpenStreetMap-based workflows. OpenStreetMap data is available under the Open Data Commons Open Database License (ODbL). Attribution is required.

Source and license information: https://www.openstreetmap.org/copyright

The repository's source-code licensing, if added later, must not be described in a way that overrides the license obligations attached to OSM-derived data.

## SAR-derived candidate samples

The SAR file is preserved because it is required to reproduce the current historical proximity experiment. The points come from the legacy notebook's Sentinel-1 GRD thresholding workflow. They are **not** labeled as verified flood observations in the revised project.

Sentinel-1 GRD source documentation: https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S1_GRD

## Removed artifacts

The audit package originally contained `flood_susceptibility_rf.pkl`, `node_risk.pkl`, `dem_coords.json`, and `gpm_coords.json`. They are not required by the revised runtime. The Random Forest and node-risk artifacts were removed because the original target construction/evaluation was not suitable for interpreting the output as validated flood risk. DEM/GPM samples were also removed from runtime data because they were only connected to that retired model path.

The legacy notebook remains under `notebooks/legacy/` to preserve the original experimental history.
