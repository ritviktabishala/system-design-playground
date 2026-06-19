from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas import (
    ArchitectureCreate,
    ArchitectureResponse,
    ArchitectureUpdate,
    GraphResponse,
    ArchitectureSummary
)

from app.database import get_db
from app.services import (
    create_architecture,
    get_all_architectures,
    update_architecture,
    delete_architecture,
    build_graph,
    generate_summary
)

from app.utils import require_architecture

router = APIRouter(
    prefix="/architectures",
    tags=["Architectures"]
)


@router.post(
    "",
    response_model=ArchitectureResponse
)
def create_architecture_endpoint(
    architecture: ArchitectureCreate,
    db: Session = Depends(get_db)
):
    return create_architecture(db, architecture)

@router.get(
    "",
    response_model=list[ArchitectureResponse]
)
def get_architectures(
    db: Session = Depends(get_db)
):
    return get_all_architectures(db)

@router.get(
    "/{architecture_id}",
    response_model=ArchitectureResponse
)
def get_architecture(
    architecture_id: int,
    db: Session = Depends(get_db)
):
    architecture = require_architecture(
        db,
        architecture_id
    )

    return architecture

@router.get(
    "/{architecture_id}/graph",
    response_model=GraphResponse
)
def get_architecture_graph(
    architecture_id: int,
    db: Session = Depends(get_db)
):
    require_architecture(
        db,
        architecture_id
    )

    return build_graph(
        db,
        architecture_id
    )

@router.get(
    "/{architecture_id}/summary",
    response_model=ArchitectureSummary
)
def get_architecture_summary(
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

    return generate_summary(graph)

@router.patch(
    "/{architecture_id}",
    response_model=ArchitectureResponse
)
def update_architecture_endpoint(
    architecture_id: int,
    architecture: ArchitectureUpdate,
    db: Session = Depends(get_db)
):
    return update_architecture(
        db,
        architecture_id,
        architecture
    )

@router.delete(
    "/{architecture_id}",
    status_code=204
)
def delete_architecture_endpoint(
    architecture_id: int,
    db: Session = Depends(get_db)
):
    delete_architecture(
        db, architecture_id
    )