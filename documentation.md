# Career Assistant Chatbot – Project Documentation

---

## 1. Introduction

The Career Assistant Chatbot is a web-based NLP application designed to help job seekers analyze job descriptions and compare them with their resumes. The system identifies skill gaps and provides personalized learning roadmaps to help users improve their profiles.

This project focuses on career guidance rather than open-ended conversation.

---

## 2. Problem Statement

Job applicants often face the following problems:
- Difficulty understanding job requirements
- Inability to identify missing skills
- Lack of guidance on how to improve weak areas
- Manual resume analysis is time-consuming

There is a need for an automated system that can analyze job descriptions and resumes intelligently.

---

## 3. Proposed Solution

The proposed system is a chatbot-based web application that:
- Accepts a job description from the user
- Accepts resume text from the user
- Extracts relevant skills from the job description
- Compares resume skills with job requirements
- Identifies missing skills
- Generates personalized learning roadmaps

The system works for both technical and non-technical job roles.

---

## 4. System Architecture

The system follows a modular architecture:

User  
→ Flask Web Interface  
→ NLP Processing  
→ Skill Comparison Engine  
→ Roadmap Generator  
→ Chatbot Output

Each module works independently and communicates through function calls.

---

## 5. Technologies Used

| Component | Technology |
|--------|------------|
| Backend | Python |
| Web Framework | Flask |
| NLP | spaCy, NLTK |
| Frontend | HTML, CSS |
| Server | Flask Development Server |

---

## 6. NLP Approach

### 6.1 Job Description Summarization
- Extractive summarization
- Implemented using NLTK
- Important sentences are selected based on word frequency

### 6.2 Skill Extraction
- Semantic noun phrase extraction using spaCy
- Intelligent filtering to remove filler phrases and job titles
- No predefined skill list is used

### 6.3 Resume Skill Matching
- Partial token-based matching
- Mimics ATS-style resume screening
- Handles different wording styles in resumes

---

## 7. Learning Roadmap Generation

For each missing skill:
- Skill type is inferred (technical / soft skill)
- Job context is inferred from job description
- A step-by-step learning roadmap is generated dynamically

Different skills and job roles produce different roadmaps.

---

## 8. Advantages of the System

- Works for any job role
- No dependency on external AI APIs
- Transparent and explainable logic
- Lightweight and fast
- Easy to extend and deploy

---

## 9. Limitations

- Rule-based NLP has limited understanding
- Requires clean text input
- Does not automatically rewrite resumes

---

## 10. Conclusion

The Career Assistant Chatbot demonstrates how NLP techniques can be used to solve real-world career guidance problems. By combining text processing, semantic analysis, and a chatbot interface, the system provides practical and meaningful assistance to job seekers.

---

## 11. Future Enhancements

- Resume PDF upload and parsing
- Cloud deployment
- Skill confidence scoring
- Integration with advanced language models
