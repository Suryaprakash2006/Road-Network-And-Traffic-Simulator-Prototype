import streamlit as st
import pandas as pd
import altair as alt
import uuid
import random
from data.fetch_osm import load_city_road_network
from ui.controls import create_controls
from ui.map_display import display_map, display_heatmap
from logic.traffic_metrics import calculate_density

st.set_page_config(page_title="Road Network And Traffic Simulator Prototype", layout="wide")
st.title("Road Network And Traffic Simulator Prototype")

# -----------------------------
# Step 1: City input
# -----------------------------
city_name = st.text_input("Enter City", value="Hyderabad, India")

# -----------------------------
# Step 2: Load city graph once using session state
# -----------------------------
if "G" not in st.session_state or st.session_state.get("city_name") != city_name:
    st.session_state.city_name = city_name
    st.session_state.G = load_city_road_network(city_name)

G = st.session_state.G

if G is None or len(G.edges) == 0:
    st.warning("No street data found for this city.")
else:
    # -----------------------------
    # Step 3: Extract street names safely
    # -----------------------------
    if "street_edges" not in st.session_state or st.session_state.city_name != city_name:
        street_edges = []
        street_names = set()
        for u, v, k, data in G.edges(data=True, keys=True):
            name = data.get('name')
            if name:
                if isinstance(name, list):
                    name = ", ".join(name)
                street_edges.append((u, v, k, name))
                street_names.add(name)
        st.session_state.street_edges = street_edges
        st.session_state.street_names = sorted(list(street_names))

    street_edges = st.session_state.street_edges
    street_names = st.session_state.street_names

    # -----------------------------
    # Step 4: Street selection
    # -----------------------------
    selected_street = st.selectbox("Select a street", street_names)

    # -----------------------------
    # Step 5: Get corresponding segment
    # -----------------------------
    matching_segments = [seg for seg in street_edges if seg[3] == selected_street]
    if not matching_segments:
        st.error("Selected street not found.")
    else:
        selected_segment = matching_segments[0][:3]

        # -----------------------------
        # Step 6: Controls for lanes/junctions
        # -----------------------------
        segment, lanes, junctions = create_controls([selected_segment], None)

        # -----------------------------
        # Step 7: Traffic parameters
        # -----------------------------
        st.subheader("Traffic Parameters")
        vehicle_types = ["Three-wheelers", "Two-wheelers", "Cars", "Buses", "Trucks"]
        vehicle_counts = {}
        for vt in vehicle_types:
            vehicle_counts[vt] = st.slider(vt, 0, 100, 10, key=f"slider_{vt}")

        # -----------------------------
        # Step 8: Calculate density
        # -----------------------------
        density = calculate_density(lanes, junctions, vehicle_counts)
        st.metric("Traffic Density", f"{density} vehicles/unit")

        # -----------------------------
        # Step 9: Predicted travel time
        # -----------------------------
        length = int(G.get_edge_data(*selected_segment).get('length', 100))  # meters
        if density > 0:
            speed = max(5, 50 * (lanes / junctions) * (30 / density))  # km/h
        else:
            speed = 50
        travel_time_min = (length / 1000) / speed * 60
        st.write(f"Predicted Travel Time: {travel_time_min:.1f} minutes")

        # -----------------------------
        # Step 10: Vehicle simulation
        # -----------------------------
        if "vehicle_positions" not in st.session_state or st.session_state.get("selected_street") != selected_street:
            st.session_state.vehicle_positions = []
            st.session_state.selected_street = selected_street

        if st.button("Simulate Vehicles"):
            st.session_state.vehicle_positions = []
            total_vehicles = sum(vehicle_counts.values())
            u, v, k = selected_segment
            lat1, lon1 = G.nodes[u]['y'], G.nodes[u]['x']
            lat2, lon2 = G.nodes[v]['y'], G.nodes[v]['x']
            for i in range(total_vehicles):
                t = random.random()
                lat = lat1 + (lat2 - lat1) * t
                lon = lon1 + (lon2 - lon1) * t
                st.session_state.vehicle_positions.append([lat, lon])

        # -----------------------------
        # Step 11: Display street map
        # -----------------------------
        st.subheader("Street Map")
        if "map_key" not in st.session_state:
            st.session_state.map_key = str(uuid.uuid4())

        display_map(
            G,
            selected_segment,
            density=density,
            map_key=st.session_state.map_key,
            vehicle_positions=st.session_state.vehicle_positions
        )

        # -----------------------------
        # Step 12: Heatmap option
        # -----------------------------
        show_heatmap = st.checkbox("Show city-wide traffic heatmap")
        if show_heatmap:
            display_heatmap(G, vehicle_counts)

        # -----------------------------
        # Step 13: Vehicle composition bar chart
        # -----------------------------
        st.subheader("Traffic Composition")
        vehicle_df = pd.DataFrame({
            "Vehicle Type": list(vehicle_counts.keys()),
            "Count": list(vehicle_counts.values())
        })
        bar_chart = alt.Chart(vehicle_df).mark_bar().encode(
            x="Vehicle Type",
            y="Count",
            color="Vehicle Type"
        ).properties(width=600)
        st.altair_chart(bar_chart)

        # -----------------------------
        # Step 14: Summary panel
        # -----------------------------
        st.subheader("Summary")
        st.write(f"Street: {selected_street}")
        st.write(f"Lanes: {lanes}, Junctions: {junctions}")
        st.write(f"Vehicle Counts: {vehicle_counts}")
        st.write(f"Traffic Density: {density}")
