from flask import request, jsonify
from shapely.geometry import Point, Polygon
from flask import Flask, render_template
import pandas as pd
import numpy as np

from model.sentiment import analyze_sentiment
from model.hotspot import detect_hotspots
from model.feature_engineer import generate_india_grid
from model.predictor import predict_problem_zones
from model.scoring import score_points
from model.cluster import cluster_and_classify
from model.osm_fetcher import fetch_infrastructure_in_polygon
from model.scorer import score_zone

# --------------------
# APP INIT
# --------------------
app = Flask(__name__)

print("📄 app.py loaded")

# --------------------
# LOAD DATA ONCE
# --------------------
assets = pd.read_csv("data/assets.csv")
feedback = pd.read_csv("data/feedback.csv")

# --------------------
# SENTIMENT HELPER
# --------------------
def get_sentiment_map():
    sentiment_map = {}
    for _, row in feedback.iterrows():
        sentiment_map[row["asset_id"]] = analyze_sentiment(row["feedback_text"])
    return sentiment_map

# --------------------
# ROUTES
# --------------------

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/assets")
def assets_page():
    sentiment_map = get_sentiment_map()
    assets["status"] = assets["asset_id"].map(sentiment_map).fillna("No Data")

    return render_template(
        "assets.html",
        assets=assets.to_dict(orient="records")
    )


@app.route("/feedback")
def feedback_page():
    sentiment_map = get_sentiment_map()
    feedback["sentiment"] = feedback["asset_id"].map(sentiment_map)

    positive = (feedback["sentiment"] == "Positive").sum()
    negative = (feedback["sentiment"] == "Negative").sum()

    return render_template(
        "feedback.html",
        feedback=feedback.to_dict(orient="records"),
        positive=positive,
        negative=negative
    )


@app.route("/heatmap")
def heatmap_page():
    sentiment_map = get_sentiment_map()
    assets["status"] = assets["asset_id"].map(sentiment_map).fillna("No Data")

    asset_list = assets.to_dict(orient="records")
    hotspots = detect_hotspots(asset_list)

    return render_template(
        "heatmap.html",
        assets=asset_list,
        hotspots=hotspots
    )


@app.route("/about")
def about_page():
    return render_template("about.html")


# --------------------
# 🌍 AI PREDICTION ROUTE (ALL INDIA)
# --------------------
@app.route("/predict")
def predict_page():
    india_grid = generate_india_grid()

    # ⚙️ Simulated national-level features
    india_grid["population_density"] = np.random.randint(200, 12000, len(india_grid))
    india_grid["road_density"] = np.random.random(len(india_grid))
    india_grid["complaint_count"] = np.random.randint(0, 60, len(india_grid))
    india_grid["asset_density"] = np.random.randint(0, 25, len(india_grid))

    predicted_zones = predict_problem_zones(india_grid)

    print("🧠 AI predicted zones:")
    print(predicted_zones.head())

    predicted_points = predicted_zones[
        ["latitude", "longitude"]
    ].to_dict(orient="records")

    return render_template(
        "predict.html",
        predicted=predicted_points
    )

@app.route("/filter_heatmap", methods=["POST"])
def filter_heatmap():
    data = request.json
    polygon_coords = data["polygon"]

    polygon = Polygon(polygon_coords)

    # use assets or predicted points
    points = assets.to_dict(orient="records")

    filtered = []

    for p in points:
        point = Point(p["longitude"], p["latitude"])
        if polygon.contains(point):
            filtered.append([p["latitude"], p["longitude"]])

    return jsonify(filtered)

@app.route("/analyze_polygon", methods=["POST"])
def analyze_polygon():
    data = request.json
    polygon_coords = data["polygon"]

    poly = Polygon(polygon_coords)

    # Generate local grid around polygon
    points = []
    minx, miny, maxx, maxy = poly.bounds

    lat = minx
    while lat <= maxx:
        lng = miny
        while lng <= maxy:
            p = Point(lat, lng)
            if poly.contains(p):
                points.append({"lat": lat, "lng": lng})
            lng += 0.003
        lat += 0.003

    scored = score_points(points)
    clustered = cluster_and_classify(scored)

    return jsonify(clustered)



# --------------------
# 🚀 RUN SERVER (THIS WAS MISSING)
# --------------------
if __name__ == "__main__":
    print("🚀 Flask server starting...")
    app.run(host="127.0.0.1", port=5000, debug=True)


