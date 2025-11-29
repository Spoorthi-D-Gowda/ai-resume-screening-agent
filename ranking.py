# ranking.py

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def rank_resumes(jd: str, resume_texts, resume_names, resume_sources, k: int):
    """Rank resumes against the JD using TF-IDF + cosine similarity."""
    docs = resume_texts + [jd]
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf = vectorizer.fit_transform(docs)

    jd_vec = tfidf[-1]
    resumes_vec = tfidf[:-1]

    scores = cosine_similarity(jd_vec, resumes_vec)[0]

    results = []
    for score, name, text, src in zip(scores, resume_names, resume_texts, resume_sources):
        results.append(
            {
                "Name": name,
                "Match %": round(float(score) * 100, 2),
                "Source": src,
                "Raw Text": text,
            }
        )

    results.sort(key=lambda x: x["Match %"], reverse=True)
    return results[:k]
