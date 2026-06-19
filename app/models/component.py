from sqlalchemy import (
    String,
    ForeignKey,
    JSON,
    UniqueConstraint,
    Enum
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from app.domain import ComponentType

from app.database import Base


class Component(Base):
    __tablename__ = "components"

    __table_args__ = (
        UniqueConstraint(
            "architecture_id",
            "name",
            name="unique_component_name_per_architecture"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    architecture_id: Mapped[int] = mapped_column(
        ForeignKey("architectures.id", ondelete = "CASCADE"),
        nullable=False
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    component_type: Mapped[ComponentType] = mapped_column(
        Enum(ComponentType),
        nullable=False
    )

    properties: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True
    )

    architecture: Mapped["Architecture"] = relationship(
        back_populates="components"
    )

    outgoing_connections: Mapped[list["Connection"]] = relationship(
        foreign_keys="Connection.source_component_id",
        back_populates="source_component",
        cascade="all, delete-orphan"
    )

    incoming_connections: Mapped[list["Connection"]] = relationship(
        foreign_keys="Connection.target_component_id",
        back_populates="target_component",
        cascade="all, delete-orphan"
    )