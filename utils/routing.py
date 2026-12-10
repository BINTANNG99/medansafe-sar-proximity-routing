import math
import numpy as np
import networkx as nx
from scipy.spatial import cKDTree


def haversine(u, v, G):
    lat1 = math.radians(G.nodes[u]['y'])
    lon1 = math.radians(G.nodes[u]['x'])
    lat2 = math.radians(G.nodes[v]['y'])
    lon2 = math.radians(G.nodes[v]['x'])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    return 2 * 6371000 * math.asin(math.sqrt(a))


def haversine_coord(lat1, lon1, lat2, lon2):
    r = 6371000
    p = math.pi / 180
    a = (math.sin((lat2-lat1)*p/2)**2 +
         math.cos(lat1*p) * math.cos(lat2*p) *
         math.sin((lon2-lon1)*p/2)**2)
    return 2 * r * math.asin(math.sqrt(a))


def build_node_index(G):
    """
    Bangun cKDTree dari semua node graph — dipanggil sekali, di-cache.
    Return: (tree, node_ids_array)
    """
    node_ids = list(G.nodes())
    coords = np.array([[G.nodes[n]['y'], G.nodes[n]['x']] for n in node_ids])
    tree = cKDTree(coords)
    return tree, np.array(node_ids)


def get_flooded_edges(G, flood_coords, radius_meter=500,
                      node_tree=None, node_ids=None):
    """
    Versi cepat: pakai cKDTree untuk radius query O(n log n).
    Sebelumnya O(n_flood * n_nodes) = sangat lambat untuk 42K node.

    Jika node_tree dan node_ids sudah di-cache dari luar, pakai itu.
    Kalau tidak, build di sini (lebih lambat karena tidak di-cache).
    """
    if node_tree is None or node_ids is None:
        node_tree, node_ids = build_node_index(G)

    # radius_meter ke derajat (approx): 1 derajat ~ 111km
    radius_deg = radius_meter / 111000

    flooded_nodes = set()
    for lat, lon in flood_coords:
        indices = node_tree.query_ball_point([lat, lon], radius_deg)
        for idx in indices:
            flooded_nodes.add(int(node_ids[idx]))

    flooded_edges = set()
    for u, v, k in G.edges(keys=True):
        if u in flooded_nodes and v in flooded_nodes:
            flooded_edges.add((u, v))
            flooded_edges.add((v, u))

    return flooded_edges, flooded_nodes


def find_safe_node(G, start_node, flooded_nodes, blocked_edges):
    if start_node not in flooded_nodes:
        return start_node
    visited = set()
    queue = [start_node]
    while queue:
        current = queue.pop(0)
        if current in visited:
            continue
        visited.add(current)
        edges_out = [
            (u, v) for u, v in G.out_edges(current)
            if (u, v) not in blocked_edges and v not in flooded_nodes
        ]
        if len(edges_out) > 0 and current != start_node:
            return current
        for _, neighbor in G.out_edges(current):
            if neighbor not in visited:
                queue.append(neighbor)
    return None


def astar_weighted(G, start_node, goal_node, blocked_edges=None):
    """
    Versi optimasi: tidak copy graph.
    Pakai view subgraph dengan filter edge — jauh lebih hemat memori.
    """
    if blocked_edges is None:
        blocked_edges = set()

    if not blocked_edges:
        # Tidak ada edge yang diblok — pakai graph langsung
        G_used = G
    else:
        # Filter edge yang diblok via subgraph view (tidak copy)
        blocked_set = frozenset(blocked_edges)
        G_used = nx.subgraph_view(
            G,
            filter_edge=lambda u, v, k: (u, v) not in blocked_set
        )

    try:
        path = nx.astar_path(
            G_used,
            source=start_node,
            target=goal_node,
            heuristic=lambda u, v: haversine(u, v, G),
            weight='weighted_length'
        )
        total_distance = sum(
            G[path[i]][path[i+1]][0].get('length', 0)
            for i in range(len(path)-1)
        )
        return path, total_distance
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return None, None


def cari_rute(G, start_node, all_posko, all_posko_nodes,
              flood_coords, node_risk, top_n=10,
              node_tree=None, node_ids=None):
    """
    Cari rute evakuasi terbaik dari start_node ke posko terdekat.
    node_tree dan node_ids opsional — jika di-pass, query flooded edges lebih cepat.
    """
    blocked_edges, flooded_nodes = get_flooded_edges(
        G, flood_coords,
        node_tree=node_tree,
        node_ids=node_ids
    )
    safe_start = find_safe_node(G, start_node, flooded_nodes, blocked_edges)

    if safe_start is None:
        return None

    node_lat = G.nodes[safe_start]['y']
    node_lon = G.nodes[safe_start]['x']

    posko_distances = []
    for nama, (plat, plon) in all_posko.items():
        dist = haversine_coord(node_lat, node_lon, plat, plon)
        posko_distances.append((dist, nama))
    posko_distances.sort()
    top_posko = posko_distances[:top_n]

    best_path = None
    best_dist = float('inf')
    best_posko = None

    for _, posko_nama in top_posko:
        posko_node = all_posko_nodes[posko_nama]
        path, dist = astar_weighted(G, safe_start, posko_node, blocked_edges)
        if dist is not None and dist < best_dist:
            best_dist = dist
            best_path = path
            best_posko = posko_nama

    if best_path:
        return {
            "posko"    : best_posko,
            "jarak_km" : best_dist / 1000,
            "path"     : best_path,
        }
    return None
