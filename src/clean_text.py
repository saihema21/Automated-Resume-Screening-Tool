import re


# ---------------------------------
# TEXT CLEANING FUNCTION
# ---------------------------------

def clean_resume_text(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove special characters and punctuation
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    # Remove leading and trailing spaces
    text = text.strip()

    return text


# ---------------------------------
# TESTING SECTION
# ---------------------------------

if __name__ == "__main__":

    sample_text = """
    John Doe!!!

    Skills:
    Python, SQL, Excel, Power BI.

    Experience:
    2+ years Data Analyst.
    """

    cleaned_text = clean_resume_text(sample_text)

    print("\n===== CLEANED TEXT =====\n")

    print(cleaned_text)