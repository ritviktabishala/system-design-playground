from pydantic import BaseModel


class ConnectionCreate(BaseModel):
    source_component_id: int
    target_component_id: int


class ConnectionResponse(BaseModel):
    id: int
    architecture_id: int
    source_component_id: int
    target_component_id: int

    model_config = {
        "from_attributes": True
    }