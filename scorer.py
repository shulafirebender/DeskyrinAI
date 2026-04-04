def get_final_ranking(scores, ielts_score, personality_score, unt_score=None, ai_likeness=None, weights=None):
    # Default weights if not provided
    if weights is None:
        weights = {
            "motivation": 0.22,
            "leadership": 0.18,
            "resilience": 0.15,
            "teamwork": 0.15,
            "communication": 0.15,
            "portfolio": 0.10,
            "ai_likeness": 0.05
        }
    # Normalize UNT score (0-140) to 0-10
    unt_norm = (unt_score / 140 * 10) if unt_score is not None else 0
    # Add normalized UNT to scores if not present
    if "unt" not in scores and unt_score is not None:
        scores["unt"] = unt_norm
        weights["unt"] = 0.10
    # Add ai_likeness if provided
    if ai_likeness is not None:
        scores["ai_likeness"] = ai_likeness
    # Weighted sum
    base_score = sum(scores.get(k, 0) * weights.get(k, 0) for k in weights)
    final_score = (base_score * 0.95) + (personality_score * 0.05)
    if final_score >= 8.5:
        category = "Priority Review"
    elif final_score >= 6.5:
        category = "Standard Review"
    else:
        category = "Manual Review"
    return round(final_score, 2), category