from pydantic import BaseModel
from app.domain import ComponentType


class GraphNode(BaseModel):
    id: int
    name: str
    component_type: ComponentType


class GraphEdge(BaseModel):
    id: int
    source: int
    target: int


class GraphResponse(BaseModel):
    nodes: list[GraphNode]
    edges: list[GraphEdge]