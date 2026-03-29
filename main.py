from fastapi import FastAPI, UploadFile
from validators import check_eligibility
from ai_processor import analyze_video_content
from scorer import get_final_ranking

app = FastAPI()

@app.post("/evaluate")
async def evaluate_candidate(payload: dict):
    eligibility = check_eligibility(payload)
    if eligibility['status'] == "Ineligible":
        return {"verdict": "Reject", "reason": eligibility['reasons']}
    
    ai_metrics = analyze_video_content(payload['video_text'])
    
    final_score, category = get_final_ranking(
        ai_metrics, 
        payload['ielts_score'], 
        payload['personality_test_score']
    )
    
    return {
        "candidate": payload['name'],
        "total_score": final_score,
        "category": category,
        "eligibility_reasons": eligibility['reasons'],
        "ai_analysis": ai_metrics['summary']
    }