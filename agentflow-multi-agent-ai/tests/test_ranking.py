from app.services.ranking import rank_jobs

def test_rank_jobs_prefers_skill_overlap():
    jobs = [
        {"title":"Python Intern","company":"A","location":"Bengaluru","skills":["Python","SQL"],"retrieval_score":0.7},
        {"title":"Designer","company":"B","location":"Delhi","skills":["Figma"],"retrieval_score":0.2}
    ]
    ranked = rank_jobs(jobs, ["Python","SQL"], "Bengaluru", "Python Intern", "Fresher")
    assert ranked[0]["company"] == "A"
    assert 0 <= ranked[0]["match_score"] <= 100
