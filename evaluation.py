# evaluation.py

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from config import COMMON_SKILLS

def analyze_single_resume(jd: str, resume_text: str, name: str):
    """Evaluate a single resume against the JD and return skills + verdict."""
    jd_lower = jd.lower()
    res_lower = resume_text.lower()

    # Required skills based on JD text
    required_skills = [s for s in COMMON_SKILLS if s in jd_lower]
    present_skills = [s for s in COMMON_SKILLS if s in res_lower]
    missing_skills = [s for s in required_skills if s not in present_skills]

    # Use TF-IDF similarity between just JD and this resume
    if not resume_text.strip():
        match_pct = 0.0
    else:
        vectorizer = TfidfVectorizer(stop_words="english")
        tfidf = vectorizer.fit_transform([resume_text, jd])
        sim = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
        match_pct = round(float(sim) * 100, 2)

    # Verdict
    if match_pct >= 70:
        verdict = " Good Fit"
    elif match_pct >= 40:
        verdict = " Partial Fit"
    else:
        verdict = "Partial Fit"

    return {
        "Name": name,
        "Match %": match_pct,
        "Present Skills": present_skills,
        "Missing Skills": missing_skills,
        "Verdict": verdict,
        "Raw Text": resume_text,
    }
