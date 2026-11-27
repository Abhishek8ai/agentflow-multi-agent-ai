from pydantic import BaseModel, Field
from typing import List, Optional

class CandidateProfile(BaseModel):
    name: Optional[str] = None
    skills: List[str] = Field(default_factory=list)
    preferred_role: str = "Software Engineer Intern"
    location: str = "Remote"
    experience_level: str = "Fresher"

class RecommendRequest(CandidateProfile):
    top_k: int = Field(default=5, ge=1, le=20)

class CareerAskRequest(BaseModel):
    question: str
    skills: List[str] = Field(default_factory=list)
    location: str = "Remote"
    preferred_role: str = "AI Engineer Intern"
    top_k: int = Field(default=5, ge=1, le=20)
