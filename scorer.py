def get_final_ranking(scores, ielts_score, personality_score):
    weights = {
        "motivation": 0.25,
        "leadership": 0.20,
        "resilience": 0.15,
        "teamwork": 0.15,
        "communication": 0.15,
        "portfolio": 0.10
    }
    
    base_score = sum(scores[k] * weights[k] for k in weights if k in scores)
    final_score = (base_score * 0.95) + (personality_score * 0.05)
    
    if final_score >= 8.5:
        category = "Priority Review"
    elif final_score >= 6.5:
        category = "Standard Review"
    else:
        category = "Manual Review"
        
    return round(final_score, 2), category