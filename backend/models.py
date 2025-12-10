from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Table, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

# Association table for many-to-many relationship between issues and labels
issue_labels = Table(
    'issue_labels',
    Base.metadata,
    Column('issue_id', Integer, ForeignKey('issues.id'), primary_key=True),
    Column('label_id', Integer, ForeignKey('labels.id'), primary_key=True)
)

# Association table for many-to-many relationship between issues and assignees
issue_assignees = Table(
    'issue_assignees',
    Base.metadata,
    Column('issue_id', Integer, ForeignKey('issues.id'), primary_key=True),
    Column('assignee_id', Integer, ForeignKey('assignees.id'), primary_key=True)
)


class Milestone(Base):
    __tablename__ = 'milestones'
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    due_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    issues = relationship("Issue", back_populates="milestone")


class Label(Base):
    __tablename__ = 'labels'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    color = Column(String, default="#000000")
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    issues = relationship("Issue", secondary=issue_labels, back_populates="labels")


class Author(Base):
    __tablename__ = 'authors'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    issues = relationship("Issue", back_populates="author")


class Assignee(Base):
    __tablename__ = 'assignees'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    issues = relationship("Issue", secondary=issue_assignees, back_populates="assignees")


class Issue(Base):
    __tablename__ = 'issues'
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    status = Column(String, default="open")  # open, closed, in_progress
    priority = Column(String, default="medium")  # low, medium, high
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Foreign keys
    author_id = Column(Integer, ForeignKey('authors.id'), nullable=False)
    milestone_id = Column(Integer, ForeignKey('milestones.id'), nullable=True)
    parent_issue_id = Column(Integer, ForeignKey('issues.id'), nullable=True)
    
    # Relationships
    author = relationship("Author", back_populates="issues")
    milestone = relationship("Milestone", back_populates="issues")
    labels = relationship("Label", secondary=issue_labels, back_populates="issues")
    assignees = relationship("Assignee", secondary=issue_assignees, back_populates="issues")
    
    # Self-referential relationship for sub-issues
    parent_issue = relationship("Issue", remote_side=[id], back_populates="sub_issues")
    sub_issues = relationship("Issue", back_populates="parent_issue", foreign_keys=[parent_issue_id])

