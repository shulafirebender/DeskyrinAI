SUBJECT_TRACKS = {
    "Социология инноваций": ["Математика", "География"],
    "Цифровые сервисы": ["Математика", "Информатика"],
    "Креативная инженерия": ["Математика", "Физика"],
    "Цифровые медиа": ["История Казахстана", "Грамотность чтения", "Творческий экзамен"]
}

def check_eligibility(data):
    reasons = []
    status = "Eligible"
    
    if data['ent_score'] < 80:
        status = "Ineligible"
        reasons.append(f"Low ENT score: {data['ent_score']}")
    
    required_subjects = SUBJECT_TRACKS.get(data['target_program'], [])
    match = all(sub in data['ent_subjects'] for sub in required_subjects)
    
    if not match:
        status = "Manual Review"
        reasons.append("Subject mismatch for chosen program")
        
    if data['ielts_score'] < 6.0:
        if status != "Ineligible":
            status = "Manual Review"
        reasons.append(f"IELTS {data['ielts_score']} is below standard threshold")
        
    return {"status": status, "reasons": reasons}