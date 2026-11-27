# AgentFlow AI — Multi-Agent Career Intelligence System

A local-first Python project that analyzes resumes, retrieves relevant sample jobs, ranks opportunities and explains recommendations through four modular agents.

**Free by default:** no paid LLM API key is required. The baseline uses scikit-learn TF-IDF retrieval and transparent Python agents. It is a functional retrieval-and-agent workflow, not a claim that a generative LLM is running locally.

## Features
- PDF/TXT resume parsing and skill extraction
- Candidate profile generation
- Local JSON job index (fictional demo listings)
- TF-IDF retrieval with cosine similarity
- Heuristic ranking by relevance, skills, location and experience
- Resume, Research, Matching and Career Assistant agents
- FastAPI endpoints and Swagger docs
- Streamlit UI
- SQLite profile/search-history persistence
- Pytest tests and Docker setup

## Windows / VS Code quick start
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs

In a second terminal:
```powershell
.\.venv\Scripts\Activate.ps1
streamlit run frontend/streamlit_app.py
```
Open http://localhost:8501

If activation is blocked:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## API
- `GET /health`
- `POST /resume/analyze` — multipart upload, field `file`
- `POST /jobs/recommend`
- `POST /career/ask`

Example recommendation body:
```json
{
  "skills": ["Python", "SQL", "Machine Learning"],
  "preferred_role": "AI Engineer Intern",
  "location": "Bengaluru",
  "experience_level": "Fresher",
  "top_k": 5
}
```

## Tests
```powershell
pytest -q
```

## Docker
```bash
docker build -t agentflow-ai .
docker run --rm -p 8000:8000 agentflow-ai
```

## Architecture
Resume / query → Resume Agent → Research Agent → TF-IDF retrieval → Matching Agent → Career Assistant → ranked results.

## Important limitations
- Demo jobs are fictional, not live vacancies.
- TF-IDF is a lexical retrieval baseline, not a neural embedding model.
- Match percentages are heuristic relevance indicators, not hiring probabilities.
- Resume extraction is best-effort; review the parsed profile.
- Do not commit personal resumes, API keys, databases or sensitive user data.
- A repository upload does not guarantee DBERT milestone approval or stipend eligibility.

## Next improvements
Add permissioned live job ingestion, Sentence Transformers + FAISS/pgvector, labelled relevance evaluation (Precision@K / Recall@K / NDCG@K), authentication, rate limiting, monitoring and optional local LLM integration.

Author: Abhishek Rapolu  
GitHub: https://github.com/Abhishek8ai
