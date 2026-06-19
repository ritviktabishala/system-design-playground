from app.domain import Severity, ComponentType

from app.schemas import Finding, GraphResponse

from app.domain.messages import DATABASE_SPOF


def check_database_spof(
    graph: GraphResponse
) -> list[Finding]:

    database_count = sum(
        1
        for node in graph.nodes
        if node.component_type == ComponentType.DATABASE
    )

    if database_count != 1:
        return []

    return [
        Finding(
            severity=Severity.WARNING,
            message=DATABASE_SPOF
        )
    ]
