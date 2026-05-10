import os
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.extract_text import extract_resume_text
from src.clean_text import clean_resume_text
from src.skill_extraction import extract_skills
# --------------------------------------
# LOAD JOB DESCRIPTION
# --------------------------------------

with open("data/job_description.txt", "r", encoding="utf-8") as file:

    job_description = file.read()

job_description = clean_resume_text(job_description)


# --------------------------------------
# PROCESS RESUMES
# --------------------------------------

resume_folder = "resumes"

resume_data = []

for file_name in os.listdir(resume_folder):

    file_path = os.path.join(resume_folder, file_name)

    # Extract text
    extracted_text = extract_resume_text(file_path)

    # Clean text
    cleaned_text = clean_resume_text(extracted_text)

    # Extract skills
    skills = extract_skills(cleaned_text)

    resume_data.append({
        "Resume_Name": file_name,
        "Cleaned_Text": cleaned_text,
        "Skills": ", ".join(skills)
    })


# --------------------------------------
# TF-IDF VECTORIZATION
# --------------------------------------

documents = [job_description]

for resume in resume_data:

    documents.append(resume["Cleaned_Text"])

vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(documents)


# --------------------------------------
# COSINE SIMILARITY
# --------------------------------------

job_vector = tfidf_matrix[0]

resume_vectors = tfidf_matrix[1:]

similarity_scores = cosine_similarity(job_vector, resume_vectors)


# --------------------------------------
# SCORE CALCULATION
# --------------------------------------

for index, resume in enumerate(resume_data):

    score = round(similarity_scores[0][index] * 100, 2)

    resume["Score"] = score

    if score >= 50:

        resume["Decision"] = "Shortlisted"

    else:

        resume["Decision"] = "Rejected"


# --------------------------------------
# RANKING
# --------------------------------------

ranked_resumes = sorted(
    resume_data,
    key=lambda x: x["Score"],
    reverse=True
)


# --------------------------------------
# DATAFRAME
# --------------------------------------

df = pd.DataFrame(ranked_resumes)


# --------------------------------------
# DISPLAY RESULTS
# --------------------------------------

print("\n===== ATS RESUME MATCHING RESULTS =====\n")

print(df[[
    "Resume_Name",
    "Skills",
    "Score",
    "Decision"
]])


# --------------------------------------
# SAVE OUTPUTS
# --------------------------------------

os.makedirs("outputs", exist_ok=True)

df.to_csv(
    "outputs/ranked_candidates.csv",
    index=False
)

shortlisted_df = df[df["Decision"] == "Shortlisted"]

shortlisted_df.to_csv(
    "outputs/shortlisted_candidates.csv",
    index=False
)

print("\nReports Generated Successfully!")

print("\nSaved Files:")

print("outputs/ranked_candidates.csv")

print("outputs/shortlisted_candidates.csv")