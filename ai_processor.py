import requests

def analyze_video_content(transcription_text):
    prompt = f"""
    Проанализируй текст видеопрезентации кандидата в inVision U.
    Оцени по шкале 0-10:
    1. Motivation (понимание целей университета и программы).
    2. Leadership (примеры инициативы).
    3. Resilience (преодоление трудностей).
    4. Teamwork (роль в решении проблем).
    
    Текст: {transcription_text}
    Ответ дай в формате JSON: {{"motivation": 0, "leadership": 0, "resilience": 0, "teamwork": 0, "summary": ""}}
    """
    
    response = requests.post("http://localhost:11434/api/generate", 
                             json={"model": "llama3", "prompt": prompt, "format": "json", "stream": False})
    return response.json()