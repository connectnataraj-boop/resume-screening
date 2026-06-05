# 🤖 AI Resume Screening System

An intelligent resume screening system powered by **LLaMA 3.3 70B** that automatically evaluates candidates against job descriptions using AI.

---

## 📌 Overview

Hiring the right candidate is time-consuming. This system automates the initial screening process by:
- Extracting key details from resumes (PDF)
- Extracting requirements from job descriptions (PDF)
- Evaluating candidate fit using AI
- Returning a structured decision with reasons

---


## ✨ Features

- 📄 **PDF Parsing** — Extracts text from resume and job description PDFs
- 🧠 **AI Extraction** — Pulls structured data (name, skills, experience) from resumes
- 📋 **JD Extraction** — Extracts required skills and experience range from job descriptions
- ✅ **Smart Evaluation** — Evaluates candidate with skill matching (including related skills)
- 🌐 **REST API** — FastAPI backend with `/screening/` endpoint
- 🖥️ **Web UI** — Simple Streamlit interface for uploading resumes

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| LLM | LLaMA 3.3 70B via Groq |
| AI Framework | LangChain |
| Backend API | FastAPI |
| Frontend | Streamlit |
| PDF Processing | PyPDF |
| Data Validation | Pydantic |
| Environment | Python 3.11 |

---

## 📁 Project Structure

Resume-screening/
├── agents/
│   ├── resume_extraction.py      # Extracts details from resume
│   ├── jd_extraction.py          # Extracts details from job description
│   └── candidate_evaluation.py   # Evaluates candidate fit
├── resources/
│   └── job_dis.pdf               # Job description PDF
├── ui/
│   └── app.py                    # Streamlit frontend
├── main.py                       # FastAPI app
├── read_pdf.py                   # PDF reading utility
├── candidate_evaluation_prompt.py# LLM prompt template
├── .env                          # Environment variable template
├── requirements.txt
└── README.md

---

## ⚙️ Setup & Installation

**1. Clone the repository**
```bash
git clone https://github.com/yourusername/resume-screening.git
cd resume-screening
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Set up environment variables**
```bash
cp .env.example .env
```
Add your Groq API key in `.env`: LLAMA_API_KEY=your_groq_api_key_here
Get your free API key at [console.groq.com](https://console.groq.com)

**4. Add your job description**

Place your job description PDF at: resources/job_dis.pdf

---

## ▶️ Running the App

**Start the FastAPI backend:**
```bash
uvicorn main:app --reload
```

**Start the Streamlit frontend** (new terminal):
```bash
streamlit run ui/app.py
```

**Open your browser:**
- Streamlit UI → `http://localhost:8501`
- API docs → `http://localhost:8000/docs`

---

## 📊 How It Works

PDF Resume
↓
pdf_reader()          → extracts raw text
↓
extract_info()        → extracts name, email, skills, experience
↓
jd_extract()          → extracts required skills, experience range
↓
evaluate_candidate()  → LLM evaluates fit
↓
JSON Response         → candidate_status, reason, matched_skills

---

## 📤 Sample Output

```json
{
    "candidate_status": "selected",
    "reason": "The candidate has 8 years of experience which falls within the required range of 5-10 years. They possess 75% of the required skills including Python, Machine Learning, and related frameworks.",
    "matched_skills": ["Python", "SQL", "Machine Learning", "PyTorch"],
    "skills_matched_percentage": "75%",
    "Work_experience": 8
}
```

---

## 🔑 Environment Variables

| Variable | Description |
|---|---|
| `LLAMA_API_KEY` | Your Groq API key |

---

## 📦 Requirements

fastapi
uvicorn
streamlit
langchain
langchain-groq
pypdf
pydantic
python-dotenv
requests

---

## 🙋‍♂️ Author

**S. Nataraj**
AI Engineer | Deep Learning & Gen AI
connectnataraj@outlook.com
Tirupur, Tamil Nadu, India
GitHub: https://github.com/your-username
LinkedIn: https://linkedin.com/in/nataraj-sb-b5a84a3b7

---

## 📄 License

This project is licensed under the MIT License.

---

> *"Built this project from scratch — including all the bugs — and learned more from fixing them than from any tutorial."*

