from fastapi import FastAPI, UploadFile, File, HTTPException
from app.models import RecommendRequest, CareerAskRequest
from app.services.resume_parser import extract_text, build_profile
from app.agents.orchestrator import AgentOrchestrator
from app.database import init_db, save_profile, save_search

app = FastAPI(title="AgentFlow AI", description="Local-first multi-agent career intelligence system", version="1.0.0")
orchestrator = AgentOrchestrator()

@app.on_event("startup")
def startup():
    init_db()

@app.get("/")
def root():
    return {"name": "AgentFlow AI", "docs": "/docs", "health": "/health"}

@app.get("/health")
def health():
    return {"status": "ok", "llm_mode": "local-no-paid-api", "retrieval": "TF-IDF"}

@app.post("/resume/analyze")
async def analyze_resume(file: UploadFile = File(...)):
    try:
        text = extract_text(file.filename or "resume.txt", await file.read())
        return {"profile": build_profile(text), "message": "Review extracted details before using them."}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@app.post("/jobs/recommend")
def recommend(request: RecommendRequest):
    profile = request.model_dump(exclude={"top_k"})
    save_profile(request)
    jobs = orchestrator.recommend(profile)[:request.top_k]
    save_search(request.preferred_role + " " + " ".join(request.skills), len(jobs))
    return {"count": len(jobs), "recommendations": jobs}

@app.post("/career/ask")
def career_ask(request: CareerAskRequest):
    result = orchestrator.ask(request.model_dump())
    save_search(request.question, len(result.get("jobs", [])))
    return result
