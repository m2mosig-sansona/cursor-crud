"""User SQLAlchemy model."""

from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from uuid import uuid4
from app.infrastructure.persistence.database import Base


class UserModel(Base):
    """User database model."""

    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    username = Column(String, unique=True, nullable=False, index=True)
    email = Column(String, unique=True, nullable=False, index=True)
    full_name = Column(String, nullable=True)

    # Relationships
    authored_issues = relationship("IssueModel", foreign_keys="IssueModel.author_id", back_populates="author", cascade="all, delete-orphan")
    assigned_issues = relationship("IssueAssigneeModel", back_populates="user", cascade="all, delete-orphan")
