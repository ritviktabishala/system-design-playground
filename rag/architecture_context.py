from app.schemas import (
    GraphResponse,
    ArchitectureSummary,
    AnalysisResponse
)


def generate_architecture_context(
    graph: GraphResponse,
    summary: ArchitectureSummary,
    analysis: AnalysisResponse
) -> str:

    components = [
        f"- {node.name} ({node.component_type.value})"
        for node in graph.nodes
    ]
    components_str = "\n".join(components)

    node_lookup = {
        node.id: node.name
        for node in graph.nodes
    }

    connections = []

    for edge in graph.edges:
        source = node_lookup.get(
            edge.source,
            f"Unknown_{edge.source}"
        )

        target = node_lookup.get(
            edge.target,
            f"Unknown_{edge.target}"
        )

        connections.append(
            f"- {source} -> {target}"
        )

    connections_str = (
        "\n".join(connections)
        if connections
        else "- No connections"
    )

    if analysis.findings:
        findings_str = "\n".join(
            f"- {finding.severity.value.upper()}: {finding.message}"
            for finding in analysis.findings
        )
    else:
        findings_str = "- No issues detected by rule engine."

    derived_facts = []

    if summary.load_balancers > 0:
        derived_facts.append(
            "- Load balancing is present."
        )

    if summary.databases == 1:
        derived_facts.append(
            "- Single database instance detected."
        )

    if summary.caches == 0:
        derived_facts.append(
            "- No cache layer detected."
        )

    if summary.message_queues == 0:
        derived_facts.append(
            "- No asynchronous processing layer detected."
        )

    if summary.cdns == 0:
        derived_facts.append(
            "- No CDN detected."
        )

    derived_facts_str = (
        "\n".join(derived_facts)
        if derived_facts
        else "- No notable architectural facts detected."
    )

    return f"""
Architecture Overview

Components:
{components_str}

Architecture Topology:
{connections_str}

Statistics:
- Total Components: {summary.total_components}
- Total Connections: {summary.total_connections}

- Load Balancers: {summary.load_balancers}
- API Servers: {summary.api_servers}
- Databases: {summary.databases}
- Caches: {summary.caches}
- Message Queues: {summary.message_queues}
- CDNs: {summary.cdns}
- Storage Services: {summary.storages}

Derived Facts:
{derived_facts_str}

Rule Engine Findings:
{findings_str}
""".strip()