import json


def write_neighborhood_scales(neighborhood_scales: dict[str, float]):
    with open("neighborhood_scales.json", "w", encoding="utf-8") as file:
        json.dump(neighborhood_scales, file, ensure_ascii=False, indent=4)
