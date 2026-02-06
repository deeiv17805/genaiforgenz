# 🤖 Career Assistant Chatbot

A Flask-based web chatbot that helps job seekers analyze job descriptions, compare them with their resumes, and receive personalized learning roadmaps to improve missing skills.

---

## 🚀 Features

- Interactive chatbot-style web interface
- Job description summarization
- Semantic skill extraction using NLP (spaCy)
- Resume vs job description comparison
- Identification of missing skills
- Personalized learning roadmaps for improvement
- Works for technical and non-technical roles
- No OpenAI / GPT API required

---

## 🧠 How It Works

1. User pastes a job description into the chatbot
2. User pastes their resume text
3. The chatbot:
   - Summarizes the job description
   - Extracts meaningful skill phrases
   - Compares resume skills with job requirements
   - Identifies missing skills
   - Generates step-by-step learning roadmaps

---

## 🛠 Tech Stack

- Python
- Flask
- spaCy
- NLTK
- HTML, CSS

---

## 📂 Project Structure
career_chatbot/
│
├── app.py
├── nlp_utils.py
├── roadmap.py
├── requirements.txt
│
├── templates/
│ └── chat.html
│
└── static/
└── style.css

## ▶ How to Run the Project

1. Clone the repository
```bash
git clone https://github.com/deeiv17805/genaiforgenz.git
cd genaiforgenz

2. (Optional) Create a virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

3. Install dependencies
pip install flask nltk spacy
python -m spacy download en_core_web_sm

4. Start the chatbot
python app.py

5. Open in browser

🧪 Example Usage
Job Description
We are hiring a Data Analyst with experience in Python, SQL,
data visualization, and communication skills.

Resume
I have worked on Python projects and written SQL queries during my studies.
