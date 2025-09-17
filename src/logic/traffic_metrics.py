def calculate_density(lanes, junctions, vehicle_counts):
    """
    Dummy traffic density calculation.
    """
    total_vehicles = sum(vehicle_counts.values())
    # Simple formula: density = vehicles / (lanes * junctions * 10)
    density = total_vehicles / max(lanes * junctions * 10, 1)
    return round(density, 2)