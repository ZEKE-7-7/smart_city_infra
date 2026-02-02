import pandas as pd
import numpy as np

def generate_india_grid(step=0.3):
    """
    Generate a grid of latitude-longitude points
    roughly covering India (no geopandas needed)
    """

    # India bounding box
    min_lat, max_lat = 6.0, 37.0
    min_lon, max_lon = 68.0, 97.0

    lats = np.arange(min_lat, max_lat, step)
    lons = np.arange(min_lon, max_lon, step)

    points = []

    for lat in lats:
        for lon in lons:
            points.append({
                "latitude": lat,
                "longitude": lon
            })

    return pd.DataFrame(points)
