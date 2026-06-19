from fastapi import HTTPException
from app.schemas import ConnectionCreate
from sqlalchemy.orm import Session
from app.models import Component, Connection


def create_connection(
        db: Session,
        architecture_id: int,
        data: ConnectionCreate
) -> Connection:
    
    #Set of validations
    if data.source_component_id==data.target_component_id:
        raise HTTPException(
            status_code = 400,
            detail="A component cannot connect to itself"
        )
    
    source = (
        db.query(Component)
        .filter(Component.id==data.source_component_id)
        .first()
        )
    
    if source is None:
        raise HTTPException(
            status_code = 404,
            detail = "Source component not found"
        )
    
    target = (
        db.query(Component)
        .filter(
            Component.id
            == data.target_component_id
        )
        .first()
    )

    if target is None:
        raise HTTPException(
            status_code = 404,
            detail = "Target component not found"
        )
    
    if (
        source.architecture_id
        != architecture_id
    ):
        raise HTTPException(
            status_code=400,
            detail="Source component does not belong to architecture"
        )
    
    if (
        target.architecture_id
        != architecture_id
    ):
        raise HTTPException(
            status_code=400,
            detail="Target component does not belong to architecture"
        )
    
    existing_connection = (
        db.query(Connection)
        .filter(
            Connection.source_component_id
            == data.source_component_id,

            Connection.target_component_id
            == data.target_component_id
        )
        .first()
    )

    if existing_connection is not None:
        raise HTTPException(
            status_code=409,
            detail="Connection already exists"
        )
    
    connection = Connection(
        architecture_id=architecture_id,
        source_component_id=data.source_component_id,
        target_component_id=data.target_component_id
    )

    db.add(connection)
    db.commit()
    db.refresh(connection)

    return connection

def delete_connection(
        db: Session,
        connection_id: int
):
    connection = (
        db.query(Connection)
        .filter(Connection.id==connection_id)
        .first()
    )

    if connection is None:
        raise HTTPException(
            status_code=404,
            detail="Connection not found"
        )

    db.delete(connection)
    db.commit()

def get_connections_by_architecture(
    db: Session,
    architecture_id: int
):
    return (
        db.query(Connection)
        .filter(
            Connection.architecture_id
            == architecture_id
        )
        .all()
    )