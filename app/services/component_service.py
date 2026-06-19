from app.schemas import ComponentCreate, ComponentUpdate
from app.models.component import Component
from sqlalchemy.orm import Session

from fastapi import HTTPException


def create_component(
    db: Session,
    architecture_id: int,
    data: ComponentCreate
) -> Component:
    
    existing_component = (
        db.query(Component)
        .filter(
            Component.architecture_id == architecture_id,
            Component.name == data.name
        )
        .first()
    )

    if existing_component:
        raise HTTPException(
            status_code=409,
            detail="Component name already exists in this architecture"
        )

    component = Component(
        architecture_id=architecture_id,
        name=data.name,
        component_type=data.component_type
    )

    db.add(component)
    db.commit()
    db.refresh(component)

    return component

def delete_component(
    db: Session,
    component_id: int
):
    component = (
        db.query(Component)
        .filter(
            Component.id == component_id
        )
        .first()
    )

    if component is None:
        raise HTTPException(
            status_code=404,
            detail="Component not found"
        )

    db.delete(component)
    db.commit()

def get_components_by_architecture(
    db: Session,
    architecture_id: int
):
    return (
        db.query(Component)
        .filter(
            Component.architecture_id
            == architecture_id
        )
        .all()
    )

def update_component(
    db: Session,
    component_id: int,
    data: ComponentUpdate
):
    component = (
        db.query(Component)
        .filter(
            Component.id == component_id
        )
        .first()
    )

    if component is None:
        raise HTTPException(
            status_code=404,
            detail="Component not found"
        )
    
    existing_component = (
        db.query(Component)
        .filter(
            Component.architecture_id
            == component.architecture_id,

            Component.name == data.name,

            Component.id != component.id
        )
        .first()
    )
    
    if existing_component is not None:
        raise HTTPException(
            status_code=409,
            detail="Component name already exists"
        )

    if data.name is not None:
        component.name = data.name
    if data.component_type is not None:
        component.component_type = data.component_type
    
    db.commit()
    db.refresh(component)

    return component