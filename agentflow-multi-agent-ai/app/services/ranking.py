def rank_jobs(jobs, skills, location="Remote", preferred_role="", experience_level="Fresher"):
    candidate_skills = {s.lower() for s in skills}
    ranked = []
    for job in jobs:
        job_skills = {s.lower() for s in job.get("skills", [])}
        overlap = len(candidate_skills & job_skills) / max(len(candidate_skills), 1)
        job_location = job.get("location", "").lower()
        location_match = location.lower() in job_location or "remote" in job_location
        role_text = (preferred_role + " " + job.get("title", "")).lower()
        role_score = 1.0 if any(x in role_text for x in ["engineer", "developer", "analyst", "intern"]) else 0.5
        exp_score = 1.0 if experience_level.lower() in job.get("experience_level", "fresher").lower() else 0.6
        semantic = float(job.get("retrieval_score", 0.0))
        score = 0.45 * semantic + 0.30 * overlap + 0.15 * float(location_match) + 0.05 * role_score + 0.05 * exp_score
        matched = sorted(candidate_skills & job_skills)
        reasons = []
        if matched:
            reasons.append("matching skills: " + ", ".join(matched))
        if location_match:
            reasons.append("location preference is compatible")
        if not reasons:
            reasons.append("retrieved from job description; review requirements manually")
        ranked.append({**job, "skill_overlap": round(overlap, 4), "location_match": bool(location_match), "match_score": round(score * 100, 2), "match_explanation": "; ".join(reasons)})
    return sorted(ranked, key=lambda x: x["match_score"], reverse=True)
