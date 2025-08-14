from typing import Dict

def heuristic_score(profile: Dict) -> float:
    score = 0.0
    # Example heuristics
    if profile.get("industry") in {"Real Estate", "Finance", "Healthcare"}:
        score += 30
    if profile.get("website"):
        score += 10
    if profile.get("employees", 0) >= 10:
        score += 15
    if profile.get("location") in {"New York, NY", "San Francisco, CA", "Toronto, ON", "Miami, FL"}:
        score += 20
    if profile.get("has_ads"):
        score += 10
    if profile.get("recent_posts"):
        score += 5
    return min(score, 100.0)
