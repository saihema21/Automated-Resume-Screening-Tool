import os
import pdfplumber
import docx

from src.clean_text import clean_resume_text
from src.skill_extraction import extract_skills


# -------------------------------
# TXT FILE EXTRACTION
# -------------------------------

def extract_text_from_txt(file_path):

    with open(file_path, "r", encoding="utf-8") as file:

        text = file.read()

    return text


# -------------------------------
# PDF FILE EXTRACTION
# -------------------------------

def extract_text_from_pdf(file_path):

    text = ""

    with pdfplumber.open(file_path) as pdf:

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:

                text += extracted + " "

    return text


# -------------------------------
# DOCX FILE EXTRACTION
# -------------------------------

def extract_text_from_docx(file_path):

    document = docx.Document(file_path)

    text = ""

    for para in document.paragraphs:

        text += para.text + " "

    return text


# -------------------------------
# MAIN EXTRACTION FUNCTION
# -------------------------------

def extract_resume_text(file_path):

    if file_path.endswith(".txt"):

        return extract_text_from_txt(file_path)

    elif file_path.endswith(".pdf"):

        return extract_text_from_pdf(file_path)

    elif file_path.endswith(".docx"):

        return extract_text_from_docx(file_path)

    else:

        return "Unsupported File Format"


# -------------------------------
# MAIN PROGRAM
# -------------------------------

if __name__ == "__main__":

    resume_folder = "resumes"

    print("\n===== ATS RESUME SCREENING SYSTEM =====\n")

    for file_name in os.listdir(resume_folder):

        file_path = os.path.join(resume_folder, file_name)

        print(f"\nReading Resume: {file_name}")

        # Extract raw text
        extracted_text = extract_resume_text(file_path)

        # Clean text
        cleaned_text = clean_resume_text(extracted_text)

        # Extract skills
        skills = extract_skills(cleaned_text)

        # Display cleaned text
        print("\nCLEANED TEXT:\n")

        print(cleaned_text)

        # Display extracted skills
        print("\nEXTRACTED SKILLS:\n")

        print(skills)

        print("\n" + "=" * 60)