from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas import ComponentCreate, ComponentResponse, ComponentUpdate
from app.services import (
    create_component,
    delete_component,
    get_components_by_architecture,
    update_component,
)
from app.utils import require_architecture


router = APIRouter(
    tags=["Components"]
)


@router.post(
    "/architectures/{architecture_id}/components",
    response_model=ComponentResponse
)
def create_component_endpoint(
    architecture_id: int,
    component: ComponentCreate,
    db: Session = Depends(get_db)
):
    require_architecture(
        db,
        architecture_id
    )

    return create_component(
        db,
        architecture_id,
        component
    )

@router.get(
    "/architectures/{architecture_id}/components",
    response_model=list[ComponentResponse]
)
def get_components(
    architecture_id: int,
    db: Session = Depends(get_db)
):
    require_architecture(
        db,
        architecture_id
    )

    return get_components_by_architecture(
        db,
        architecture_id
    )

@router.patch(
    "/components/{component_id}",
    response_model=ComponentResponse
)
def update_component_endpoint(
    component_id: int,
    component: ComponentUpdate,
    db: Session = Depends(get_db)
):
    return update_component(
        db,
        component_id,
        component
    )

@router.delete(
    "/components/{component_id}",
    status_code=204
)
def delete_component_endpoint(
    component_id: int,
    db: Session = Depends(get_db)
):
    delete_component(db, component_id)