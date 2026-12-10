# MedanSafe: Historical Flood-Aware Routing Prototype for Medan

MedanSafe is a Streamlit prototype for comparing two routing objectives on the Medan road network: a distance-only A* baseline and an A* route whose edge cost is increased when road nodes are repeatedly close to historical Sentinel-1 SAR-derived candidate samples. The current version is intentionally conservative: it does **not** claim to detect current floods, identify official evacuation shelters, predict flood probability, or produce a validated "safest route".

The repository is a revision of an earlier experiment that combined Sentinel-1, SRTM, GPM, Random Forest, OSMnx, geocoding, and A*. The Random Forest output is no longer used by the application because the original target construction made the evaluation circular: some negative labels were created by an elevation rule, while elevation was also used as a model feature. The legacy notebook is retained under `notebooks/legacy/` with an explicit warning so the project history is not rewritten.

## What the current application actually computes

For each road-graph node, the app constructs a historical SAR-proximity index from the five year groups available in the project data. For node $i$,

$$
h_i=\frac{1}{T}\sum_{t=1}^{T}\mathbf{1}\left[d(i,S_t)\le r\right],
$$

where:

- $T$ is the number of available year groups, currently 5;
- $S_t$ is the set of SAR-derived candidate coordinates for year $t$;
- $r$ is a user-visible proximity radius (250, 500, or 750 m);
- $d(i,S_t)$ is the distance from node $i$ to the nearest candidate in $S_t$;
- $\mathbf{1}(\cdot)$ is 1 when the condition is true and 0 otherwise.

Thus $h_i=1$ means the node lies within the chosen radius of at least one supplied candidate sample in every available year group. It does **not** mean a 100% flood probability.

For an edge $e=(u,v)$, the historical exposure index is

$$
h_e=\frac{h_u+h_v}{2}.
$$

The distance-only baseline uses

$$
c_e=d_e,
$$

while the experimental weighted route uses

$$
c_e=d_e(1+\alpha h_e),
$$

where $d_e$ is the OpenStreetMap edge length in meters and $\alpha\ge0$ is a user-visible penalty-strength parameter. Setting $\alpha=0$ reproduces the distance-only objective. This multiplicative form keeps the cost dimension in meters and makes the trade-off explicit, but $\alpha$ is still a sensitivity parameter rather than a safety-calibrated coefficient.

A* is implemented with NetworkX. The heuristic is great-circle distance. Because the weighted cost is never smaller than edge length for $\alpha\ge0$, the straight-line distance heuristic remains a lower bound on the chosen routing cost under the assumptions of the stored graph. See the [NetworkX A* documentation](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.shortest_paths.astar.astar_path.html).

## Data present in this repository

The repository currently contains:

| File | Observed content | Role in current app | Important limitation |
|---|---:|---|---|
| `data/medan_graph.graphml` | 42,686 nodes; 99,736 directed edges | road network used by A* | OpenStreetMap snapshot, not guaranteed to match current road conditions |
| `data/candidate_facilities_osm.json` | 513 named coordinates | candidate destinations shown to the user | not verified as official shelters or active evacuation posts |
| `data/sar_water_candidates_by_year.json` | 458 coordinates across 2021–2025 | historical proximity index and map overlay | inherited from an earlier thresholding workflow and not externally validated as flood ground truth |

SAR sample counts in the supplied file are 74 (2021), 91 (2022), 78 (2023), 89 (2024), and 126 (2025). These counts describe the file contents only. They should not be interpreted as event counts, flood-area measurements, or independent observations of real-world inundation.

The road graph and candidate facilities are derived from OpenStreetMap. OpenStreetMap data is licensed under the ODbL and requires attribution; see the [OpenStreetMap copyright and license page](https://www.openstreetmap.org/copyright). OSMnx documents `graph_from_place` as returning a NetworkX `MultiDiGraph`; see the [OSMnx user reference](https://osmnx.readthedocs.io/en/stable/user-reference.html).

The historical SAR workflow used Google Earth Engine's `COPERNICUS/S1_GRD` collection. Earth Engine describes the collection as calibrated, ortho-corrected Sentinel-1 GRD scenes and notes that scenes can differ in resolution, polarization combinations, and acquisition parameters; homogeneous filtering is therefore important when mosaicking or comparing scenes. See the [Earth Engine Sentinel-1 GRD catalog](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S1_GRD).

The legacy experiment also used SRTM and GPM. Those sources are not used by the current runtime routing objective because the earlier ML target/evaluation design was not defensible. For reference, Earth Engine describes `USGS/SRTMGL1_003` as approximately 30 m elevation data and `NASA/GPM_L3/IMERG_MONTHLY_V07` as monthly precipitation with an approximately 11.1 km pixel size. See the [SRTM catalog](https://developers.google.com/earth-engine/datasets/catalog/USGS_SRTMGL1_003) and [GPM IMERG monthly catalog](https://developers.google.com/earth-engine/datasets/catalog/NASA_GPM_L3_IMERG_MONTHLY_V07).

## Why the original Random Forest was retired from the runtime

The legacy notebook created some non-flood labels from DEM points above 25 m, then trained a Random Forest using elevation, rainfall, and river-distance features. Elevation therefore contributed both to constructing part of the target and to predicting that target. A random 80/20 split then produced perfect reported metrics on the held-out subset.

That result is not sufficient evidence of real-world flood-prediction performance. The design can allow the model to learn the labeling rule rather than a generalizable flood process, and the random split does not address spatial dependence. Because the repository does not include an independent externally validated flood/non-flood reference set, the corrected application does not replace that model with another unvalidated model. It removes the model from operational use and exposes the historical-data heuristic directly.

This distinction is deliberate:

- **Legacy result:** what the original experiment produced.
- **Current recommendation:** do not use the legacy probability/"risk" output until a defensible label source and spatial/event-aware validation scheme exist.

## Routing corrections made in this revision

The revised implementation also changes several non-ML behaviors:

1. Historical SAR coordinates are no longer called "active flood zones" and are never presented as real-time conditions.
2. Candidate hospitals, clinics, schools, and government facilities are no longer called verified evacuation posts. They are labeled as OSM-derived candidate facilities.
3. The route begins at the actual snapped start node. The earlier BFS "safe-start" relocation, which effectively skipped the path from the original origin to a later node, is not used.
4. MultiDiGraph route metrics select the minimum-cost parallel edge consistently with the weighted objective instead of always reading edge key `0`.
5. Google Maps is opened only to the destination coordinate, not asked to recompute directions that could contradict MedanSafe's route objective.
6. Downloaded Folium HTML is described correctly: route geometry and markers are embedded, but the OpenStreetMap base tiles still require network access.
7. Map sampling is deterministic rather than changing randomly on every rerun.
8. Percentages shown for the exposure analysis refer to graph nodes, not administrative land area.

## What has not been validated

The following are still unresolved and materially limit interpretation:

- No external flood ground truth is included for validating the SAR-derived candidate points.
- The historical candidate samples were inherited from a fixed-threshold Sentinel-1 workflow. This repository does not establish that the threshold is optimal for Medan.
- The proximity radius $r$ and penalty strength $\alpha$ have not been calibrated against evacuation outcomes, road passability, flood depth, or expert assessments.
- The application has no live rainfall, river level, flood depth, road-closure, traffic, shelter-capacity, or incident feed.
- Candidate facilities are not verified as official shelters.
- The graph represents an OpenStreetMap snapshot and can become stale.
- Geocoding uses the public Nominatim service. Its public-server policy limits heavy use to an absolute maximum of one request per second and requires an identifying User-Agent plus attribution; see the [Nominatim Usage Policy](https://operations.osmfoundation.org/policies/nominatim/).

Therefore the project should be described as a **historical routing prototype**, not an operational evacuation system.

## Application structure

```text
medansafe-flood-aware-routing/
├── Beranda.py
├── pages/
│   ├── 1_Cari_Rute_Historis.py
│   ├── 2_Peta_Paparan_Historis.py
│   ├── 3_Persiapan_Banjir.py
│   ├── 4_Cara_Pakai.py
│   ├── 5_Hubungi_Bantuan.py
│   └── 6_Tentang.py
├── utils/
│   ├── components.py
│   ├── geocoding.py
│   ├── map_builder.py
│   └── routing.py
├── data/
│   ├── README.md
│   ├── medan_graph.graphml
│   ├── candidate_facilities_osm.json
│   └── sar_water_candidates_by_year.json
├── notebooks/
│   ├── 01_historical_exposure_routing.ipynb
│   └── legacy/
│       └── legacy_original_experiment.ipynb
├── tests/
│   └── test_routing.py
├── .streamlit/
│   └── config.toml
├── .gitignore
├── requirements.txt
├── requirements-research.txt
└── README.md
```

No virtual environment, editor temporary files, Claude scratch files, secrets, cached Python files, or generated HTML maps should be committed.

## Running the application

Python 3.11 or newer is recommended for a fresh environment.

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
streamlit run Beranda.py
```

The repository includes the GraphML artifact so the Streamlit app can be demonstrated without rebuilding the Medan road network from OpenStreetMap on every run.

`requirements.txt` uses compatibility ranges rather than claiming an exact lockfile, because the original working virtual environment was not included in the audit package. If exact environment reproduction is required, create and verify a clean environment first, then generate a lockfile from that tested environment.

## Legacy notebook

`notebooks/legacy/legacy_original_experiment.ipynb` is retained to document the earlier project history. A warning cell is inserted at the top and the personal Google Earth Engine project identifier is replaced with a placeholder. Its Random Forest metrics and original "risk" claims are not used by the revised application.

`notebooks/01_historical_exposure_routing.ipynb` documents the current historical-index formulation against the repository data and reproduces basic data counts without requiring Google Earth Engine.

## Emergency information used in the UI

The application links directly to official sources rather than hard-coding unsupported local claims:

- [Komdigi Call Center 112](https://layanan112.komdigi.go.id/tentang)
- [Basarnas contact / 115](https://basarnas.go.id/p/hubungi-kami)
- [Kementerian Kesehatan PSC 119](https://kemkes.go.id/id/layanan/psc-119)
- [BNPB contact / Pusdalops 117](https://www.bnpb.go.id/kontak)

Numbers and service arrangements can change, so the source links should be checked again before deployment or public promotion.
