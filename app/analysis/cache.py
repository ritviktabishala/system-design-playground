from app.domain import ComponentType, Severity
from app.schemas import Finding, GraphResponse
from app.domain.messages import NO_CACHE


def check_cache(
    graph: GraphResponse
) -> list[Finding]:

    has_cache = any(
        node.component_type == ComponentType.CACHE
        for node in graph.nodes
    )

    if has_cache:
        return []

    return [
        Finding(
            severity=Severity.WARNING,
            message = NO_CACHE
        )
    ]