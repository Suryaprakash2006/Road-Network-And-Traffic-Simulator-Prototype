import streamlit as st

def create_controls(segments, G):
    segment = segments[0]  # Only one segment
    lanes = st.number_input("Number of Lanes", 1, 10, 2, key="lanes_input")
    junctions = st.number_input("Connected Junctions", 1, 10, 2, key="junctions_input")
    return segment, lanes, junctions
