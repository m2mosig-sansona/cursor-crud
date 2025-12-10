from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


# Milestone schemas
class MilestoneBase(BaseModel):
    title: str
    description: Optional[str] = None
    due_date: Optional[datetime] = None


class MilestoneCreate(MilestoneBase):
    pass


class MilestoneUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    due_date: Optional[datetime] = None


class Milestone(MilestoneBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# Label schemas
class LabelBase(BaseModel):
    name: str
    color: Optional[str] = "#000000"
    description: Optional[str] = None


class LabelCreate(LabelBase):
    pass


class LabelUpdate(BaseModel):
    name: Optional[str] = None
    color: Optional[str] = None
    description: Optional[str] = None


class Label(LabelBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# Author schemas
class AuthorBase(BaseModel):
    name: str
    email: EmailStr


class AuthorCreate(AuthorBase):
    pass


class AuthorUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None


class Author(AuthorBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# Assignee schemas
class AssigneeBase(BaseModel):
    name: str
    email: EmailStr


class AssigneeCreate(AssigneeBase):
    pass


class AssigneeUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None


class Assignee(AssigneeBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# Issue schemas
class IssueBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: Optional[str] = "open"
    priority: Optional[str] = "medium"
    author_id: int
    milestone_id: Optional[int] = None
    parent_issue_id: Optional[int] = None
    label_ids: Optional[List[int]] = []
    assignee_ids: Optional[List[int]] = []


class IssueCreate(IssueBase):
    pass


class IssueUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    author_id: Optional[int] = None
    milestone_id: Optional[int] = None
    parent_issue_id: Optional[int] = None
    label_ids: Optional[List[int]] = None
    assignee_ids: Optional[List[int]] = None


class Issue(IssueBase):
    id: int
    created_at: datetime
    updated_at: datetime
    labels: List[Label] = []
    assignees: List[Assignee] = []
    author: Author
    milestone: Optional[Milestone] = None
    sub_issues: List['Issue'] = []
    
    class Config:
        from_attributes = True

# Resolve forward references
Issue.model_rebuild()

