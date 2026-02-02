import requests

OVERPASS_URL = "http://overpass-api.de/api/interpreter"

def fetch_infrastructure_in_polygon(polygon_coords):
    """
    polygon_coords: string "lat lon lat lon ..."
    """

    query = f"""
    [out:json];
    (
      node["amenity"="toilets"](poly:"{polygon_coords}");
      node["amenity"="internet_cafe"](poly:"{polygon_coords}");
      node["amenity"="information"](poly:"{polygon_coords}");
    );
    out body;
    """

    response = requests.post(OVERPASS_URL, data=query)
    data = response.json()

    points = []
    for element in data["elements"]:
        points.append({
            "lat": element["lat"],
            "lon": element["lon"],
            "type": element["tags"].get("amenity", "unknown")
        })

    return points
