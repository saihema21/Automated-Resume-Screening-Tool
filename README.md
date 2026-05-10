# 📄 Automated Resume Screening Tool

An AI-powered ATS (Applicant Tracking System) Resume Screening Tool built using Python, NLP, Machine Learning, and Streamlit.

This project simulates how modern HR Tech platforms and ATS systems automatically screen resumes, extract skills, compare candidates with job descriptions, rank applicants, and shortlist the best profiles based on similarity scores.

---

# 🚀 Project Overview

Recruiters and HR teams receive hundreds of resumes for a single job role. Manually reviewing every resume is time-consuming and inefficient.

This project automates the resume screening process using:

- Resume Text Extraction
- NLP Text Cleaning
- Skill Extraction
- TF-IDF Vectorization
- Cosine Similarity Matching
- Resume Ranking
- Candidate Shortlisting
- Interactive Streamlit Dashboard

The system supports TXT, PDF, and DOCX resumes.

---

# 🎯 Problem Statement

Traditional hiring processes require recruiters to manually analyze resumes against job descriptions.

This project solves that problem by:

✅ Automatically extracting resume text  
✅ Detecting technical skills  
✅ Matching resumes with job descriptions  
✅ Ranking candidates using ML algorithms  
✅ Generating shortlist reports  
✅ Providing an ATS-style recruiter dashboard

---

# 🧠 Industry Relevance

Modern ATS systems are widely used in:

- HR Tech Platforms
- Recruitment Companies
- Enterprise Hiring Systems
- Campus Placement Automation
- Talent Analytics Platforms

This project demonstrates practical applications of:

- NLP
- Machine Learning
- Information Retrieval
- HR Automation
- Resume Parsing
- Candidate Ranking Systems

---

# ⚙️ Tech Stack

## Programming Language
- Python

## Libraries Used
- Pandas
- NumPy
- Scikit-learn
- pdfplumber
- python-docx
- Streamlit

## ML/NLP Concepts
- TF-IDF Vectorization
- Cosine Similarity
- Text Cleaning
- Keyword Extraction
- Resume Matching

---

# 📂 Project Structure

```bash
Automated-Resume-Screening-Tool/
│
├── resumes/
│   ├── resume1.txt
│   ├── resume2.txt
│   ├── resume3.txt
│   ├── resume4.txt
│   ├── resume5.txt
│   ├── resume1.docx
│   └── resume1.pdf
│
├── data/
│   ├── skills.csv
│   └── job_description.txt
│
├── outputs/
│   ├── ranked_candidates.csv
│   └── shortlisted_candidates.csv
│
├── images/
│   ├── termina1_output1.png
│   ├── termina1_output2.png
│   ├── termina1_output3.png
│   ├── termina1_output4.png
│   ├── termina1_output5.png
│   ├── dashboard1.png
│   ├── dashboard2.png
│   └── dashboard3.png
│
├── src/
│   ├── __init__.py
│   ├── clean_text.py
│   ├── extract_text.py
│   ├── skill_extraction.py
│   └── resume_matching.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🔍 Features

✅ Resume Text Extraction (TXT, PDF, DOCX)  
✅ NLP-Based Text Cleaning  
✅ Skill Extraction Engine  
✅ ATS Keyword Matching  
✅ TF-IDF Vectorization  
✅ Cosine Similarity Resume Scoring  
✅ Resume Ranking System  
✅ Candidate Shortlisting  
✅ CSV Report Generation  
✅ Interactive Streamlit Dashboard

---

# 🛠️ Installation Guide

## Clone Repository

```bash
git clone https://github.com/your-username/Automated-Resume-Screening-Tool.git
```

## Navigate to Project Folder

```bash
cd Automated-Resume-Screening-Tool
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Resume Matching System

```bash
python src/resume_matching.py
```

---

# 🌐 Run Streamlit Dashboard

```bash
streamlit run app.py
```

Open browser:

```bash
http://localhost:8501
```

---

# 📊 Machine Learning Workflow

```text
Resume Upload
      ↓
Text Extraction
      ↓
Text Cleaning
      ↓
Skill Extraction
      ↓
TF-IDF Vectorization
      ↓
Cosine Similarity
      ↓
Resume Scoring
      ↓
Candidate Ranking
      ↓
Shortlisting
      ↓
Dashboard Visualization
```

---

# 📈 Sample Output

| Resume | Score | Decision |
|--------|--------|-----------|
| resume4.txt | 91.23 | Shortlisted |
| resume1.txt | 88.45 | Shortlisted |
| resume2.txt | 61.32 | Shortlisted |
| resume5.txt | 35.10 | Rejected |
| resume3.txt | 22.55 | Rejected |

---

# 📸 Project Screenshots

## 🔹 Terminal Outputs

### Resume Extraction & Cleaning
![Terminal Output 1](images/termina1_output1.png)

### Skill Extraction
![Terminal Output 2](images/termina1_output2.png)

### Resume Matching Results
![Terminal Output 3](images/termina1_output3.png)

### Ranking Output
![Terminal Output 4](images/termina1_output4.png)

### CSV Report Generation
![Terminal Output 5](images/termina1_output5.png)

---

## 🔹 Streamlit Dashboard

### ATS Dashboard
![Dashboard 1](images/dashboard1.png)

### Candidate Ranking
![Dashboard 2](images/dashboard2.png)

### Shortlisted Candidates
![Dashboard 3](images/dashboard3.png)

---

# 📁 Generated Reports

The system automatically generates:

- ranked_candidates.csv
- shortlisted_candidates.csv

inside the `outputs/` folder.

---

# 🎓 Learning Outcomes

Through this project, I learned:

- NLP preprocessing techniques
- Resume parsing
- ATS workflow simulation
- TF-IDF vectorization
- Cosine similarity matching
- Skill extraction systems
- Machine learning ranking logic
- Streamlit dashboard development
- CSV report automation
- GitHub project management

---

# 💡 Future Improvements

- Deep Learning Resume Matching
- Semantic Search using Transformers
- FastAPI Backend
- Recruiter Authentication
- Resume Upload via Dashboard
- Real-Time Database Integration
- Interview Recommendation Engine
- Explainable AI Scoring

---

# 👨‍💻 Author

S. Hemalatha

Developed as an industry-oriented Python + NLP + Machine Learning project for ATS Resume Screening simulation.

---

# ⭐ Conclusion

This project demonstrates how AI and NLP can automate resume screening and candidate ranking processes used in modern recruitment systems.

It combines:

- Python Development
- Machine Learning
- NLP
- Automation
- HR Tech Concepts
- Dashboard Development

into one practical industry-ready application.