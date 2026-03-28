import re

SKILLS_DB = {
    "Data Science": ["python", "pandas", "numpy", "tableau", "sql"],
    "Design": ["figma", "adobe", "ui/ux", "canva"],
    "Management": ["trello", "scrum", "agile", "project management"]
}

def analyze_hard_skills(resume_text):
    resume_text = resume_text.lower()
    found_skills = {}
    
    for category, keywords in SKILLS_DB.items():
        matches = [word for word in keywords if re.search(rf'\b{word}\b', resume_text)]
        if matches:
            score = min(len(matches) * 2, 10)
            found_skills[category] = {
                "score": score,
                "keywords": matches
            }
            
    return found_skills