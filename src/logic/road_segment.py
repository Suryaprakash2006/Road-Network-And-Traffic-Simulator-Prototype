class RoadSegment:
    def __init__(self, segment_id, length, lanes, connected_junctions):
        self.segment_id = segment_id
        self.length = length  # in meters
        self.lanes = lanes
        self.connected_junctions = connected_junctions

    def get_details(self):
        return {
            "segment_id": self.segment_id,
            "length": self.length,
            "lanes": self.lanes,
            "connected_junctions": self.connected_junctions
        }

    def update_lanes(self, new_lane_count):
        if new_lane_count >= 0:
            self.lanes = new_lane_count
        else:
            raise ValueError("Number of lanes cannot be negative.")

    def update_connected_junctions(self, new_junction_count):
        if new_junction_count >= 0:
            self.connected_junctions = new_junction_count
        else:
            raise ValueError("Number of connected junctions cannot be negative.")

def get_road_segments(G):
    """
    Returns a list of road segment IDs from the graph.
    """
    if G is None:
        return []
    return list(G.edges)