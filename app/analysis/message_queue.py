from app.domain import Severity, ComponentType
from app.domain.messages import NO_MESSAGE_QUEUE

from app.schemas import Finding, GraphResponse


def check_message_queue(
    graph: GraphResponse
) -> list[Finding]:

    has_queue = any(
        node.component_type == ComponentType.MESSAGE_QUEUE
        for node in graph.nodes
    )

    if has_queue:
        return []

    return [
        Finding(
            severity=Severity.INFO,
            message=NO_MESSAGE_QUEUE
        )
    ]