CREATE TABLE candidates (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    unt_score INT,
    unt_subjects JSON,
    ielts_score FLOAT,
    target_program VARCHAR(255),
    eligibility_status ENUM('Eligible', 'Manual Review', 'Ineligible'),
    eligibility_reasons JSON,
    ai_motivation FLOAT,
    ai_leadership FLOAT,
    ai_resilience FLOAT,
    ai_teamwork FLOAT,
    ai_likeness FLOAT,
    ai_summary TEXT,
    personality_score FLOAT,
    final_score FLOAT,
    final_category VARCHAR(255),
    is_archived BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE uploads (
    id INT AUTO_INCREMENT PRIMARY KEY,
    candidate_id INT,
    file_type ENUM('UNT', 'IELTS', 'Portfolio', 'Other'),
    file_path VARCHAR(255),
    qr_url VARCHAR(255),
    is_valid_qr BOOLEAN,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (candidate_id) REFERENCES candidates(id)
);
