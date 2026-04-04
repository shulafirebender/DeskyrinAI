import PyPDF2
import io
import re


def extract_text_from_pdf(file_content):
    pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
    text = ""
    for page in pdf_reader.pages:
        page_text = page.extract_text()
        if page_text:
            # Remove extra newlines for easier regex
            text += " " + page_text.replace('\n', ' ')
    return text

def find_unt_data(text):
    # Flexible patterns for score
    patterns = [
        r"(?:Итоговый балл|Балл|Total score)[:\s]*(\d{2,3})",
        r"(?:Итого)[:\s]*(\d{2,3})"
    ]
    score = None
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            score = int(match.group(1))
            break
    # Try to extract subjects
    found_subjects = []
    all_possible_subjects = ["Математика", "Физика", "География", "Информатика", "История Казахстана"]
    for sub in all_possible_subjects:
        if sub.lower() in text.lower():
            found_subjects.append(sub)
    return {"score": score, "subjects": found_subjects}