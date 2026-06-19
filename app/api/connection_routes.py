from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.connection import ConnectionCreate, ConnectionResponse
from app.services import(
    create_connection,
    delete_connection,
    get_connections_by_architecture
)

from app.utils import require_architecture


router = APIRouter(
    tags=["Connections"]
)


@router.post(
    "/architectures/{architecture_id}/connections",
    response_model=ConnectionResponse
)
def create_connection_endpoint(
    architecture_id: int,
    connection: ConnectionCreate,
    db: Session = Depends(get_db)
):
    require_architecture(
        db,
        architecture_id
    )

    return create_connection(
        db,
        architecture_id,
        connection
    )

@router.get(
    "/architectures/{architecture_id}/connections",
    response_model=list[ConnectionResponse]
)
def get_connections(
    architecture_id: int,
    db: Session = Depends(get_db)
):
    require_architecture(
        db,
        architecture_id
    )

    return get_connections_by_architecture(
        db,
        architecture_id
    )

@router.delete(
    "/connections/{connection_id}",
    status_code=204
)
def delete_connection_endpoint(
    connection_id: int,
    db: Session = Depends(get_db)
):
    delete_connection(
        db,
        connection_id
    )