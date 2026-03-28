def check_eligibility(data):
    required_docs = ['transcript', 'cv', 'essay']
    has_all_docs = all(doc in data['files'] for doc in required_docs)
    
    gpa_ok = data.get('gpa', 0) >= 3.0
    
    is_eligible = has_all_docs and gpa_ok
    
    return {
        "is_eligible": is_eligible,
        "reason": "OK" if is_eligible else "Missing docs or low GPA"
    }