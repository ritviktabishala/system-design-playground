from sqlalchemy import ForeignKey, CheckConstraint

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from app.database import Base


class Connection(Base):
    __tablename__ = "connections"

    __table_args__ = (
        CheckConstraint(
            "source_component_id != target_component_id",
            name="no_self_connection"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    architecture_id: Mapped[int] = mapped_column(
        ForeignKey("architectures.id", ondelete = "CASCADE"),
        nullable=False
    )

    source_component_id: Mapped[int] = mapped_column(
        ForeignKey("components.id",ondelete = "CASCADE"),
        nullable=False
    )

    target_component_id: Mapped[int] = mapped_column(
        ForeignKey("components.id", ondelete = "CASCADE"),
        nullable=False
    )

    source_component: Mapped["Component"] = relationship(
        foreign_keys=[source_component_id],
        back_populates="outgoing_connections"
    )

    target_component: Mapped["Component"] = relationship(
        foreign_keys=[target_component_id],
        back_populates="incoming_connections"
    )

    architecture: Mapped["Architecture"] = relationship(
        back_populates="connections"
    )