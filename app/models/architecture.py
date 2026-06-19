from datetime import datetime

from sqlalchemy import String, DateTime, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Architecture(Base):
    __tablename__ = "architectures"

    __table_args__ = (
        Index("idx_architecture_name", "name"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default = datetime.utcnow
    )

    components: Mapped[list["Component"]] = relationship(
        back_populates="architecture",
        cascade="all, delete-orphan"
    )

    connections: Mapped[list["Connection"]] = relationship(
        back_populates="architecture",
        cascade="all, delete-orphan"
    )
