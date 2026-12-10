import random

import folium


def _deterministic_sample(keys, limit, seed=42):
    keys = list(keys)
    if len(keys) <= limit:
        return keys
    return random.Random(seed).sample(keys, limit)


def _route_coords(G, route):
    return [(float(G.nodes[n]["y"]), float(G.nodes[n]["x"])) for n in route["path"]]


def build_route_map(
    G,
    weighted_route,
    baseline_route,
    user_coords,
    facility_name,
    facility_coords,
    node_exposure,
    sar_points=None,
    sar_year=None,
):
    lat_user, lon_user = user_coords
    m = folium.Map(location=[lat_user, lon_user], zoom_start=14, tiles="OpenStreetMap")

    # Deterministic subset: visualization aid only, not a complete areal surface.
    for node in _deterministic_sample(node_exposure.keys(), 3500):
        score = float(node_exposure.get(node, 0.0))
        if score <= 0:
            continue
        lat = float(G.nodes[node]["y"])
        lon = float(G.nodes[node]["x"])
        if score >= 0.8:
            color = "red"
        elif score >= 0.4:
            color = "orange"
        else:
            color = "gold"
        folium.CircleMarker(
            location=[lat, lon],
            radius=3,
            color=color,
            fill=True,
            fill_opacity=0.55,
            weight=0,
            tooltip=f"Indeks kedekatan historis SAR: {score:.1f}",
        ).add_to(m)

    if sar_points:
        for lat, lon in sar_points:
            folium.CircleMarker(
                location=[float(lat), float(lon)],
                radius=2,
                color="cadetblue",
                fill=True,
                fill_opacity=0.6,
                weight=0,
                tooltip=f"Kandidat air/SAR historis {sar_year}",
            ).add_to(m)

    if baseline_route and baseline_route.get("path"):
        folium.PolyLine(
            _route_coords(G, baseline_route),
            color="gray",
            weight=4,
            opacity=0.7,
            dash_array="8,8",
            tooltip=f"Baseline jarak: {baseline_route['distance_m']/1000:.2f} km",
        ).add_to(m)

    if weighted_route and weighted_route.get("path"):
        folium.PolyLine(
            _route_coords(G, weighted_route),
            color="darkblue",
            weight=5,
            opacity=0.9,
            tooltip=f"Rute berbobot: {weighted_route['distance_m']/1000:.2f} km",
        ).add_to(m)

    folium.Marker(
        [lat_user, lon_user],
        icon=folium.Icon(color="blue", icon="home", prefix="fa"),
        tooltip="Lokasi hasil geocoding",
    ).add_to(m)

    folium.Marker(
        [float(facility_coords[0]), float(facility_coords[1])],
        icon=folium.Icon(color="green", icon="info-sign"),
        tooltip=f"Fasilitas kandidat OSM: {facility_name}",
    ).add_to(m)

    legend = """
    <div style="position:fixed;bottom:30px;left:30px;z-index:9999;background:white;
         padding:10px;border:1px solid #777;border-radius:8px;font-size:12px;">
      <b>MedanSafe prototype</b><br>
      <span style="color:darkblue">━</span> rute berbobot paparan historis<br>
      <span style="color:gray">┄</span> baseline jarak saja<br>
      <span style="color:cadetblue">●</span> kandidat air/SAR historis<br>
      <span style="color:red">●</span> indeks kedekatan historis lebih sering<br>
      <small>Bukan peta banjir real-time dan bukan rute keselamatan tervalidasi.</small>
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend))
    return m


def build_exposure_map(G, node_exposure, sar_points=None, sar_year=None):
    m = folium.Map(location=[3.608108, 98.667513], zoom_start=12, tiles="OpenStreetMap")

    for node in _deterministic_sample(node_exposure.keys(), 6000):
        score = float(node_exposure.get(node, 0.0))
        if score <= 0:
            continue
        lat = float(G.nodes[node]["y"])
        lon = float(G.nodes[node]["x"])
        if score >= 0.8:
            color = "red"
        elif score >= 0.4:
            color = "orange"
        else:
            color = "gold"
        folium.CircleMarker(
            [lat, lon],
            radius=3,
            color=color,
            fill=True,
            fill_opacity=0.6,
            weight=0,
            tooltip=f"Indeks kedekatan historis SAR: {score:.1f}",
        ).add_to(m)

    if sar_points:
        for lat, lon in sar_points:
            folium.CircleMarker(
                [float(lat), float(lon)],
                radius=2,
                color="cadetblue",
                fill=True,
                fill_opacity=0.65,
                weight=0,
                tooltip=f"Kandidat air/SAR historis {sar_year}",
            ).add_to(m)

    legend = """
    <div style="position:fixed;bottom:30px;left:30px;z-index:9999;background:white;
         padding:10px;border:1px solid #777;border-radius:8px;font-size:12px;">
      <b>Paparan historis SAR</b><br>
      <span style="color:red">●</span> indeks 0.8–1.0<br>
      <span style="color:orange">●</span> indeks 0.4–0.6<br>
      <span style="color:gold">●</span> indeks 0.2<br>
      <span style="color:cadetblue">●</span> sampel kandidat SAR tahun terpilih<br>
      <small>Indeks bukan probabilitas banjir.</small>
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend))
    return m
