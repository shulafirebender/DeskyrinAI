SUBJECT_TRACKS = {
    "Sociology of Innovation": ["Mathematics", "Geography"],
    "Digital Services": ["Mathematics", "Informatics"],
    "Creative Engineering": ["Mathematics", "Physics"],
    "Digital Media": ["History of Kazakhstan", "Reading Literacy", "Creative Exam"]
}

def check_eligibility(data):
    reasons = []
    status = "Eligible"
    
    if data['unt_score'] is None or data['unt_score'] < 80:
        status = "Ineligible"
        reasons.append(f"Low UNT score: {data.get('unt_score')}")
    
    required_subjects = SUBJECT_TRACKS.get(data['target_program'], [])
    match = all(sub in data['unt_subjects'] for sub in required_subjects)
    
    if not match:
        status = "Manual Review"
        reasons.append("Subject mismatch for chosen program")
        
    if data['ielts_score'] < 6.0:
        if status != "Ineligible":
            status = "Manual Review"
        reasons.append(f"IELTS {data['ielts_score']} is below standard threshold")
        
    return {"status": status, "reasons": reasons}