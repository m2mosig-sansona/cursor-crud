"""Label SQLAlchemy model."""

from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from uuid import uuid4
from app.infrastructure.persistence.database import Base


class LabelModel(Base):
    """Label database model."""

    __tablename__ = "labels"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    name = Column(String, unique=True, nullable=False, index=True)
    color = Column(String, nullable=False)
    description = Column(String, nullable=True)

    # Relationships
    issues = relationship("IssueLabelModel", back_populates="label")
