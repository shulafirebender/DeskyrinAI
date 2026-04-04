import mysql.connector
import json
from datetime import datetime

DB_CONFIG = {
    'user': 'root',
    'password': 'sha121105',
    'host': 'localhost',
    'database': 'invisionu',
    'raise_on_warnings': True
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

def save_candidate(candidate):
    conn = get_connection()
    cursor = conn.cursor()
    sql = ("""
        INSERT INTO candidates
        (name, unt_score, unt_subjects, ielts_score, target_program, eligibility_status, eligibility_reasons, ai_motivation, ai_leadership, ai_resilience, ai_teamwork, ai_likeness, ai_summary, personality_score, final_score, final_category, is_archived, created_at, updated_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """)
    now = datetime.now()
    data = (
        candidate.get('name'),
        candidate.get('unt_score'),
        json.dumps(candidate.get('unt_subjects', [])),
        candidate.get('ielts_score'),
        candidate.get('target_program'),
        candidate.get('eligibility_status'),
        json.dumps(candidate.get('eligibility_reasons', [])),
        candidate.get('ai_motivation'),
        candidate.get('ai_leadership'),
        candidate.get('ai_resilience'),
        candidate.get('ai_teamwork'),
        candidate.get('ai_likeness'),
        candidate.get('ai_summary'),
        candidate.get('personality_score'),
        candidate.get('final_score'),
        candidate.get('final_category'),
        candidate.get('is_archived', False),
        now, now
    )
    cursor.execute(sql, data)
    conn.commit()
    candidate_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return candidate_id

def archive_candidate(candidate_id):
    conn = get_connection()
    cursor = conn.cursor()
    sql = "UPDATE candidates SET is_archived=1 WHERE id=%s"
    cursor.execute(sql, (candidate_id,))
    conn.commit()
    cursor.close()
    conn.close()

def get_candidates(archived=False):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    sql = "SELECT * FROM candidates WHERE is_archived=%s"
    cursor.execute(sql, (archived,))
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results
