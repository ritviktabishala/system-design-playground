from sqlalchemy.orm import Session
from collections import Counter

from app.schemas import ArchitectureSummary, GraphResponse

from app.domain import ComponentType


def generate_summary(
    graph: GraphResponse
) -> ArchitectureSummary:

    counts = Counter(
        node.component_type
        for node in graph.nodes
    )

    return ArchitectureSummary(
        total_components=len(graph.nodes),
        total_connections=len(graph.edges),

        load_balancers=counts[
            ComponentType.LOAD_BALANCER
        ],

        api_servers=counts[
            ComponentType.API_SERVER
        ],

        databases=counts[
            ComponentType.DATABASE
        ],

        caches=counts[
            ComponentType.CACHE
        ],

        message_queues=counts[
            ComponentType.MESSAGE_QUEUE
        ],

        cdns=counts[
            ComponentType.CDN
        ],

        storages=counts[
            ComponentType.STORAGE
        ]
    )