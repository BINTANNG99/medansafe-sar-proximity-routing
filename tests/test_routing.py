import networkx as nx

from utils.routing import (
    apply_exposure_weights,
    astar_route,
    path_metrics,
)


def build_parallel_graph():
    G = nx.MultiDiGraph()
    G.add_node("A", x=98.0, y=3.0)
    G.add_node("B", x=98.001, y=3.0)
    G.add_node("C", x=98.002, y=3.0)

    # Two parallel A->B edges: key 0 is longer, key 1 is shorter.
    G.add_edge("A", "B", key=0, length=300.0)
    G.add_edge("A", "B", key=1, length=100.0)
    G.add_edge("B", "C", key=0, length=100.0)
    G.add_edge("A", "C", key=0, length=500.0)
    return G


def test_multidigraph_metrics_use_minimum_weight_parallel_edge():
    G = build_parallel_graph()
    exposure = {"A": 0.0, "B": 0.0, "C": 0.0}
    apply_exposure_weights(G, exposure, penalty_strength=0.0)
    metrics = path_metrics(G, ["A", "B", "C"], exposure)
    assert metrics["distance_m"] == 200.0


def test_alpha_zero_reduces_to_distance_only_route():
    G = build_parallel_graph()
    exposure = {"A": 1.0, "B": 1.0, "C": 0.0}
    result = astar_route(G, "A", "C", exposure, penalty_strength=0.0)
    assert result is not None
    assert result["distance_m"] == 200.0


def test_positive_penalty_can_change_objective_without_changing_units():
    G = build_parallel_graph()
    exposure = {"A": 1.0, "B": 1.0, "C": 0.0}
    result = astar_route(G, "A", "C", exposure, penalty_strength=3.0)
    assert result is not None
    assert result["weighted_cost_m"] >= result["distance_m"]
