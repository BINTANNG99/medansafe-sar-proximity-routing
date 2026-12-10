import math
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

import networkx as nx
import numpy as np
from scipy.spatial import cKDTree

EARTH_RADIUS_M = 6_371_000.0


def haversine_coord(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Great-circle distance in meters between two WGS84 coordinate pairs."""
    p = math.pi / 180.0
    dlat = (lat2 - lat1) * p
    dlon = (lon2 - lon1) * p
    a = (
        math.sin(dlat / 2.0) ** 2
        + math.cos(lat1 * p) * math.cos(lat2 * p) * math.sin(dlon / 2.0) ** 2
    )
    return 2.0 * EARTH_RADIUS_M * math.asin(math.sqrt(a))


def haversine_nodes(u, v, G: nx.MultiDiGraph) -> float:
    return haversine_coord(
        float(G.nodes[u]["y"]),
        float(G.nodes[u]["x"]),
        float(G.nodes[v]["y"]),
        float(G.nodes[v]["x"]),
    )


def _local_xy(lat: float, lon: float, lat0: float) -> Tuple[float, float]:
    """Approximate local planar coordinates in meters around Medan."""
    x = float(lon) * 111_320.0 * math.cos(math.radians(lat0))
    y = float(lat) * 110_540.0
    return x, y


def build_node_spatial_index(G: nx.MultiDiGraph):
    """Build a meter-based cKDTree over graph nodes for repeated proximity queries."""
    node_ids = list(G.nodes())
    lat0 = float(np.mean([float(G.nodes[n]["y"]) for n in node_ids]))
    coords = np.array(
        [_local_xy(G.nodes[n]["y"], G.nodes[n]["x"], lat0) for n in node_ids],
        dtype=float,
    )
    return cKDTree(coords), np.array(node_ids, dtype=object), lat0


def historical_exposure_index(
    G: nx.MultiDiGraph,
    sar_candidates_by_year: Mapping[str, Sequence[Sequence[float]]],
    radius_m: float = 500.0,
    node_tree: Optional[cKDTree] = None,
    node_ids: Optional[np.ndarray] = None,
    lat0: Optional[float] = None,
) -> Dict[object, float]:
    """
    Compute an interpretable historical SAR-proximity index for each graph node.

    For T available years, a node receives one hit for year t when at least one
    SAR-derived water/flood candidate lies within ``radius_m``. The final index is

        h_i = (1 / T) * sum_t I(distance(i, S_t) <= radius_m)

    This is NOT a flood probability and NOT a real-time hazard estimate. It only
    summarizes proximity to the supplied historical SAR-derived candidate samples.
    """
    if radius_m <= 0:
        raise ValueError("radius_m must be positive")
    if not sar_candidates_by_year:
        return {node: 0.0 for node in G.nodes()}

    if node_tree is None or node_ids is None or lat0 is None:
        node_tree, node_ids, lat0 = build_node_spatial_index(G)

    hits = np.zeros(len(node_ids), dtype=np.int16)
    years = list(sar_candidates_by_year.keys())

    for year in years:
        covered_indices = set()
        for lat, lon in sar_candidates_by_year[year]:
            xy = _local_xy(lat, lon, lat0)
            covered_indices.update(node_tree.query_ball_point(xy, radius_m))
        if covered_indices:
            hits[list(covered_indices)] += 1

    scores = hits.astype(float) / float(len(years))
    return {node_ids[i]: float(scores[i]) for i in range(len(node_ids))}


def apply_exposure_weights(
    G: nx.MultiDiGraph,
    node_exposure: Mapping[object, float],
    penalty_strength: float = 1.0,
    weight_attr: str = "route_cost",
) -> nx.MultiDiGraph:
    """
    Attach a dimensionally consistent heuristic routing cost to every edge.

        c_e = d_e * (1 + alpha * h_e)
        h_e = (h_u + h_v) / 2

    where d_e is the OSM edge length in meters, alpha >= 0 is a user-visible
    sensitivity parameter, and h_e is the historical SAR-proximity index.
    ``alpha = 0`` reduces exactly to distance-only routing.
    """
    if penalty_strength < 0:
        raise ValueError("penalty_strength must be non-negative")

    for u, v, k, data in G.edges(keys=True, data=True):
        hu = float(node_exposure.get(u, 0.0))
        hv = float(node_exposure.get(v, 0.0))
        h_edge = (hu + hv) / 2.0
        length_m = float(data.get("length", 0.0) or 0.0)
        data["historical_exposure"] = h_edge
        data[weight_attr] = length_m * (1.0 + penalty_strength * h_edge)
    return G


def _selected_parallel_edge(
    G: nx.MultiDiGraph,
    u,
    v,
    weight_attr: str = "route_cost",
):
    """Return the parallel edge whose weight is the minimum for a node pair."""
    edges = G.get_edge_data(u, v)
    if not edges:
        raise KeyError(f"No edge between {u!r} and {v!r}")

    def edge_weight(item):
        _, data = item
        if weight_attr in data:
            return float(data[weight_attr])
        return float(data.get("length", 0.0) or 0.0)

    key, data = min(edges.items(), key=edge_weight)
    return key, data


def path_metrics(
    G: nx.MultiDiGraph,
    path: Sequence,
    node_exposure: Optional[Mapping[object, float]] = None,
    weight_attr: str = "route_cost",
) -> Dict[str, float]:
    """Calculate metrics using the same parallel edge choice as weighted routing."""
    if len(path) < 2:
        return {
            "distance_m": 0.0,
            "weighted_cost_m": 0.0,
            "mean_node_exposure": float(node_exposure.get(path[0], 0.0))
            if path and node_exposure
            else 0.0,
            "max_node_exposure": float(node_exposure.get(path[0], 0.0))
            if path and node_exposure
            else 0.0,
        }

    distance_m = 0.0
    weighted_cost_m = 0.0
    for u, v in zip(path[:-1], path[1:]):
        _, edge = _selected_parallel_edge(G, u, v, weight_attr=weight_attr)
        distance_m += float(edge.get("length", 0.0) or 0.0)
        weighted_cost_m += float(edge.get(weight_attr, edge.get("length", 0.0)) or 0.0)

    node_scores = (
        [float(node_exposure.get(node, 0.0)) for node in path]
        if node_exposure
        else [0.0]
    )
    return {
        "distance_m": distance_m,
        "weighted_cost_m": weighted_cost_m,
        "mean_node_exposure": float(np.mean(node_scores)),
        "max_node_exposure": float(np.max(node_scores)),
    }


def astar_route(
    G: nx.MultiDiGraph,
    start_node,
    goal_node,
    node_exposure: Mapping[object, float],
    penalty_strength: float = 1.0,
    weight_attr: str = "route_cost",
):
    """Run A* and return both node path and metrics for the selected objective."""
    apply_exposure_weights(
        G,
        node_exposure=node_exposure,
        penalty_strength=penalty_strength,
        weight_attr=weight_attr,
    )
    try:
        path = nx.astar_path(
            G,
            source=start_node,
            target=goal_node,
            heuristic=lambda u, v: haversine_nodes(u, v, G),
            weight=weight_attr,
        )
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return None

    metrics = path_metrics(G, path, node_exposure=node_exposure, weight_attr=weight_attr)
    return {"path": path, **metrics}


def nearest_candidate_facilities(
    G: nx.MultiDiGraph,
    start_node,
    facilities: Mapping[str, Sequence[float]],
    limit: int = 10,
) -> List[Dict[str, object]]:
    """Rank candidate facilities by straight-line distance for selection convenience."""
    lat = float(G.nodes[start_node]["y"])
    lon = float(G.nodes[start_node]["x"])
    ranked = []
    for name, coords in facilities.items():
        flat, flon = float(coords[0]), float(coords[1])
        ranked.append(
            {
                "name": name,
                "coords": (flat, flon),
                "straight_line_m": haversine_coord(lat, lon, flat, flon),
            }
        )
    ranked.sort(key=lambda item: item["straight_line_m"])
    return ranked[: max(1, int(limit))]
