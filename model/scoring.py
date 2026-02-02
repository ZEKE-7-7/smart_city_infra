import random

def score_points(points):
    scored = []

    for p in points:
        population = random.randint(2000, 12000)
        complaints = random.randint(0, 50)
        asset_density = random.randint(0, 20)

        score = (
            complaints * 1.5 +
            population * 0.002 -
            asset_density * 2
        )

        scored.append({
            "lat": p["lat"],
            "lng": p["lng"],
            "score": score
        })

    return scored
