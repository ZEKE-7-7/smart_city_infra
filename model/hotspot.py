import numpy as np
from sklearn.cluster import DBSCAN

def detect_hotspots(assets):
    """
    assets: list of dicts with lat, lon, status
    returns: hotspot centroids
    """

    # Only take negative assets
    points = [
        [a['latitude'], a['longitude']]
        for a in assets if a['status'] == "Negative"
    ]

    if len(points) < 2:
        return []

    coords = np.array(points)

    # DBSCAN clustering
    clustering = DBSCAN(eps=0.0008, min_samples=3).fit(coords)

    labels = clustering.labels_

    hotspots = []
    for label in set(labels):
        if label != -1:
            cluster = coords[labels == label]
            center = cluster.mean(axis=0)
            hotspots.append({
                "latitude": float(center[0]),
                "longitude": float(center[1]),
                "severity": len(cluster)
            })

    return hotspots
