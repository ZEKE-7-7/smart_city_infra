def score_zone(assets):
    toilet_count = sum(1 for a in assets if a["type"] == "toilets")
    wifi_count = sum(1 for a in assets if a["type"] == "internet_cafe")

    score = 0

    if toilet_count < 2:
        score += 3
    elif toilet_count < 5:
        score += 1

    if wifi_count < 2:
        score += 2

    if score >= 4:
        level = "red"
    elif score >= 2:
        level = "yellow"
    else:
        level = "green"

    return {
        "level": level,
        "assets": assets
    }
