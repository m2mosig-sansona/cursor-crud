"""Issue DTOs."""

from dataclasses import dataclass
from typing import TypedDict
from uuid import UUID


@dataclass
class CreateIssueDTO:
    """DTO for creating an issue."""

    title: str
    author_id: UUID
    description: str | None = None
    milestone_id: UUID | None = None
    parent_issue_id: UUID | None = None


@dataclass
class UpdateIssueDTO:
    """DTO for updating an issue."""

    title: str | None = None
    description: str | None = None
    milestone_id: UUID | None = None
    status: str | None = None


class IssueResponse(TypedDict):
    """Response DTO for issue."""

    id: str
    title: str
    description: str | None
    author_id: str
    milestone_id: str | None
    parent_issue_id: str | None
    assignee_ids: list[str]
    label_ids: list[str]
    status: str
    created_at: str  # ISO format string
    updated_at: str  # ISO format string
