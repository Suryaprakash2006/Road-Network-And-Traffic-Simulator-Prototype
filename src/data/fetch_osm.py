import osmnx as ox
import networkx as nx
import streamlit as st

@st.cache_data
def load_city_road_network(city_name):
    """Load the city graph using OSMnx"""
    try:
        G = ox.graph_from_place(city_name, network_type='drive')
        return G
    except Exception as e:
        st.error(f"Error fetching city: {e}")
        return nx.Graph()
