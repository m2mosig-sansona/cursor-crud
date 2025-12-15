"""Milestone SQLAlchemy model."""

from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from uuid import uuid4
from app.infrastructure.persistence.database import Base


class MilestoneModel(Base):
    """Milestone database model."""

    __tablename__ = "milestones"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    due_date = Column(DateTime, nullable=True)
    is_completed = Column(Boolean, default=False, nullable=False)

    # Relationships
    issues = relationship("IssueModel", back_populates="milestone", cascade="all, delete-orphan")
