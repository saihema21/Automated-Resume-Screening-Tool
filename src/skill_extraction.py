import pandas as pd

from src.clean_text import clean_resume_text


# -----------------------------------
# LOAD SKILLS DATASET
# -----------------------------------

skills_df = pd.read_csv("data/skills.csv")

skills_list = skills_df["Skill"].dropna().tolist()

skills_list = [skill.lower() for skill in skills_list]


# -----------------------------------
# SKILL EXTRACTION FUNCTION
# -----------------------------------

def extract_skills(text):

    text = clean_resume_text(text)

    found_skills = []

    for skill in skills_list:

        if skill in text:

            found_skills.append(skill)

    return found_skills


# -----------------------------------
# TESTING
# -----------------------------------

if __name__ == "__main__":

    sample_resume = """
    John Doe

    Skills:
    Python, SQL, Excel, Power BI,
    Machine Learning, Pandas, NumPy

    Experience:
    2 years Data Analyst
    """

    extracted_skills = extract_skills(sample_resume)

    print("\n===== EXTRACTED SKILLS =====\n")

    print(extracted_skills)