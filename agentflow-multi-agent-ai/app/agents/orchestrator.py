from app.agents.resume_agent import ResumeAgent
from app.agents.research_agent import ResearchAgent
from app.agents.matching_agent import MatchingAgent
from app.agents.career_agent import CareerAssistantAgent

class AgentOrchestrator:
    def __init__(self):
        self.resume_agent = ResumeAgent()
        self.research_agent = ResearchAgent()
        self.matching_agent = MatchingAgent()
        self.career_agent = CareerAssistantAgent()

    def recommend(self, profile):
        query = " ".join([profile.get("preferred_role", "AI Engineer Intern"), " ".join(profile.get("skills", [])), profile.get("location", "Remote"), profile.get("experience_level", "Fresher")])
        retrieved = self.research_agent.run({"query": query, "top_k": 20})
        return self.matching_agent.run({"jobs": retrieved, "skills": profile.get("skills", []), "location": profile.get("location", "Remote"), "preferred_role": profile.get("preferred_role", ""), "experience_level": profile.get("experience_level", "Fresher")})

    def ask(self, payload):
        profile = {"skills": payload.get("skills", []), "location": payload.get("location", "Remote"), "preferred_role": payload.get("preferred_role", "AI Engineer Intern"), "experience_level": "Fresher"}
        jobs = self.recommend(profile)
        return self.career_agent.run({"question": payload.get("question", ""), "jobs": jobs, "top_k": payload.get("top_k", 5)})
