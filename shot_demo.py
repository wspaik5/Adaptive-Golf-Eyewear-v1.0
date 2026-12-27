"""Synthetic horizontal shot geometry, in metres. Run with Python 3.10+."""
import json
from math import dist, floor, isfinite


def distances(start, pin, estimate, radius, walker, confirmed=None):
    """Keep the original search estimate separate from a verified endpoint."""
    points = [start, pin, estimate, walker]
    if confirmed is not None:
        points.append(confirmed)
    if any(len(p) != 2 or not all(map(isfinite, p)) for p in points):
        raise ValueError("Expected finite 2D coordinates")
    if not isfinite(radius) or radius < 0:
        raise ValueError("Invalid search radius")
    result = dict(initial_m=round(dist(start, pin), 1), predicted_xy_m=estimate,
                  search_radius_m=radius, confirmed_xy_m=confirmed,
                  walk_to_area_m=round(max(0, dist(walker, estimate)-radius), 1),
                  total_m=None, remaining_m=None, spoken_remaining_m=None)
    if confirmed is not None:
        left = dist(confirmed, pin)
        result.update(total_m=round(dist(start, confirmed), 1),
                      remaining_m=round(left, 1),
                      spoken_remaining_m=5*floor(left/5+0.5), walk_to_area_m=None)
    return result


def example():
    args = ((0, 0), (320, 0), (178, 20), 5, (148, 20))
    return {"synthetic": True, "shot_id": "demo-01", "input_carry_estimate_m": 168,
            "searching": distances(*args),
            "identified": distances(*args, confirmed=(180, 20))}


if __name__ == "__main__":
    print(json.dumps(example(), indent=2))
