import streamlit as st
import requests
import pandas as pd

page = st.sidebar.radio("Navigation", ["Submit Candidate", "Dashboard"])

if page == "Submit Candidate":
    st.subheader("Candidate Data Entry")
    name = st.text_input("Candidate Name")
    unt_score = st.number_input("UNT Score", min_value=0, max_value=140, value=90)
    unt_subjects = st.text_input("Subjects (comma-separated)")
    ielts_score = st.number_input("IELTS", min_value=0.0, max_value=9.0, value=6.0, step=0.5)
    target_program = st.text_input("Target Program")

    st.subheader("Certificate Upload (Layer 1)")
    uploaded_file = st.file_uploader("Upload UNT Certificate PDF", type=["pdf"])
    if uploaded_file is not None:
        with st.spinner("Extracting data from PDF..."):
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
            resp = requests.post("http://localhost:8000/parse_certificate", files=files)
            if resp.ok:
                data = resp.json()
                st.success(f"UNT Score: {data['unt_score']}")
                st.text_area("PDF Text Excerpt:", data['text_excerpt'])
            else:
                st.error("Error parsing PDF")

    st.subheader("Eligibility Check (Layer 1)")
    if st.button("Check Candidate Eligibility (Layer 1)"):
        unt_subjects_list = [s.strip() for s in unt_subjects.split(",") if s.strip()]
        payload = {
            "name": name,
            "unt_score": unt_score,
            "unt_subjects": unt_subjects_list,
            "ielts_score": ielts_score,
            "target_program": target_program
        }
        with st.spinner("Checking eligibility..."):
            resp = requests.post("http://localhost:8000/evaluate", json=payload)
            if resp.ok:
                result = resp.json()
                st.success(f"Status: {result['layer_1_status']}")
                st.write("Reasons:", result['reasons'])
            else:
                st.error("Eligibility check error")

    st.subheader("Speech-to-Text (Whisper, Layer 2)")
    st.info("Whisper integration coming soon.")
    audio_file = st.file_uploader("Upload audio for transcription (mp3/wav)", type=["mp3", "wav"])
    if audio_file is not None:
        st.warning("Feature will be implemented after Whisper integration.")

    st.subheader("Video/Essay Transcript (Layer 2)")
    transcription_text = st.text_area("Paste candidate's video or essay transcript")
    if st.button("Analyze Video/Essay (Layer 2)"):
        if not transcription_text.strip():
            st.warning("Please paste text for analysis.")
        else:
            with st.spinner("Analyzing... (Llama 3)"):
                resp = requests.post("http://localhost:8000/analyze_video", json={"transcription_text": transcription_text})
                if resp.ok:
                    analysis = resp.json()
                    st.success("Layer 2 Results:")
                    st.json(analysis)
                else:
                    st.error("Layer 2 analysis error")

    st.subheader("Final Scoring and Ranking (Layer 3)")
    motivation = st.number_input("Motivation (0-10)", min_value=0, max_value=10, value=0)
    leadership = st.number_input("Leadership (0-10)", min_value=0, max_value=10, value=0)
    resilience = st.number_input("Resilience (0-10)", min_value=0, max_value=10, value=0)
    teamwork = st.number_input("Teamwork (0-10)", min_value=0, max_value=10, value=0)
    communication = st.number_input("Communication (0-10)", min_value=0, max_value=10, value=0)
    portfolio = st.number_input("Portfolio (0-10)", min_value=0, max_value=10, value=0)
    ai_likeness = st.number_input("AI-likeness (0-10)", min_value=0, max_value=10, value=0)
    personality_score = st.number_input("Personality Score (0-10)", min_value=0, max_value=10, value=0)
    if st.button("Calculate Final Score (Layer 3)"):
        scores = {
            "motivation": motivation,
            "leadership": leadership,
            "resilience": resilience,
            "teamwork": teamwork,
            "communication": communication,
            "portfolio": portfolio,
            "ai_likeness": ai_likeness
        }
        with st.spinner("Ranking candidate..."):
            resp = requests.post("http://localhost:8000/rank_candidate", json={
                "scores": scores,
                "ielts_score": ielts_score,
                "personality_score": personality_score,
                "unt_score": unt_score,
                "ai_likeness": ai_likeness
            })
            if resp.ok:
                result = resp.json()
                st.success(f"Final Score: {result['final_score']} | Category: {result['category']}")
            else:
                st.error("Error in Layer 3 API")

elif page == "Dashboard":
    st.subheader("Candidate Dashboard & Filtering")
    # Sidebar sliders for filtering (unique keys)
    min_motivation = st.sidebar.slider("Min Motivation", 0, 10, 0, key="motivation_filter")
    min_leadership = st.sidebar.slider("Min Leadership", 0, 10, 0, key="leadership_filter")
    min_resilience = st.sidebar.slider("Min Resilience", 0, 10, 0, key="resilience_filter")
    min_teamwork = st.sidebar.slider("Min Teamwork", 0, 10, 0, key="teamwork_filter")
    min_communication = st.sidebar.slider("Min Communication", 0, 10, 0, key="communication_filter")
    min_portfolio = st.sidebar.slider("Min Portfolio", 0, 10, 0, key="portfolio_filter")
    max_ai_likeness = st.sidebar.slider("Max AI-likeness", 0, 10, 10, key="ai_likeness_filter")

    # Fetch candidates from backend (replace with real API call if needed)
    try:
        resp = requests.get("http://localhost:8000/candidates")
        if resp.ok:
            candidates = resp.json()
        else:
            candidates = []
    except Exception:
        candidates = []

    # Filter candidates
    filtered = []
    for c in candidates:
        if (
            c.get("ai_motivation", 0) >= min_motivation and
            c.get("ai_leadership", 0) >= min_leadership and
            c.get("ai_resilience", 0) >= min_resilience and
            c.get("ai_teamwork", 0) >= min_teamwork and
            c.get("ai_communication", 0) >= min_communication and
            c.get("ai_portfolio", 0) >= min_portfolio and
            c.get("ai_likeness", 10) <= max_ai_likeness
        ):
            filtered.append(c)

    if filtered:
        df = pd.DataFrame(filtered)
        st.dataframe(df)
    else:
        st.info("No candidates match the current filters.")