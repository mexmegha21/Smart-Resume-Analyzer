# 📄 Smart Resume Analyzer

Smart Resume Analyzer is a Python and NLP-based web application that analyzes a candidate's resume against a job description and provides a match score, skill comparison, and personalized resume improvement suggestions.

The application helps job seekers understand how well their resume aligns with a particular role and identifies important skills that may be missing from their resume.

---

## 🚀 Features

- 📄 Upload resume in PDF format
- 🔍 Extract text automatically from resumes
- 🧠 Detect technical skills from resume content
- 💼 Extract required skills from job descriptions
- ✅ Identify matching skills
- ❌ Identify missing skills
- 🎯 Calculate skill match percentage
- 📝 Calculate semantic similarity using NLP
- 📊 Generate an overall resume match score
- 💡 Provide resume improvement suggestions
- 📌 Display an analysis summary
- 📥 Download the resume analysis report
- 🖥️ Interactive Streamlit dashboard

---

## 🧠 How It Works

The application follows this workflow:

```text
Resume PDF
    ↓
PDF Text Extraction
    ↓
Resume Skill Extraction
    ↓
                         Job Description
                               ↓
                         Skill Extraction
                               ↓
Resume Skills ─────────→ Skill Comparison
                               ↓
                 Matching & Missing Skills
                               ↓
                    Skill Match Score
                               ↓
             TF-IDF + Cosine Similarity
                               ↓
                   Semantic Match Score
                               ↓
                    Overall Match Score
                               ↓
                Improvement Suggestions
                               ↓
                   Analysis Dashboard