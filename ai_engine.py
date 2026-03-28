import requests
import json

def analyze_motivation(letter_text):
    url = "http://localhost:11434/api/generate"
    
    system_instruction = "Ты HR-аналитик. Оцени письмо по 10-балльной шкале и выдели плюсы/риски. Ответ дай только в JSON."
    
    payload = {
        "model": "llama3"
        "prompt": f"{system_instruction}\n\nТекст письма: {letter_text}",
        "stream": False,
        "format": "json"
    }

    try:
        response = requests.post(url, json=payload)
        result = response.json()
        return json.loads(result['response'])
    except Exception as e:
        return {"error": str(e), "motivation_score": 0}