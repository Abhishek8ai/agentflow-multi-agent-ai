from app.services.job_search import JobSearchEngine

def test_search_returns_jobs():
    engine = JobSearchEngine()
    results = engine.search("Python machine learning AI intern", top_k=3)
    assert len(results) == 3
    assert all("retrieval_score" in item for item in results)
