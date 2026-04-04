# qr_validator.py - QR code extraction and validation for document authenticity
import cv2
import numpy as np
from pyzbar.pyzbar import decode

TRUSTED_DOMAINS = [
    "certificate.test.center.kz",
    "app.test.center.kz",
    "ielts.britishcouncil.org",
    "verification.ielts.org",
    "ielts.idp.com"
]

def extract_qr_urls_from_image(image_bytes):
    npimg = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)
    qr_codes = decode(img)
    urls = []
    for qr in qr_codes:
        data = qr.data.decode('utf-8')
        if data.startswith('http'):
            urls.append(data)
    return urls

def is_trusted_qr_url(url):
    for domain in TRUSTED_DOMAINS:
        if domain in url:
            return True
    return False

def validate_document_qr(image_bytes):
    urls = extract_qr_urls_from_image(image_bytes)
    if not urls:
        return False, None
    for url in urls:
        if is_trusted_qr_url(url):
            return True, url
    return False, urls[0] if urls else None
