# Road Network Traffic Prototyping

This project is a Streamlit application designed for interactive road network traffic prototyping. It allows users to visualize and manipulate traffic parameters on a city road network fetched from OpenStreetMap using the OSMnx library.

## Features

- Fetch and load a city road network graph from OpenStreetMap.
- Interactive controls to select specific road segments.
- Display details about selected road segments, including:
  - Number of lanes
  - Length in meters
  - Count of connected junctions
- UI controls to modify lanes and junctions for selected road segments.
- Sliders to input traffic parameters for different vehicle types (e.g., three-wheelers, two-wheelers).
- Dynamic calculation of traffic density metrics based on road and traffic inputs.
- Visualization of traffic data with bar charts showing counts of vehicle types.
- Real-time summary panel reflecting changes to the road and their impact on traffic management.
- Efficient data fetching with caching to optimize performance.

## Project Structure

```
road-network-streamlit
├── src
│   ├── app.py               # Main entry point of the Streamlit application
│   ├── data
│   │   └── fetch_osm.py    # Functions to fetch and preprocess OSM data
│   ├── ui
│   │   ├── controls.py      # UI components for user interaction
│   │   └── map_display.py    # Functions to render the road network map
│   ├── logic
│   │   ├── traffic_metrics.py # Functions to calculate traffic metrics
│   │   └── road_segment.py   # Structure and properties of road segments
│   └── utils
│       └── cache.py         # Caching mechanisms for data optimization
├── requirements.txt          # Project dependencies
└── README.md                 # Documentation for the project
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd road-network-streamlit
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the Streamlit application:
   ```
   streamlit run src/app.py
   ```

## Usage Guidelines

- Upon launching the application, select a city to load its road network.
- Use the dropdown to select a specific road segment and view its details.
- Adjust the number of lanes and junctions using the provided controls.
- Input traffic parameters using the sliders to simulate different traffic scenarios.
- Observe the dynamic updates in traffic density and visualizations as you make changes.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.