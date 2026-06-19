from app.schemas import GraphResponse, Finding
from app.domain import ComponentType, Severity
from app.domain.messages import NO_LOAD_BALANCER


def check_load_balancer(
    graph: GraphResponse
) -> list[Finding]:

    has_load_balancer = any(
        node.component_type == ComponentType.LOAD_BALANCER
        for node in graph.nodes
    )

    if has_load_balancer:
        return []

    return [
        Finding(
            severity=Severity.WARNING,
            message=NO_LOAD_BALANCER
        )
    ]