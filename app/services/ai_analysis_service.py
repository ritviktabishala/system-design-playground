from sqlalchemy.orm import Session

from rag.rag_service import RAGService


def generate_ai_analysis(
        db: Session,
        architecture_id: int
):
    service = RAGService()

    return service.analyse_architecture(
        db,
        architecture_id
    )