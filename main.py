
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from typing import List


app = FastAPI()

from document_parser import extract_text_from_pdf, find_unt_data
from qr_validator import validate_document_qr
from db import save_candidate, archive_candidate, get_candidates

class Candidate(BaseModel):
    name: str
    unt_score: int
    unt_subjects: List[str]
    ielts_score: float
    target_program: str


# --- Layer 1: Eligibility using check_eligibility ---
from document_parser import extract_text_from_pdf, find_unt_score
from validators import check_eligibility
from fastapi.responses import JSONResponse

@app.post("/evaluate")
async def evaluate(c: Candidate):
    data = {
        'unt_score': c.unt_score,
        'unt_subjects': c.unt_subjects,
        'ielts_score': c.ielts_score,
        'target_program': c.target_program
    }
    result = check_eligibility(data)
    status = result['status']
    reasons = result['reasons']
    candidate_dict = c.dict()
    candidate_dict['eligibility_status'] = status
    candidate_dict['eligibility_reasons'] = reasons
    candidate_dict['is_archived'] = (status == "Ineligible")
    candidate_id = save_candidate(candidate_dict)
    if status == "Ineligible":
        archive_candidate(candidate_id)
    return {
        "candidate": c.name,
        "layer_1_status": status,
        "reasons": reasons,
        "next_step": "AI Video Analysis" if status != "Ineligible" else "Archive"
    }

# --- Layer 1: PDF Certificate Upload & Parsing ---
@app.post("/parse_certificate")
async def parse_certificate(file: UploadFile = File(...)):
    content = await file.read()
    text = extract_text_from_pdf(content)
    unt_data = find_unt_data(text)
    qr_valid = None
    qr_url = None
    try:
        qr_valid, qr_url = validate_document_qr(content)
    except Exception:
        pass
    return JSONResponse(content={
        "unt_score": unt_data["score"],
        "unt_subjects": unt_data["subjects"],
        "qr_valid": qr_valid,
        "qr_url": qr_url,
        "text_excerpt": text[:300]
    })

# --- Placeholder for Whisper Speech-to-Text (Layer 2) ---
@app.post("/speech_to_text")
async def speech_to_text_stub():
    return {"message": "Whisper integration placeholder. Implement local Whisper inference here."}

# --- Layer 2: Multimodal AI Analysis ---
from ai_processor import analyze_video_content
from pydantic import BaseModel as PydanticBaseModel

class VideoAnalysisRequest(PydanticBaseModel):
    transcription_text: str

@app.post("/analyze_video")
async def analyze_video(req: VideoAnalysisRequest):
    result = analyze_video_content(req.transcription_text)
    return result

# --- Layer 3: Dynamic Ranking Engine ---
from scorer import get_final_ranking

class RankingRequest(PydanticBaseModel):
    scores: dict
    ielts_score: float
    personality_score: float = 0.0

@app.post("/rank_candidate")
async def rank_candidate(req: RankingRequest):
    final_score, category = get_final_ranking(req.scores, req.ielts_score, req.personality_score)
    return {"final_score": final_score, "category": category}