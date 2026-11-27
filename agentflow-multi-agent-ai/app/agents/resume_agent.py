from app.agents.base import Agent
from app.services.resume_parser import build_profile

class ResumeAgent(Agent):
    name = "ResumeAgent"
    def run(self, payload):
        return build_profile(payload.get("resume_text", ""))
