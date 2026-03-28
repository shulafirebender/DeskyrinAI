def calculate_final_score(scores, weights):
    """
    scores: {'gpa': 9, 'motivation': 7, 'skills': 8}
    weights: {'gpa': 0.7, 'motivation': 0.3, ...}
    """
    final = sum(scores[k] * weights.get(k, 0) for k in scores)
    
    if final >= 8.5:
        rec = "Fast-track review"
    elif final >= 6.0:
        rec = "Standard review"
    else:
        rec = "Below threshold"
        
    return round(final, 2), rec