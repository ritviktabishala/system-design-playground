from pydantic import BaseModel

class Score(BaseModel):
    score: int
    reason: str

class AIAnalysisResponse(BaseModel):
    summary: str
    strengths: list[str]
    risks: list[str]
    recommendations: list[str]

    scalability: Score
    reliability: Score