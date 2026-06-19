from app.models import Architecture
from sqlalchemy.orm import Session
from app.schemas import ArchitectureUpdate

from fastapi import HTTPException


def create_architecture(db, data):
    architecture = Architecture(
        name=data.name,
        description=data.description
    )

    db.add(architecture)
    db.commit()
    db.refresh(architecture)

    return architecture

def get_all_architectures(db: Session):
    return db.query(Architecture).all()

def get_architecture_by_id(
    db: Session,
    architecture_id: int
):
    return (
        db.query(Architecture)
        .filter(Architecture.id == architecture_id)
        .first()
    )

def update_architecture(
        db: Session,
        architecture_id: int,
        data: ArchitectureUpdate
):
    architecture = (
        db.query(Architecture)
        .filter(Architecture.id==architecture_id)
        .first()
    )

    if architecture is None:
        raise HTTPException(
            status_code=404,
            detail="Architecture not found"
        )
    
    existing_architecture = (
        db.query(Architecture)
        .filter(
            Architecture.id!=architecture_id,
            Architecture.name==architecture.name
            )
        .first()
    )

    if existing_architecture is not None:
        raise HTTPException(
            status_code=402,
            detail="Architecture already exists"
        )

    if data.name is not None:
        architecture.name = data.name
    if data.description is not None:
        architecture.description = data.description
    
    db.commit()
    db.refresh(architecture)

    return architecture

def delete_architecture(
    db: Session,
    architecture_id: int
):
    architecture = (
        db.query(Architecture)
        .filter(
            Architecture.id == architecture_id
        )
        .first()
    )

    if architecture is None:
        raise HTTPException(
            status_code=404,
            detail="Architecture not found"
        )

    db.delete(architecture)
    db.commit()