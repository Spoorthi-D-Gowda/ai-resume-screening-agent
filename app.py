# app.py

import streamlit as st
import pandas as pd

from dataset_utils import load_dataset, build_resume_text_from_dataset
from resume_io import extract_uploaded_resume
from ranking import rank_resumes
from evaluation import analyze_single_resume
from pdf_utils import generate_ranking_pdf

# =========================================================
# PAGE CONFIG + SIMPLE STYLING
# =========================================================
st.set_page_config(page_title="AI Resume Screening Agent", layout="wide")

st.markdown(
    """
    <style>
        .big-title {
            font-size: 32px;
            font-weight: 700;
            color: #2E86C1;
            text-align: center;
        }
        .card {
            padding: 16px;
            border-radius: 12px;
            background-color: #FFFFFF;
            box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
            margin-bottom: 12px;
        }
        .match-score {
            font-size: 18px;
            font-weight: 700;
            color: #28B463;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown("<div class='big-title'>📄 AI Resume Screening Agent</div>", unsafe_allow_html=True)

# =========================================================
# LOAD DATASET RESUMES
# =========================================================
dataset_df = load_dataset()
st.sidebar.success(f"Dataset resumes loaded: {len(dataset_df)}")

# =========================================================
# MODE SELECTION
# =========================================================
st.sidebar.header("🧠 Screening Mode")
mode = st.sidebar.radio(
    "Choose how you want to use the agent:",
    (
        "Rank using dataset + uploaded resumes",
        "Evaluate uploaded resumes only (no ranking)"
    )
)

# =========================================================
# JOB DESCRIPTION INPUT
# =========================================================
st.sidebar.header("📝 Job Description Input")

jd_input_type = st.sidebar.radio(
    "How will you provide the JD?",
    ("Paste JD Text", "Upload JD File (.txt/.pdf)")
)

jd_text = ""

if jd_input_type == "Paste JD Text":
    st.subheader("🖊 Paste Job Description")
    jd_text = st.text_area("Enter JD here:", height=200)
else:
    from resume_io import extract_text_from_pdf  # local import to avoid circular

    st.subheader("📤 Upload Job Description File")
    jd_file = st.file_uploader("Upload JD (.txt or .pdf)", type=["txt", "pdf"])
    if jd_file:
        if jd_file.name.endswith(".txt"):
            jd_text = jd_file.read().decode("utf-8", errors="ignore")
        else:
            jd_text = extract_text_from_pdf(jd_file)

if jd_text.strip():
    st.success("✅ Job Description loaded.")
else:
    st.warning("⚠ Please provide a Job Description.")

# =========================================================
# RESUME UPLOADS
# =========================================================
st.sidebar.header("📤 Upload Resumes")
uploaded_resumes = st.sidebar.file_uploader(
    "Upload one or more resumes (.pdf/.txt)",
    type=["pdf", "txt"],
    accept_multiple_files=True
)

# =========================================================
# SIDEBAR SETTINGS
# =========================================================
st.sidebar.header("⚙ Settings")
top_k = st.sidebar.slider("Top K candidates (for ranking mode):", 1, 20, 5)

# =========================================================
# MAIN ACTION BUTTON
# =========================================================
st.write("---")
run = st.button("🔍 Run Screening")

if run:
    if not jd_text.strip():
        st.error("❌ Please provide a Job Description.")
    else:
        # -------------------------------
        # MODE 1: RANKING WITH DATASET
        # -------------------------------
        if mode == "Rank using dataset + uploaded resumes":
            resume_texts = []
            resume_names = []
            resume_sources = []

            # Dataset resumes
            for _, row in dataset_df.iterrows():
                resume_texts.append(build_resume_text_from_dataset(row))
                resume_names.append(row.get("Name") or row.get("name") or "Dataset Candidate")
                resume_sources.append("Dataset")

            # Uploaded resumes
            for file in uploaded_resumes or []:
                resume_texts.append(extract_uploaded_resume(file))
                resume_names.append(file.name.replace(".pdf", "").replace(".txt", ""))
                resume_sources.append("Uploaded")

            if not resume_texts:
                st.error("❌ No resumes available. Either keep the dataset or upload resumes.")
            else:
                with st.spinner("🔄 Ranking resumes using TF-IDF..."):
                    ranked_results = rank_resumes(
                        jd_text, resume_texts, resume_names, resume_sources, top_k
                    )

                st.subheader("🏆 Top Matching Candidates (Dataset + Uploaded Resumes)")
                for i, cand in enumerate(ranked_results, start=1):
                    st.markdown("<div class='card'>", unsafe_allow_html=True)
                    st.markdown(f"### #{i} – {cand['Name']}")
                    st.markdown(
                        f"<div class='match-score'>Match Score: {cand['Match %']}%</div>",
                        unsafe_allow_html=True,
                    )
                    st.write(f"**Source:** {cand['Source']}")
                    with st.expander("📄 View Resume Text"):
                        st.text(cand["Raw Text"])
                    st.markdown("</div>", unsafe_allow_html=True)

                st.subheader("📊 Summary Table")
                st.dataframe(
                    pd.DataFrame(ranked_results)[["Name", "Source", "Match %"]]
                )

                # PDF download
                pdf_path = generate_ranking_pdf(ranked_results)
                with open(pdf_path, "rb") as f:
                    st.download_button(
                        "📥 Download Ranked Report as PDF",
                        f,
                        file_name="ranked_resume_report.pdf",
                        mime="application/pdf",
                        use_container_width=True,
                        help="Download the above ranked list as a single PDF report",
                    )

        # -------------------------------
        # MODE 2: EVALUATE UPLOADED RESUMES ONLY
        # -------------------------------
        else:
            if not uploaded_resumes:
                st.error("❌ Please upload at least one resume to evaluate.")
            else:
                st.subheader("🧾 Evaluation of Uploaded Resumes (No Ranking)")
                eval_results = []
                for file in uploaded_resumes:
                    resume_text = extract_uploaded_resume(file)
                    name = file.name.replace(".pdf", "").replace(".txt", "")
                    analysis = analyze_single_resume(jd_text, resume_text, name)
                    eval_results.append(analysis)

                    st.markdown("<div class='card'>", unsafe_allow_html=True)
                    st.markdown(f"### 📄 {analysis['Name']}")
                    st.markdown(
                        f"<div class='match-score'>Match Score: {analysis['Match %']}% — {analysis['Verdict']}</div>",
                        unsafe_allow_html=True,
                    )

                    st.write(
                        f"**Extracted Skills:** "
                        f"{', '.join(analysis['Present Skills']) or 'None detected'}"
                    )
                    if analysis["Missing Skills"]:
                        st.write(
                            f"**Missing Skills (from JD):** "
                            f"{', '.join(analysis['Missing Skills'])}"
                        )
                    else:
                        st.write("**Missing Skills (from JD):** None")

                    with st.expander("📄 View Full Resume Text"):
                        st.text(analysis["Raw Text"])

                    st.markdown("</div>", unsafe_allow_html=True)

                st.info(
                    "✅ Evaluation complete. No ranking or PDF in this mode "
                    "(each resume is independently evaluated)."
                )
else:
    st.info(
        "⬆ Provide JD, choose mode, upload resumes if needed, then click **Run Screening**."
    )
