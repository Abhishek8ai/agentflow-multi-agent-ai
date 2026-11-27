from app.agents.base import Agent
from app.services.ranking import rank_jobs

class MatchingAgent(Agent):
    name = "MatchingAgent"
    def run(self, payload):
        return rank_jobs(payload.get("jobs", []), payload.get("skills", []), payload.get("location", "Remote"), payload.get("preferred_role", ""), payload.get("experience_level", "Fresher"))
