import folium


def build_route_map(G, hasil, koordinat_user, node_risk, flood_coords):
    lat_user, lon_user = koordinat_user
    m = folium.Map(
        location=[lat_user, lon_user],
        zoom_start=14,
        tiles="OpenStreetMap"
    )

    #zona risiko tinggi (sample dari node_risk)
    import random
    sample_nodes = random.sample(list(node_risk.keys()), min(2000, len(node_risk)))
    for node in sample_nodes:
        score = node_risk[node]
        lat   = G.nodes[node]['y']
        lon   = G.nodes[node]['x']
        if score >= 0.7:
            folium.Circle(
                location=[lat, lon],
                radius=80,
                color='red',
                fill=True,
                fill_opacity=0.3,
                weight=0,
                tooltip=f"Risiko tinggi: {score:.2f}"
            ).add_to(m)
        elif score >= 0.3:
            folium.Circle(
                location=[lat, lon],
                radius=80,
                color='orange',
                fill=True,
                fill_opacity=0.2,
                weight=0,
                tooltip=f"Risiko sedang: {score:.2f}"
            ).add_to(m)

    #zona banjir aktif
    for lat, lon in flood_coords:
        folium.Circle(
            location=[lat, lon],
            radius=500,
            color='blue',
            fill=True,
            fill_opacity=0.15,
            weight=1,
            tooltip="Zona banjir aktif"
        ).add_to(m)

    #rute evakuasi
    if hasil and hasil["path"]:
        route_coords = [
            (G.nodes[n]['y'], G.nodes[n]['x'])
            for n in hasil["path"]
        ]
        folium.PolyLine(
            locations=route_coords,
            color='darkblue',
            weight=5,
            opacity=0.9,
            tooltip=f"Rute ke {hasil['posko']} ({hasil['jarak_km']:.2f} km)"
        ).add_to(m)

    #marker lokasi user
    folium.Marker(
        location=[lat_user, lon_user],
        icon=folium.Icon(color='blue', icon='home', prefix='fa'),
        tooltip="Lokasi Anda"
    ).add_to(m)

    #marker posko tujuan
    if hasil:
        posko_lat = hasil["posko_coords"][0]
        posko_lon = hasil["posko_coords"][1]
        folium.Marker(
            location=[posko_lat, posko_lon],
            icon=folium.Icon(color='green', icon='plus-sign'),
            tooltip=f"Posko: {hasil['posko']}"
        ).add_to(m)

    #legend
    legend_html = """
    <div style="position: fixed; bottom: 30px; left: 30px; z-index: 1000;
         background-color: white; padding: 12px; border-radius: 8px;
         border: 2px solid grey; font-size: 12px;">
    <b>MedanSafe</b><br>
    <span style="color:red">●</span> Risiko tinggi<br>
    <span style="color:orange">●</span> Risiko sedang<br>
    <span style="color:blue">●</span> Zona banjir aktif<br>
    <span style="color:blue">●</span> Lokasi Anda<br>
    <span style="color:green">●</span> Posko evakuasi<br>
    <span style="color:darkblue">─</span> Rute evakuasi<br>
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))

    return m


def build_risk_map(G, node_risk):
    m = folium.Map(
        location=[3.608108, 98.667513],
        zoom_start=12,
        tiles="OpenStreetMap"
    )

    import random
    sample_nodes = random.sample(list(node_risk.keys()), min(5000, len(node_risk)))

    for node in sample_nodes:
        score = node_risk[node]
        lat   = G.nodes[node]['y']
        lon   = G.nodes[node]['x']
        if score >= 0.7:
            color, opacity = 'red', 0.4
        elif score >= 0.3:
            color, opacity = 'orange', 0.3
        else:
            continue
        folium.Circle(
            location=[lat, lon],
            radius=100,
            color=color,
            fill=True,
            fill_opacity=opacity,
            weight=0,
            tooltip=f"Skor risiko: {score:.2f}"
        ).add_to(m)

    legend_html = """
    <div style="position: fixed; bottom: 30px; left: 30px; z-index: 1000;
         background-color: white; padding: 12px; border-radius: 8px;
         border: 2px solid grey; font-size: 12px;">
    <b>Peta Risiko Banjir Medan</b><br>
    <span style="color:red">●</span> Risiko tinggi (>0.7)<br>
    <span style="color:orange">●</span> Risiko sedang (0.3-0.7)<br>
    <span style="color:green">●</span> Risiko rendah (<0.3)<br>
    <br>
    <small>Model: Random Forest<br>
    Data: SAR Sentinel-1 2021-2025</small>
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))

    return m