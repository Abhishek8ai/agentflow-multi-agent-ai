from app.agents.base import Agent
from app.services.job_search import JobSearchEngine

class ResearchAgent(Agent):
    name = "ResearchAgent"
    def __init__(self, engine=None):
        self.engine = engine or JobSearchEngine()
    def run(self, payload):
        return self.engine.search(payload.get("query", ""), payload.get("top_k", 10))
