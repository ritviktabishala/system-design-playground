from app.schemas import AnalysisResponse, GraphResponse
from app.analysis import(
    check_load_balancer,
    check_cache,
    check_database_spof,
    check_message_queue
    )

RULES = [
    check_load_balancer,
    check_cache,
    check_database_spof,
    check_message_queue,
]

def analyze_graph(
    graph: GraphResponse
) -> AnalysisResponse:

    findings = []

    for rule in RULES:
        findings.extend(rule(graph))

    return AnalysisResponse(
        findings=findings
    )