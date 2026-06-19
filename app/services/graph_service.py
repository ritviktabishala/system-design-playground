from sqlalchemy.orm import Session

from app.models import Component, Connection

from app.schemas import GraphNode, GraphEdge, GraphResponse

def get_graph_nodes(
    db: Session,
    architecture_id: int
) -> list[GraphNode]:

    components = (
        db.query(Component)
        .filter(
            Component.architecture_id == architecture_id
        )
        .all()
    )

    nodes = [
        GraphNode(
            id=component.id,
            name=component.name,
            component_type=component.component_type
        )
        for component in components
    ]
    
    return nodes

def get_graph_edges(
    db: Session,
    architecture_id: int
) -> list[GraphEdge]:

    connections = (
        db.query(Connection)
        .filter(
            Connection.architecture_id == architecture_id
        )
        .all()
    )

    edges = [
        GraphEdge(
            id = connection.id,
            source=connection.source_component_id,
            target=connection.target_component_id
        )
        for connection in connections
    ]
    
    return edges
    


def build_graph(
    db: Session,
    architecture_id: int
) -> GraphResponse:
    
    nodes = get_graph_nodes(db, architecture_id)
    edges = get_graph_edges(db, architecture_id)

    return GraphResponse(
        nodes=nodes,
        edges=edges
    )