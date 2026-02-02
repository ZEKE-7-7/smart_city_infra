from sklearn.preprocessing import MinMaxScaler

def predict_problem_zones(grid, top_k=120):
    features = grid[
        ["population_density", "road_density", "complaint_count", "asset_density"]
    ]

    scaler = MinMaxScaler()
    X = scaler.fit_transform(features)

    # Problem score
    grid["risk_score"] = (
        0.4 * X[:, 0] +
        0.2 * X[:, 1] +
        0.3 * X[:, 2] -
        0.1 * X[:, 3]
    )

    # 🔥 KEEP ONLY TOP ZONES
    return grid.sort_values(
        "risk_score", ascending=False
    ).head(top_k)

