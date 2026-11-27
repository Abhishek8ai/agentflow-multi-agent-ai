# AgentFlow AI – Multi-Agent Career Intelligence System

<p align="center">
  <strong>An intelligent, multi-agent career assistance platform for resume analysis, job discovery, skill matching, and personalized career guidance.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi" alt="FastAPI">
  <img src="https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/Scikit--learn-ML-orange?logo=scikitlearn" alt="Scikit-learn">
  <img src="https://img.shields.io/badge/Database-SQLite-blue" alt="SQLite">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="License">
</p>

---

## 1. Project Overview

AgentFlow AI is a multi-agent career intelligence system designed to simplify the job search and career development process.

Traditional job searching often requires candidates to manually analyze resumes, search multiple job platforms, compare job requirements, and identify missing skills.

AgentFlow AI brings these activities together through a modular multi-agent workflow.

The platform uses specialized agents to analyze resumes, retrieve relevant job information, match candidate skills with job requirements, and provide career guidance.

The project follows a local-first architecture and uses machine learning and information retrieval techniques without requiring a paid LLM API.

## 2. Problem Statement

Job seekers frequently face challenges such as:

- Difficulty identifying suitable job opportunities.
- Lack of understanding of resume strengths and weaknesses.
- Difficulty comparing their skills with job requirements.
- Limited awareness of missing technical skills.
- Time-consuming manual job searching.

AgentFlow AI aims to address these challenges through an integrated career assistance platform.

## 3. Key Features

- **Resume Analysis:** Upload and extract information from PDF or TXT resumes.
- **Job Research:** Retrieve relevant job information from the available job dataset.
- **Intelligent Job Matching:** Compare candidate skills with job requirements.
- **Job Ranking:** Rank opportunities using relevance-based scoring.
- **Career Assistance:** Provide career-related guidance.
- **REST API:** Access backend functionality through FastAPI.
- **Data Persistence:** Store application information using SQLite.
- **Interactive Interface:** Access features through a Streamlit frontend.
- **Local-First Processing:** Run the core workflow without paid AI API credentials.

## 4. Multi-Agent Architecture

AgentFlow AI consists of four specialized agents.

| Agent | Responsibility |
|---|---|
| Resume Agent | Extracts and analyzes resume information. |
| Research Agent | Retrieves relevant job information. |
| Matching Agent | Compares candidate skills with job requirements and ranks opportunities. |
| Career Assistant | Provides career guidance based on available information. |

### Workflow

1. The user uploads a resume.
2. The Resume Agent extracts relevant information.
3. The Research Agent retrieves available job opportunities.
4. The Matching Agent evaluates candidate-job relevance.
5. The Career Assistant provides career guidance.
6. Results are presented to the user.

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend REST API |
| Streamlit | Interactive frontend |
| Scikit-learn | TF-IDF and similarity-based matching |
| SQLite | Database |
| PyPDF | PDF resume extraction |
| Pydantic | Data validation |
| Pytest | Automated testing |
| Uvicorn | ASGI server |

## 6. Project Structure

```text
agentflow-multi-agent-ai/
│
├── app/
│   ├── agents/
│   │   ├── base.py
│   │   ├── resume_agent.py
│   │   ├── research_agent.py
│   │   ├── matching_agent.py
│   │   └── career_assistant.py
│   │
│   ├── main.py
│   ├── database.py
│   └── ...
│
├── frontend/
│
├── data/
│   └── jobs.json
│
├── tests/
│
├── docs/
│
├── .github/
│   └── workflows/
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

*Note: This is an illustrative overview. Refer to the actual repository for the complete file structure.*

## 7. Installation and Setup

### Prerequisites

- Python 3.10 or later, subject to package compatibility.
- Git
- Visual Studio Code (recommended).

### Step 1: Clone the repository

```bash
git clone https://github.com/Abhishek8ai/agentflow-multi-agent-ai.git
```

### Step 2: Navigate into the project

```bash
cd agentflow-multi-agent-ai
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 8. Running the Application

AgentFlow AI uses a backend and frontend architecture.

### Start the Backend

Open the first terminal:

```bash
python -m uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

Health endpoint:

```text
http://127.0.0.1:8000/health
```

### Start the Frontend

Open a second terminal, activate the same virtual environment, and run the Streamlit entry-point file.

For example, if the frontend entry point is `frontend/app.py`:

```bash
streamlit run frontend/app.py
```

The actual frontend filename should be verified in the repository before running this command.

## 9. Testing

Run the automated tests using:

```bash
python -m pytest -v
```

This executes the available test suite and reports passed or failed tests.

## 10. API Documentation

The backend exposes REST API functionality through FastAPI.

After starting the backend, access:

- Swagger UI: `http://127.0.0.1:8000/docs`
- Health Check: `http://127.0.0.1:8000/health`

The Swagger interface allows developers to inspect and test the available API endpoints.

## 11. Machine Learning and Matching Approach

The project uses information retrieval and machine learning techniques to compare candidate profiles with job descriptions.

**TF-IDF (Term Frequency–Inverse Document Frequency)** converts text into numerical feature vectors.

**Cosine Similarity** measures the similarity between candidate and job-description vectors.

These techniques help identify relevant job opportunities based on textual relevance.

The matching score is a relevance indicator, not a probability of getting hired.

## 12. Future Enhancements

- Integration with open-source LLMs.
- Advanced semantic search using neural embeddings.
- Retrieval-Augmented Generation (RAG).
- Live job data integrations.
- Advanced resume improvement recommendations.
- Interview preparation assistant.
- Personalized learning roadmaps.
- Model evaluation and agent performance monitoring.
- Cloud deployment and scalable infrastructure.

## 13. Project Goals

The main goals of AgentFlow AI are:

1. Simplify resume analysis.
2. Improve job discovery.
3. Automate candidate-job matching.
4. Provide personalized career assistance.
5. Demonstrate modular multi-agent system architecture.
6. Build a practical AI application using Python and machine learning.

## 14. Developer

**Abhishek Rapolu**

GitHub: [Abhishek8ai](https://github.com/Abhishek8ai)

Project Repository: [AgentFlow Multi-Agent AI](https://github.com/Abhishek8ai/agentflow-multi-agent-ai)

## 15. License

This project is licensed under the MIT License. See the `LICENSE` file for details, if included in the repository.

---

<p align="center">
  <strong>AgentFlow AI – Connecting Skills, Opportunities, and Careers.</strong>
</p>
