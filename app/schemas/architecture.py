from pydantic import BaseModel
from datetime import datetime


class ArchitectureCreate(BaseModel):
    name: str
    description: str | None = None


class ArchitectureResponse(BaseModel):
    id: int
    name: str
    description: str | None
    created_at: datetime

    model_config = {
        "from_attributes": True
    }

class ArchitectureUpdate(BaseModel):
    name: str | None = None
    description: str| None = None