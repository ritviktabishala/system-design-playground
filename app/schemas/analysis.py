from pydantic import BaseModel
from app.domain import Severity


class Finding(BaseModel):
    severity: Severity
    message: str


class AnalysisResponse(BaseModel):
    findings: list[Finding]