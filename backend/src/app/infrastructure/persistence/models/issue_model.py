"""Issue SQLAlchemy model."""

from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from uuid import uuid4
from app.infrastructure.persistence.database import Base


class IssueModel(Base):
    """Issue database model."""

    __tablename__ = "issues"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    author_id = Column(String, ForeignKey("users.id"), nullable=True)
    milestone_id = Column(String, ForeignKey("milestones.id"), nullable=True)
    parent_issue_id = Column(String, ForeignKey("issues.id"), nullable=True)
    status = Column(String, default="open", nullable=False)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)

    # Relationships
    author = relationship("UserModel", foreign_keys=[author_id], back_populates="authored_issues")
    milestone = relationship("MilestoneModel", back_populates="issues")
    parent_issue = relationship("IssueModel", remote_side=[id], backref="sub_issues")
    assignees = relationship("IssueAssigneeModel", back_populates="issue", cascade="all, delete-orphan")
    labels = relationship("IssueLabelModel", back_populates="issue", cascade="all, delete-orphan")


class IssueAssigneeModel(Base):
    """Many-to-many relationship between issues and assignees."""

    __tablename__ = "issue_assignees"

    issue_id = Column(String, ForeignKey("issues.id"), primary_key=True)
    user_id = Column(String, ForeignKey("users.id"), primary_key=True)

    issue = relationship("IssueModel", back_populates="assignees")
    user = relationship("UserModel", back_populates="assigned_issues")


class IssueLabelModel(Base):
    """Many-to-many relationship between issues and labels."""

    __tablename__ = "issue_labels"

    issue_id = Column(String, ForeignKey("issues.id"), primary_key=True)
    label_id = Column(String, ForeignKey("labels.id"), primary_key=True)

    issue = relationship("IssueModel", back_populates="labels")
    label = relationship("LabelModel", back_populates="issues")
