from pydantic import BaseModel

from app.domain import ComponentType


class ComponentCreate(BaseModel):
    name: str
    component_type: ComponentType


class ComponentResponse(BaseModel):
    id: int
    architecture_id: int
    name: str
    component_type: ComponentType

    model_config = {
        "from_attributes": True
    }

class ComponentUpdate(BaseModel):
    name: str | None = None
    component_type: ComponentType | None = None