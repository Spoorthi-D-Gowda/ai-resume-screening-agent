<span style="color:#2E86C1; font-weight:700;">AI Resume Screening Agent</span>

![Architecture Diagram](assets\architecture.png)


<span style="color:#1A5276; font-weight:700;">a. Overview</span>

This project is an AI-powered Resume Screening Agent that processes Job Descriptions (JD) and resumes to automatically:

Rank candidates using TF-IDF + Cosine Similarity

Evaluate uploaded resumes individually

Extract skills and identify missing skills

Generate a combined PDF ranking report

The system works fully offline without API limits.

<span style="color:#1A5276; font-weight:700;">b. Features</span>

Paste or upload JD (PDF/TXT)

Upload one or many resumes (PDF/TXT)

Mode 1: Rank dataset resumes + uploaded resumes

Mode 2: Evaluate uploaded resumes individually

Skill extraction + missing-skills detection

Match score using TF-IDF similarity

Download ranked results as a single PDF

Clean and user-friendly Streamlit UI

<span style="color:#1A5276; font-weight:700;">c. Limitations</span>

No semantic embeddings (Gemini quota = 0)

PDF extraction may fail on scanned/image PDFs

Skill extraction uses keyword matching (not NLP-based)

<span style="color:#1A5276; font-weight:700;">d. Tech Stack & APIs Used</span>

<span style="color:#117A65; font-weight:700;">Backend / ML</span>
Scikit-learn (TF-IDF + Cosine Similarity)
Pandas

<span style="color:#117A65; font-weight:700;">PDF Processing</span>
PyPDF2
ReportLab

<span style="color:#117A65; font-weight:700;">UI</span>
Streamlit

<span style="color:#922B21; font-weight:700;">Attempted (but not used due to API limits)</span>

Gemini Embedding Model

ChromaDB Vector Database

LangChain Framework

We attempted Gemini embeddings + ChromaDB, but Google Gemini free-tier embedding quota = 0 requests, so vector DB and LLM explanation pipeline were not possible.
Therefore, TF-IDF approach was used.

<span style="color:#1A5276; font-weight:700;">e. Setup & Run Instructions</span>

1.     python -m venv venv  
    .\venv\Scripts\activate

<span style="font-weight:700;">2. Install Requirements</span>

pip install -r requirements.txt

<span style="font-weight:700;">3. Run the App</span>

streamlit run app.py

<span style="font-weight:700;">4. Dataset Location</span>

Place your resumes.csv inside:

/data/resumes.csv

<span style="color:#1A5276; font-weight:700;">f. Potential Improvements</span>

Add Gemini/OpenAI embeddings (when API quota available)

Add LLM-based explanation for top candidates

Add OCR for scanned/image resumes

Use NER for accurate skill extraction

Add database integration (Firebase / Supabase)

<span style="color:#1A5276; font-weight:700;">Summary</span>

The project follows the challenge requirements, includes two modes, works offline, and avoids API failures.
We attempted to integrate Gemini + ChromaDB, but due to quota limitations, switched to TF-IDF, which works reliably for both ranking and evaluation.