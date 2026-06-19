from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.services import get_architecture_by_id


def require_architecture(
    db: Session,
    architecture_id: int
):
    architecture = get_architecture_by_id(
        db,
        architecture_id
    )

    if architecture is None:
        raise HTTPException(
            status_code=404,
            detail="Architecture not found"
        )

    return architecture