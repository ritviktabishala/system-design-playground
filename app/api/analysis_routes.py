from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.analysis import AnalysisResponse
from app.services import(
    analyze_graph,
    build_graph
)

from app.utils import require_architecture

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.analysis import AnalysisResponse
from app.services import(
    analyze_graph,
    build_graph
)

from app.utils import require_architecture

router = APIRouter(
    tags=["Analysis"]
)

@router.get(
    "/architectures/{architecture_id}/analysis",
    response_model=AnalysisResponse
)
def get_architecture_analysis(
    architecture_id: int,
    db: Session = Depends(get_db)
):
    require_architecture(
        db,
        architecture_id
    )

    graph = build_graph(
        db,
        architecture_id
    )

    return analyze_graph(graph)