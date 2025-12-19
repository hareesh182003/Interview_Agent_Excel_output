# AI-Integrated ATS & Technical Interviewer

A comprehensive AI-powered platform that automates the recruitment process from Resume Screening to Technical Interviewing and detailed Performance Reporting.

## 🚀 Overview

This application streamlines the hiring process by:
1.  **Scanning Resumes** against Job Descriptions (JD) to calculate match percentages.
2.  **Conducting Voice-Based Technical Interviews** using AI agents that act as professional interviewers.
3.  **Evaluating Candidates** in real-time based on their responses.
4.  **Generating Detailed Reports**, including Excel exports with specific skill ratings and feedback.

## ✨ Key Features

-   **Smart ATS Scanner**: Upload a PDF Resume and JD to get an instant compatibility analysis.
-   **Strict Skill Matching**: The AI Interviewer focuses *only* on skills present in both the JD and the candidate's profile.
-   **Voice-Enabled Interface**: Candidates interact via voice (Speech-to-Text and Text-to-Speech).
-   **Real-time Video**: Includes a camera preview for a realistic interview experience.
-   **Automated Evaluation**: Scores candidates on Technical skills, Communication, and Confidence.
-   **Excel Export**: Download formatted interview reports including matched skills, ratings, strengths, and remarks.

## 🛠️ Tech Stack

-   **Backend**: Python, FastAPI, LangGraph (AI Agents), ChromaDB (Vector Storage).
-   **Frontend**: React, Vite, TailwindCSS, Framer Motion.
-   **AI Services**: LangChain, OpenAI/Gemini (via `llm_service`), Speech Processing.

## 📋 End-to-End Workflow

1.  **Landing Page**:
    *   User clicks "Start Assessment".
    *   (Optional) System Check for Camera/Mic.

2.  **ATS Screening**:
    *   **Action**: Upload `Resume.pdf` and `JobDescription.pdf`.
    *   **System**: Extracts text, identifies `Job Role` and `Matched Skills`.
    *   **Decision**: If Match Score > 60%, an **Admission Token** is issued.

3.  **Interview Initialization**:
    *   The system initializes a secure session using the Admission Token.
    *   The AI Interviewer greets the candidate.

4.  **Technical Interview**:
    *   **Phase 1**: Introduction.
    *   **Phase 2**: Strict Skill Verification. The agent iterates through the *Matched Skills* list, asking specific technical questions for each.
    *   **Interaction**: User speaks, AI listens -> Transcribes -> Responds via Audio.

5.  **Completion & Evaluation**:
    *   Once all skills are covered (or Max Questions reached), the interview ends.
    *   The **Evaluator Agent** analyzes the transcript and scores every answer.
    *   The **Summarizer Agent** compiles the final report.

6.  **Results & Export**:
    *   User is redirected to the **Result Page**.
    *   Displays: Executive Summary, Category Scores, Drill-down analysis.
    *   **Action**: User clicks **"Export Excel"** to download the `xlsx` report.

## ⚙️ Installation & Setup

### Prerequisites
-   Python 3.9+
-   Node.js 16+
-   API Keys (OpenAI/Gemini) configured in `.env`

### 1. Backend Setup
```bash
# Navigate to root directory
python -m venv venv
# Windows
.\venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run Server
uvicorn main:app --reload
# Server runs at http://localhost:8000
```

### 2. Frontend Setup
```bash
# Navigate to frontend directory
cd interview-frontend

# Install packages
npm install

# Run Dev Server
npm run dev
# App runs at http://localhost:5173
```

## 📄 License
Confidential - Enterprise Edition.
