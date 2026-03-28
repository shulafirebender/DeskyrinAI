from fastapi import FastAPI
from ai_engine import analyze_motivation
from pre_checker import check_eligibility
from scorer import calculate_final_score

app = FastAPI()

@app.post("/process_candidate")
async def process_candidate(candidate_data: dict, weights: dict):
    eligibility = check_eligibility(candidate_data)
    if not eligibility['is_eligible']:
        return {"status": "Rejected", "reason": eligibility['reason']}

    ai_results = analyze_motivation(candidate_data['essay_text'])
    
    all_scores = {
        "gpa": candidate_data['gpa'] * 2.5,
        "motivation": ai_results['motivation_score'],
        "skills": 7
    }

    final_score, recommendation = calculate_final_score(all_scores, weights)

    return {
        "full_name": candidate_data['name'],
        "final_score": final_score,
        "recommendation": recommendation,
        "ai_details": ai_results['analysis']
    }