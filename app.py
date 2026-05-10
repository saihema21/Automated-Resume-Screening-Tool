import os
import pandas as pd
import streamlit as st

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.extract_text import extract_resume_text
from src.clean_text import clean_resume_text
from src.skill_extraction import extract_skills


# ------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------

st.set_page_config(
    page_title="Automated Resume Screening Tool",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Automated Resume Screening Tool")

st.write("AI-powered ATS Resume Ranking System")


# ------------------------------------------------
# LOAD JOB DESCRIPTION
# ------------------------------------------------

with open("data/job_description.txt", "r", encoding="utf-8") as file:

    job_description = file.read()

job_description = clean_resume_text(job_description)


# ------------------------------------------------
# PROCESS RESUMES
# ------------------------------------------------

resume_folder = "resumes"

resume_data = []

for file_name in os.listdir(resume_folder):

    file_path = os.path.join(resume_folder, file_name)

    extracted_text = extract_resume_text(file_path)

    cleaned_text = clean_resume_text(extracted_text)

    skills = extract_skills(cleaned_text)

    resume_data.append({
        "Resume_Name": file_name,
        "Skills": ", ".join(skills),
        "Cleaned_Text": cleaned_text
    })


# ------------------------------------------------
# TF-IDF VECTORIZATION
# ------------------------------------------------

documents = [job_description]

for resume in resume_data:

    documents.append(resume["Cleaned_Text"])

vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(documents)


# ------------------------------------------------
# COSINE SIMILARITY
# ------------------------------------------------

job_vector = tfidf_matrix[0]

resume_vectors = tfidf_matrix[1:]

similarity_scores = cosine_similarity(job_vector, resume_vectors)


# ------------------------------------------------
# SCORE CALCULATION
# ------------------------------------------------

for index, resume in enumerate(resume_data):

    score = round(similarity_scores[0][index] * 100, 2)

    resume["Score"] = score

    if score >= 50:

        resume["Decision"] = "Shortlisted"

    else:

        resume["Decision"] = "Rejected"


# ------------------------------------------------
# RANKING
# ------------------------------------------------

ranked_resumes = sorted(
    resume_data,
    key=lambda x: x["Score"],
    reverse=True
)


# ------------------------------------------------
# DATAFRAME
# ------------------------------------------------

df = pd.DataFrame(ranked_resumes)

display_df = df[[
    "Resume_Name",
    "Skills",
    "Score",
    "Decision"
]]


# ------------------------------------------------
# DISPLAY TABLE
# ------------------------------------------------

st.subheader("📊 Candidate Ranking Results")

st.dataframe(
    display_df,
    use_container_width=True
)


# ------------------------------------------------
# DOWNLOAD BUTTON
# ------------------------------------------------

csv = display_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Ranking Report",
    data=csv,
    file_name="ranked_candidates.csv",
    mime="text/csv"
)


# ------------------------------------------------
# SHORTLIST SECTION
# ------------------------------------------------

st.subheader("✅ Shortlisted Candidates")

shortlisted = display_df[
    display_df["Decision"] == "Shortlisted"
]

st.dataframe(
    shortlisted,
    use_container_width=True
)


# ------------------------------------------------
# REJECTED SECTION
# ------------------------------------------------

st.subheader("❌ Rejected Candidates")

rejected = display_df[
    display_df["Decision"] == "Rejected"
]

st.dataframe(
    rejected,
    use_container_width=True
)