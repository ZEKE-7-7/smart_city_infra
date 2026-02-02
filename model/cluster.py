from sklearn.cluster import DBSCAN
import numpy as np

def cluster_and_classify(scored_points):
    coords = np.array([[p["lat"], p["lng"]] for p in scored_points])
    scores = np.array([p["score"] for p in scored_points])

    db = DBSCAN(eps=0.005, min_samples=3).fit(coords)
    labels = db.labels_

    result = []

    for label in set(labels):
        if label == -1:
            continue

        cluster_scores = scores[labels == label]
        mean_score = cluster_scores.mean()

        if mean_score > 80:
            color = "red"
            label_text = "Urgent infrastructure need"
        elif mean_score > 45:
            color = "orange"
            label_text = "Moderate infrastructure need"
        else:
            color = "green"
            label_text = "No immediate need"

        cluster_points = coords[labels == label]
        center = cluster_points.mean(axis=0)

        result.append({
            "lat": center[0],
            "lng": center[1],
            "color": color,
            "label": label_text
        })

    return result[:3]  # ONLY 3 MARKERS
