from app.agents.base import Agent

class CareerAssistantAgent(Agent):
    name = "CareerAssistantAgent"
    def run(self, payload):
        jobs = payload.get("jobs", [])[:payload.get("top_k", 5)]
        if not jobs:
            return {"answer": "No close match was found in the local sample dataset. Try broader skills or another location.", "jobs": [], "note": "This local baseline does not call a paid LLM."}
        lines = [f"{i}. {j['title']} at {j['company']} — {j['match_score']}% heuristic match. {j['match_explanation']}." for i, j in enumerate(jobs, 1)]
        return {"answer": "Recommended opportunities based on the supplied profile:\n" + "\n".join(lines), "jobs": jobs, "question": payload.get("question", ""), "note": "Scores are heuristic relevance indicators, not hiring probabilities. Sample listings are fictional."}
