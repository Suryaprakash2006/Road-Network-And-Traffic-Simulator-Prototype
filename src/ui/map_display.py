import streamlit as st
import folium
from streamlit_folium import st_folium
from folium.plugins import HeatMap

# -----------------------------
# Street map with vehicle simulation
# -----------------------------
def display_map(G, segment=None, density=0, map_key=None, vehicle_positions=None):
    if not segment or G is None:
        st.warning("No street segment to display.")
        return

    u, v, k = segment
    lat1, lon1 = G.nodes[u]['y'], G.nodes[u]['x']
    lat2, lon2 = G.nodes[v]['y'], G.nodes[v]['x']

    m = folium.Map(location=[lat1, lon1], zoom_start=17)

    # Street color based on density
    color = "green" if density < 30 else "orange" if density < 70 else "red"
    folium.PolyLine([[lat1, lon1], [lat2, lon2]], color=color, weight=5).add_to(m)

    # Draw vehicles at fixed positions from session state
    if vehicle_positions:
        for lat, lon in vehicle_positions:
            folium.CircleMarker([lat, lon], radius=3, color='blue', fill=True).add_to(m)

    st_folium(m, width=700, height=500, key=map_key)


# -----------------------------
# City-wide traffic heatmap
# -----------------------------
def display_heatmap(G, vehicle_counts):
    points = []
    for u, v, k, data in G.edges(data=True, keys=True):
        lat1, lon1 = G.nodes[u]['y'], G.nodes[u]['x']
        lat2, lon2 = G.nodes[v]['y'], G.nodes[v]['x']
        density = sum(vehicle_counts.values())  # simple approximation
        points.append([lat1, lon1, density])
        points.append([lat2, lon2, density])

    m = folium.Map(
        location=[list(G.nodes(data=True))[0][1]['y'],
                  list(G.nodes(data=True))[0][1]['x']],
        zoom_start=12
    )
    HeatMap(points).add_to(m)
    st_folium(m, width=800, height=600)
